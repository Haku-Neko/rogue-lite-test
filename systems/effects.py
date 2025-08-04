#########################################
#This is the start of systems/effects.py#
#########################################

import pygame
from settings import ACCENT_COLOR

class Explosion(pygame.sprite.Sprite):
    def __init__(self, pos):
        super().__init__()
        self.pos = pygame.Vector2(pos)
        self.timer = 0
        self.life = 0.28
        self.radius = 12
        self.image = pygame.Surface((1, 1), pygame.SRCALPHA)
        self.rect = self.image.get_rect(center=(int(self.pos.x), int(self.pos.y)))

    def update(self, dt):
        self.timer += dt
        if self.timer > self.life:
            self.kill()

    def draw(self, screen):
        t = self.timer / self.life
        r = int(self.radius + 50 * t)
        alpha = int(180 * (1 - t))
        surf = pygame.Surface((r * 2, r * 2), pygame.SRCALPHA)
        pygame.draw.circle(surf, (*ACCENT_COLOR, alpha), (r, r), r, width=4)
        screen.blit(surf, (int(self.pos.x) - r, int(self.pos.y) - r))

###########
####EoF####
###########