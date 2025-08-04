#################################
#This is the start of core/fx.py#
#################################

import pygame
from settings import SHAKE_DECAY, GOLD_COLOR

class CameraShake:
    def __init__(self):
        self.power = 0.0

    def add(self, amount):
        self.power = min(20.0, self.power + amount)

    def update(self, dt):
        self.power = max(0.0, self.power - SHAKE_DECAY * dt)

    def offset(self):
        if self.power <= 0:
            return 0, 0
        import random, math
        angle = random.random() * math.tau
        r = self.power
        return int(r * math.cos(angle)), int(r * math.sin(angle))

class FloatingText(pygame.sprite.Sprite):
    def __init__(self, text, pos, color=(255, 255, 255), life=0.8):
        super().__init__()
        self.font = pygame.font.SysFont(None, 20)
        self.image = self.font.render(text, True, color)
        self.pos = pygame.Vector2(pos)
        self.vel = pygame.Vector2(0, -40)
        self.timer = 0
        self.life = life
        self.alpha = 255
        self.rect = self.image.get_rect(center=(int(self.pos.x), int(self.pos.y)))

    def update(self, dt):
        self.timer += dt
        self.pos += self.vel * dt
        t = min(1.0, self.timer / self.life)
        self.alpha = int(255 * (1 - t))
        self.image.set_alpha(self.alpha)
        self.rect.center = (int(self.pos.x), int(self.pos.y))
        if self.timer >= self.life:
            self.kill()

###########
####EoF####
###########
