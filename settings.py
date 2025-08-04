##################################
#This is the start of settings.py#
##################################

import pygame

WIDTH, HEIGHT = 1024, 576
FPS = 60
LANGUAGE = "EN" # "EN" or "VN"

BG_COLOR = (12, 12, 16)
UI_COLOR = (230, 230, 240)
DANGER_COLOR = (220, 70, 80)
GOOD_COLOR = (90, 220, 140)
ACCENT_COLOR = (90, 160, 250)
GOLD_COLOR = (240, 200, 80)

PLAYER_SPEED = 210
PLAYER_BASE_STATS = {
    "max_hp": 100,
    "damage": 12,
    "crit_rate": 0.12,
    "crit_damage": 1.6,
    "move_speed": PLAYER_SPEED,
    "attack_speed": 1.0,   # affects cooldown scaling
    "lifesteal": 0.0,
    "heal_on_level": 15
}

CAMERA_LERP = 0.12
SHAKE_DECAY = 4.0

LEVEL_XP_STEPS = [0, 20, 50, 100, 160, 240, 340, 460, 600, 760, 950, 1200]

ENEMY_BASE_HP = 26
ENEMY_BASE_DAMAGE = 8
ENEMY_SPEED = 115
ENEMY_SPAWN_RATE = 1.25

ELITE_HP_MULT = 4.0
ELITE_DMG_MULT = 1.8
ELITE_SPEED_MULT = 1.15

BOSS_HP_MULT = 14.0
BOSS_DMG_MULT = 2.4
BOSS_SPEED_MULT = 1.1

PROJECTILE_SPEED = 440

WEAPON_CONFIGS = {
    "sword":     {"cooldown": 0.6, "range": 66,  "arc": 70,  "damage_mult": 1.0, "knockback": 230},
    "claymore":  {"cooldown": 0.95,"range": 84,  "arc": 85,  "damage_mult": 1.7, "knockback": 320},
    "polearm":   {"cooldown": 0.7, "range": 120, "arc": 40,  "damage_mult": 0.95,"knockback": 200},
    "bow":       {"cooldown": 0.8, "range": 520, "arc": 2,   "damage_mult": 0.85,"knockback": 90, "projectile": True},
    "catalyst":  {"cooldown": 0.55,"range": 400, "arc": 10,  "damage_mult": 0.75,"knockback": 50, "projectile": True, "aoe": True},
}

BUFF_POOL = [
    {"key": "damage", "name": "Power +15%", "mult": 1.15},
    {"key": "attack_speed", "name": "Attack Speed +15%", "mult": 1.15},
    {"key": "move_speed", "name": "Move Speed +12%", "mult": 1.12},
    {"key": "crit_rate", "name": "Crit Rate +8%", "add": 0.08},
    {"key": "crit_damage", "name": "Crit Damage +20%", "mult": 1.2},
    {"key": "max_hp", "name": "Max HP +25", "add": 25},
    {"key": "heal_on_level", "name": "Heal on Level +10", "add": 10},
    {"key": "lifesteal", "name": "Lifesteal +3%", "add": 0.03},
]

# Home screen presets
STARTING_SKINS = {
    "default": {"color": (90, 180, 255)},
    "shadow": {"color": (80, 80, 110)},
    "ruby": {"color": (220, 80, 80)},
    "emerald": {"color": (70, 190, 120)},
}
STARTING_PERKS = [
    {"id": "sprinter", "name": "Sprinter: +20% Move Speed", "apply": {"key": "move_speed", "mult": 1.2}},
    {"id": "berserker", "name": "Berserker: +30% Damage, -10% Max HP", "apply": [{"key":"damage","mult":1.3},{"key":"max_hp","mult":0.9}]},
    {"id": "vampire", "name": "Vampire: +6% Lifesteal", "apply": {"key":"lifesteal","add":0.06}},
    {"id": "quick_hands", "name": "Quick Hands: +25% Attack Speed", "apply": {"key":"attack_speed","mult":1.25}},
]

###########
####EoF####
###########