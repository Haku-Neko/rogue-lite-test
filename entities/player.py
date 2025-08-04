#########################################
#This is the start of entities/player.py#
#########################################

import pygame
from settings import PLAYER_BASE_STATS
from core.utils import clamp
from core.assets import get_images
import math

IMAGES = None

class Player(pygame.sprite.Sprite):
    def __init__(self, pos, weapon, skin="default"):
        super().__init__()
        global IMAGES
        if IMAGES is None:
            IMAGES = get_images()
        self.skin = skin
        self.image = self.resolve_skin()
        self.rect = self.image.get_rect(center=pos)
        self.pos = pygame.Vector2(pos)
        self.vel = pygame.Vector2(0, 0)
        self.facing = pygame.Vector2(1, 0)

        self.max_hp = PLAYER_BASE_STATS["max_hp"]
        self.hp = float(self.max_hp)
        self.damage = PLAYER_BASE_STATS["damage"]
        self.crit_rate = PLAYER_BASE_STATS["crit_rate"]
        self.crit_damage = PLAYER_BASE_STATS["crit_damage"]
        self.move_speed = PLAYER_BASE_STATS["move_speed"]
        self.attack_speed = PLAYER_BASE_STATS["attack_speed"]
        self.lifesteal = PLAYER_BASE_STATS["lifesteal"]
        self.heal_on_level = PLAYER_BASE_STATS["heal_on_level"]

        self.level = 1
        self.xp = 0

        self.weapon = weapon
        self.invuln_timer = 0

        self.attack_timer = 0      # for auto-attack

    def resolve_skin(self):
        if self.skin == "shadow":
            return IMAGES.get("player_shadow", IMAGES["player"])
        if self.skin == "ruby":
            return IMAGES.get("player_ruby", IMAGES["player"])
        if self.skin == "emerald":
            return IMAGES.get("player_emerald", IMAGES["player"])
        return IMAGES["player"]

    def update(self, dt, keys, mouse_pos):
        mx, my = mouse_pos
        self.facing = pygame.Vector2(mx - self.pos.x, my - self.pos.y)
        if self.facing.length_squared() > 0:
            self.facing = self.facing.normalize()

        move = pygame.Vector2(
            (1 if keys[pygame.K_d] else 0) - (1 if keys[pygame.K_a] else 0),
            (1 if keys[pygame.K_s] else 0) - (1 if keys[pygame.K_w] else 0),
        )
        if move.length_squared() > 1:
            move = move.normalize()
        self.vel = move * self.move_speed
        self.pos += self.vel * dt
        self.rect.center = (int(self.pos.x), int(self.pos.y))

        if self.invuln_timer > 0:
            self.invuln_timer -= dt

        self.attack_timer = max(0.0, self.attack_timer - dt)

    def take_damage(self, amount):
        if self.invuln_timer > 0:
            return
        self.hp -= amount
        self.invuln_timer = 0.25
        if self.hp <= 0:
            self.hp = 0

    def heal(self, amount):
        self.hp = min(self.max_hp, self.hp + amount)

    def apply_buff(self, buff):
        if isinstance(buff.get("apply"), list):
            for b in buff["apply"]:
                self.apply_buff(b)
            return
        key = buff["key"]
        if "mult" in buff:
            setattr(self, key, getattr(self, key) * buff["mult"])
        if "add" in buff:
            setattr(self, key, getattr(self, key) + buff["add"])
        self.crit_rate = clamp(self.crit_rate, 0, 1.0)
        self.move_speed = max(60, self.move_speed)
        self.attack_speed = max(0.2, self.attack_speed)
        self.max_hp = max(1, self.max_hp)

    def on_level_up(self):
        self.heal(self.heal_on_level)

    def is_alive(self):
        return self.hp > 0

    def draw(self, screen, camera_offset):
        # Draw attack zone if attacking
        if getattr(self, "attack_timer", 0) > 0:
            arc_color = (255, 100, 100, 120)
            surf = pygame.Surface((200, 200), pygame.SRCALPHA)
            center = (100, 100)
            pygame.draw.arc(
                surf,
                arc_color,
                (0, 0, 200, 200),
                math.radians(-30),
                math.radians(30),
                20
            )
            screen.blit(surf, (self.pos.x - 100 - camera_offset.x, self.pos.y - 100 - camera_offset.y))
        # Draw player
        screen.blit(self.image, self.rect.move(-camera_offset.x, -camera_offset.y))

###########
####EoF####
###########