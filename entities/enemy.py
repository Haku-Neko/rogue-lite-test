########################################
#This is the start of entities/enemy.py#
########################################

import random
import pygame
from settings import ENEMY_BASE_HP, ENEMY_BASE_DAMAGE, ENEMY_SPEED
from core.assets import get_images

IMAGES = None

class Enemy(pygame.sprite.Sprite):
    def __init__(self, pos, scale=1.0, hp=None, dmg=None, speed=None, elite=False):
        super().__init__()
        global IMAGES
        if IMAGES is None:
            IMAGES = get_images()
        self.image = IMAGES["elite"] if elite else IMAGES["enemy"]
        self.rect = self.image.get_rect(center=pos)
        self.pos = pygame.Vector2(pos)
        self.vel = pygame.Vector2(0, 0)
        base_hp = ENEMY_BASE_HP * scale
        self.hp = float(hp if hp is not None else base_hp)
        self.dmg = float(dmg if dmg is not None else ENEMY_BASE_DAMAGE * scale)
        self.speed = float(speed if speed is not None else ENEMY_SPEED * (0.9 + random.random() * 0.2))
        self.knock_timer = 0
        self.flash_timer = 0
        self.is_elite = elite

    def update(self, dt, player_pos):
        if self.knock_timer > 0:
            self.knock_timer -= dt
        else:
            dir_vec = (player_pos - self.pos)
            if dir_vec.length_squared() > 0:
                dir_vec = dir_vec.normalize()
            self.vel = dir_vec * self.speed
        self.pos += self.vel * dt
        self.rect.center = (int(self.pos.x), int(self.pos.y))
        if self.flash_timer > 0:
            self.flash_timer -= dt

    def hit(self, amount, knock_dir, knock_force=0):
        self.hp -= amount
        if knock_force > 0:
            self.vel = pygame.Vector2(knock_dir) * (-knock_force)
            self.knock_timer = 0.12
        self.flash_timer = 0.08
        return self.hp <= 0

    def draw(self, screen, camera_offset):
        if getattr(self, "is_elite", False):
            img = self.image.copy()
            img.fill((255, 220, 100, 80), special_flags=pygame.BLEND_RGBA_ADD)
            screen.blit(img, self.rect.move(-camera_offset.x, -camera_offset.y))
        else:
            screen.blit(self.image, self.rect.move(-camera_offset.x, -camera_offset.y))

###########
####EoF####
###########