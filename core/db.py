#################################
#This is the start of core/db.py#
#################################

import os
import pygame
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["RLT-V1"]
users = db["users"]

def get_or_create_user(username):
    user = users.find_one({"username": username})
    if not user:
        user = {
            "username": username,
            "primogems": 1600,
            "unlocks": {
                "skins": ["default", "shadow", "ruby", "emerald"],
                "weapons": ["sword", "claymore", "polearm", "bow", "catalyst"],
                "perks": ["sprinter", "berserker", "vampire", "quick_hands"]
            }
        }
        users.insert_one(user)
    return user

def get_user(username):
    return users.find_one({"username": username})

def update_user_primogems(username, amount):
    users.update_one({"username": username}, {"$inc": {"primogems": amount}})

def save_user_unlock(username, unlock_type, unlock_name):
    users.update_one({"username": username}, {"$addToSet": {f"unlocks.{unlock_type}": unlock_name}})

###########
####EoF####
###########