#####################################
#This is the start of core/assets.py#
#####################################

import os
import pygame

ROOT_DIR = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
ASSET_DIR = os.path.join(ROOT_DIR, "V1", "data", "images")
IMAGEMAP_PATH = os.path.join(ROOT_DIR, "V1", "data", "imagemap.txt")

def load_imagemap(path=IMAGEMAP_PATH):
    imagemap = {}
    try:
        with open(path, encoding="utf-8") as f:
            for line in f:
                if "=" in line:
                    k, v = line.strip().split("=", 1)
                    imagemap[k.strip()] = v.strip()
    except FileNotFoundError:
        pass
    return imagemap

IMAGEMAP = load_imagemap()

def get_image_path(name):
    return os.path.join(ASSET_DIR, IMAGEMAP.get(name, name))

def load_image(name: str, size=None, fallback_color=(120, 120, 140), border_color=(30, 30, 40)):
    path = get_image_path(name)
    surf = None
    if os.path.exists(path):
        try:
            surf = pygame.image.load(path).convert_alpha()
        except Exception:
            surf = None
    if surf is None:
        base_size = size if size else (64, 64)
        surf = pygame.Surface(base_size, pygame.SRCALPHA)
        surf.fill(fallback_color)
        pygame.draw.rect(surf, border_color, surf.get_rect(), 3)
        font = pygame.font.SysFont(None, 16)
        label = font.render(name.split(".")[0], True, (10, 10, 10))
        surf.blit(label, (6, 6))
    if size and surf.get_size() != size:
        surf = pygame.transform.smoothscale(surf, size)
    return surf

def get_images():
    return {
        "player": load_image("player.png", (48, 48), (90, 180, 255)),
        "player_shadow": load_image("player_shadow.png", (48, 48), (80, 80, 110)),
        "player_ruby": load_image("player_ruby.png", (48, 48), (220, 80, 80)),
        "player_emerald": load_image("player_emerald.png", (48, 48), (70, 190, 120)),
        "enemy": load_image("enemy.png", (44, 44), (220, 80, 80)),
        "elite": load_image("elite.png", (52, 52), (220, 110, 40)),
        "boss1": load_image("boss1.png", (96, 96), (200, 70, 200)),
        "boss2": load_image("boss2.png", (112, 112), (70, 200, 200)),
        "boss3": load_image("boss3.png", (128, 128), (200, 200, 70)),
        "sword": load_image("sword.png", (32, 32), (200, 200, 210)),
        "claymore": load_image("claymore.png", (36, 36), (180, 180, 190)),
        "polearm": load_image("polearm.png", (36, 36), (210, 200, 180)),
        "bow": load_image("bow.png", (36, 36), (200, 180, 160)),
        "catalyst": load_image("catalyst.png", (32, 32), (170, 160, 220)),
        "projectile": load_image("projectile.png", (14, 14), (255, 230, 120)),
        "bg1": load_image("bg_layer1.png", (1280, 720), (20, 20, 26)),
        "bg2": load_image("bg_layer2.png", (1280, 720), (16, 16, 22)),
        "play_button": load_image("play_button.png", (320, 50)),
        "gacha_button": load_image("gacha_button.png", (320, 50)),
        "character_button": load_image("character_button.png", (320, 50)),
        "dungeon_button": load_image("dungeon_button.png", (320, 50)),
        "quit_button": load_image("quit_button.png", (320, 50)),
    }

def load_assets():
    assets = {}
    assets["screen"] = pygame.display.set_mode((1280, 720))
    assets["font"] = pygame.font.SysFont("Arial", 28)
    # Load images, sounds, etc. as needed
    return assets

###########
####EoF####
###########