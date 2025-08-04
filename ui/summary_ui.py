#######################################
#This is the start of ui/summary_ui.py#
#######################################

import pygame
from core.utils import T

def run_summary_screen(assets, user):
    screen = assets["screen"]
    font = assets["font"]
    running = True
    while running:
        screen.fill((60, 30, 60))
        txt = font.render(T("summary_title"), True, (255,255,255))
        screen.blit(txt, (100, 100))
        txt = font.render(T("return_home_prompt"), True, (200,200,200))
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