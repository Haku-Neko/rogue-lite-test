#######################################
#This is the start of systems/level.py#
#######################################

import random
from settings import LEVEL_XP_STEPS, BUFF_POOL

def xp_needed_for(level):
    if level < len(LEVEL_XP_STEPS):
        return LEVEL_XP_STEPS[level]
    n = level
    return int(LEVEL_XP_STEPS[-1] + (n - len(LEVEL_XP_STEPS) + 1) ** 1.6 * 90)

def roll_buffs(k=3):
    return random.sample(BUFF_POOL, k=min(k, len(BUFF_POOL)))

###########
####EoF####
###########