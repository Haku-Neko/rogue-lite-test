#########################################
#This is the start of core/ui_widgets.py#
#########################################

import pygame

class Dropdown:
    def __init__(self, rect, options, selected=0):
        self.rect = pygame.Rect(rect)
        self.options = options
        self.selected = selected
        self.open = False

    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.open = not self.open
            elif self.open:
                for i, opt in enumerate(self.options):
                    opt_rect = self.rect.move(0, (i+1)*self.rect.height)
                    if opt_rect.collidepoint(event.pos):
                        self.selected = i
                        self.open = False

    def draw(self, screen, font):
        pygame.draw.rect(screen, (200,200,200), self.rect)
        txt = font.render(self.options[self.selected], True, (0,0,0))
        screen.blit(txt, self.rect.topleft)
        if self.open:
            for i, opt in enumerate(self.options):
                opt_rect = self.rect.move(0, (i+1)*self.rect.height)
                pygame.draw.rect(screen, (220,220,220), opt_rect)
                txt = font.render(opt, True, (0,0,0))
                screen.blit(txt, opt_rect.topleft)

###########
####EoF####
###########