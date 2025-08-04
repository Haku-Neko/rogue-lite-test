######################################
#This is the start of entities/exp.py#
######################################

import pygame
import os

class ExpOrb(pygame.sprite.Sprite):
    def __init__(self, pos, amount=1):
        super().__init__()
        img_path = "data/images/exp.png"
        if os.path.exists(img_path):
            self.image = pygame.image.load(img_path).convert_alpha()
        else:
            self.image = pygame.Surface((16, 16))
            self.image.fill((0, 255, 0))
        self.rect = self.image.get_rect(center=pos)
        self.amount = amount
        self.pos = pygame.Vector2(pos)

    def update(self, dt, player):
        # Move toward player if close, collect if overlap
        if self.rect.colliderect(player.rect):
            player.exp += self.amount
            self.kill()

###########
####EoF####
###########