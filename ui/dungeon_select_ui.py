##############################################
#This is the start of ui/dungeon_select_ui.py#
##############################################

import pygame
from core.utils import T

def run_dungeon_select_screen(assets, user):
    screen = assets["screen"]
    font = assets["font"]
    running = True
    while running:
        screen.fill((30, 30, 30))
        txt = font.render(T("select_domain"), True, (255,255,255))
        screen.blit(txt, (100, 100))
        txt = font.render(T("press_esc_return"), True, (200,200,200))
        screen.blit(txt, (100, 150))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                return "home"
                
###########
####EoF####
###########