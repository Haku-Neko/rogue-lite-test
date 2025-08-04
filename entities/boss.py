#######################################
#This is the start of entities/boss.py#
#######################################

import pygame
import random
from core.assets import get_images

IMAGES = None

class Boss(pygame.sprite.Sprite):
    def __init__(self, pos, name="boss1", hp=1000, dmg=20, speed=90):
        super().__init__()
        global IMAGES
        if IMAGES is None:
            IMAGES = get_images()
        self.image = IMAGES.get(name, IMAGES["boss1"])
        self.rect = self.image.get_rect(center=pos)
        self.pos = pygame.Vector2(pos)
        self.vel = pygame.Vector2(0, 0)
        self.hp = float(hp)
        self.dmg = float(dmg)
        self.speed = float(speed)
        self.knock_timer = 0
        self.flash_timer = 0
        self.pattern_timer = 0

    def update(self, dt, player_pos, projectiles, owner):
        self.pattern_timer += dt
        # simple chase
        if self.knock_timer > 0:
            self.knock_timer -= dt
        else:
            dir_vec = (player_pos - self.pos)
            if dir_vec.length_squared() > 0:
                dir_vec = dir_vec.normalize()
            self.vel = dir_vec * self.speed
        self.pos += self.vel * dt
        self.rect.center = (int(self.pos.x), int(self.pos.y))

        # pattern: shoot radial burst every 2.2s
        if self.pattern_timer >= 2.2:
            self.pattern_timer = 0
            from .projectiles import Projectile
            import math
            for i in range(10):
                angle = i * (2 * math.pi / 10)
                d = pygame.Vector2(math.cos(angle), math.sin(angle))
                proj = Projectile(self.pos + d * 34, d, owner, name="catalyst", aoe=False)
                projectiles.add(proj)

        if self.flash_timer > 0:
            self.flash_timer -= dt

    def hit(self, amount, knock_dir, knock_force=0):
        self.hp -= amount
        if knock_force > 0:
            self.vel = pygame.Vector2(knock_dir) * (-knock_force * 0.5)
            self.knock_timer = 0.08
        self.flash_timer = 0.08
        return self.hp <= 0

    def draw(self, screen, camera_offset):
        if self.flash_timer > 0:
            flash = self.image.copy()
            flash.fill((255, 255, 255, 120), special_flags=pygame.BLEND_RGBA_ADD)
            screen.blit(flash, self.rect.move(-camera_offset.x, -camera_offset.y))
        else:
            screen.blit(self.image, self.rect.move(-camera_offset.x, -camera_offset.y))

###########
####EoF####
###########