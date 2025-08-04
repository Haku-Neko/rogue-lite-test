#########################################
#This is the start of entities/weapon.py#
#########################################

import math
import pygame
from settings import WEAPON_CONFIGS
from core.utils import chance
from core.assets import get_images

IMAGES = None

class Weapon:
    def __init__(self, name):
        global IMAGES
        if IMAGES is None:
            IMAGES = get_images()
        self.name = name
        self.config = WEAPON_CONFIGS[name]
        self.cooldown = 0

    def update(self, dt):
        if self.cooldown > 0:
            self.cooldown -= dt

    def ready(self):
        return self.cooldown <= 0

    def trigger(self, player, enemies, projectiles, mouse_pos, fx_group=None):
        cfg = self.config
        # attack rate scales with player.attack_speed
        self.cooldown = cfg["cooldown"] / max(0.1, player.attack_speed)

        if cfg.get("projectile"):
            dir_vec = pygame.Vector2(mouse_pos[0] - player.pos.x, mouse_pos[1] - player.pos.y)
            if dir_vec.length_squared() == 0:
                dir_vec = pygame.Vector2(1, 0)
            dir_vec = dir_vec.normalize()
            from .projectiles import Projectile
            proj = Projectile(player.pos + dir_vec * 28, dir_vec, player, name=self.name, aoe=cfg.get("aoe", False))
            projectiles.add(proj)
        else:
            # melee cone
            arc = math.radians(cfg["arc"])
            reach = cfg["range"]
            base_dir = player.facing.normalize() if player.facing.length_squared() > 0 else pygame.Vector2(1, 0)
            for e in enemies:
                to_e = pygame.Vector2(e.pos.x - player.pos.x, e.pos.y - player.pos.y)
                dist = to_e.length()
                if dist <= reach:
                    if dist > 0:
                        to_e = to_e.normalize()
                    dot = base_dir.dot(to_e)
                    dot = max(-1.0, min(1.0, dot))
                    angle = math.acos(dot)
                    if angle <= arc * 0.5:
                        dmg = self.compute_damage(player)
                        dead = e.hit(dmg * cfg["damage_mult"], to_e, cfg.get("knockback", 0))
                        if player.lifesteal > 0:
                            player.heal(dmg * cfg["damage_mult"] * player.lifesteal)
            # could add swing effect

    def compute_damage(self, player):
        dmg = player.damage
        if chance(player.crit_rate):
            dmg *= player.crit_damage
        return dmg

###########
####EoF####
###########