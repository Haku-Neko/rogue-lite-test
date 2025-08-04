#######################################
#This is the start of systems/gacha.py#
#######################################

import random
import json
import os
from pymongo import MongoClient

GACHA_JSON_PATH = os.path.join(os.path.dirname(__file__), '..', 'data', 'gacha.json')

client = MongoClient("mongodb://localhost:27017/")
db = client["RLT-V1"]
pity = db["pity"]

def load_gacha_pools(path=GACHA_JSON_PATH):
    with open(path, encoding="utf-8") as f:
        return json.load(f)

GACHA_POOLS = load_gacha_pools()

# Hard-coded rates and pity
RATES = {
    "rare": 0.8,           # 80%
    "epic": 0.14,           # 14%
    "legendary": 0.06       # 6% (split between c_legendary and s_legendary)
}
PITY = {
    "epic": 10,             # Epic or better every 10
    "legendary": 90         # Legendary every 90
}

PITY_COUNTERS = {}

def get_pity_key(username, banner_type):
    return f"{username}_{banner_type}"

def get_pity(username, banner_type):
    doc = pity.find_one({"username": username, "banner_type": banner_type})
    if not doc:
        doc = {"username": username, "banner_type": banner_type, "epic": 0, "legendary": 0}
        pity.insert_one(doc)
    return doc

def update_pity(username, banner_type, epic, legendary):
    pity.update_one(
        {"username": username, "banner_type": banner_type},
        {"$set": {"epic": epic, "legendary": legendary}},
        upsert=True
    )

def gacha_pull(banner_type, banner_name="standard", pulls=1, username="testuser"):
    pool = GACHA_POOLS.get(banner_type, {}).get(banner_name, [])
    doc = get_pity(username, banner_type)
    pity_epic = doc["epic"]
    pity_legendary = doc["legendary"]
    results = []

    # Split pools by rarity
    rare_items = [item for item in pool if item["rarity"] == "rare"]
    epic_items = [item for item in pool if item["rarity"] == "epic"]
    c_legendary_items = [item for item in pool if item["rarity"] == "c_legendary"]
    s_legendary_items = [item for item in pool if item["rarity"] == "s_legendary"]
    all_legendary_items = c_legendary_items + s_legendary_items

    for _ in range(pulls):
        pity_epic += 1
        pity_legendary += 1

        # Pity check for legendary
        if pity_legendary >= PITY["legendary"] and all_legendary_items:
            # 50/50 between special and common legendary if both exist
            if s_legendary_items and random.random() < 0.5:
                chosen = random.choice(s_legendary_items)
            elif c_legendary_items:
                chosen = random.choice(c_legendary_items)
            else:
                chosen = random.choice(all_legendary_items)
            results.append(chosen["name"])
            pity_legendary = 0
            pity_epic = 0
            continue

        # Pity check for epic
        if pity_epic >= PITY["epic"] and (epic_items or all_legendary_items):
            pool_epic = epic_items + all_legendary_items
            chosen = random.choice(pool_epic)
            results.append(chosen["name"])
            pity_epic = 0
            continue

        # Normal roll
        r = random.random()
        if r < RATES["legendary"] and all_legendary_items:
            # 50/50 between special and common legendary if both exist
            if s_legendary_items and random.random() < 0.5:
                chosen = random.choice(s_legendary_items)
            elif c_legendary_items:
                chosen = random.choice(c_legendary_items)
            else:
                chosen = random.choice(all_legendary_items)
            results.append(chosen["name"])
            pity_legendary = 0
            pity_epic = 0
        elif r < RATES["legendary"] + RATES["epic"] and epic_items:
            chosen = random.choice(epic_items)
            results.append(chosen["name"])
            pity_epic = 0
        elif rare_items:
            chosen = random.choice(rare_items)
            results.append(chosen["name"])
        else:
            # fallback if pool is empty
            results.append(pool[0]["name"])

    update_pity(username, banner_type, pity_epic, pity_legendary)
    return results

###########
####EoF####
###########