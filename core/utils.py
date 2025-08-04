####################################
#This is the start of core/utils.py#
####################################

import math
import random
import pygame
import os
from settings import LANGUAGE

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
TEXTMAP_PATH = os.path.join(ROOT_DIR, "V1", "data", f"textmap-{LANGUAGE}.txt")

def clamp(v, a, b):
    return max(a, min(b, v))

def vec_from_points(a, b):
    dx = b[0] - a[0]
    dy = b[1] - a[1]
    dist = math.hypot(dx, dy) + 1e-6
    return dx / dist, dy / dist, dist

def circle_rect_collision(cx, cy, r, rect):
    closest_x = clamp(cx, rect.left, rect.right)
    closest_y = clamp(cy, rect.top, rect.bottom)
    dx = cx - closest_x
    dy = cy - closest_y
    return dx*dx + dy*dy <= r*r

def chance(p):
    return random.random() < p

def lerp(a, b, t):
    return a + (b - a) * t

def draw_bar(surf, rect, pct, fg=(90, 200, 120), bg=(50, 50, 60)):
    pygame.draw.rect(surf, bg, rect)
    inner = rect.copy()
    inner.width = int(rect.width * clamp(pct, 0, 1))
    pygame.draw.rect(surf, fg, inner)
    pygame.draw.rect(surf, (20, 20, 24), rect, 2)

def rand_dir():
    angle = random.random() * math.tau
    return math.cos(angle), math.sin(angle)

def load_textmap(lang):
    path = os.path.join(ROOT_DIR, "V1", "data", f"textmap-{lang}.txt")
    textmap = {}
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                if "=" in line:
                    k, v = line.strip().split("=", 1)
                    textmap[k.strip()] = v.strip()
    except FileNotFoundError:
        print(f"Warning: Textmap for language '{lang}' not found at {path}")
        # Fallback to English if the selected language file is not found
        if lang != "EN":
            return load_textmap("EN")
    return textmap

TEXTMAP = load_textmap(LANGUAGE)

def T(key):
    return TEXTMAP.get(key, key)

###########
####EoF####
###########