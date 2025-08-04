####################################
#This is the start of ui/home_ui.py#
####################################

import pygame
from core.utils import T

def draw_fancy_title(screen, font, text, y):
    # Draw a glowing title
    base = font.render(text, True, (255, 255, 255))
    for dx, dy in [(-2,0), (2,0), (0,-2), (0,2)]:
        glow = font.render(text, True, (80, 120, 255))
        screen.blit(glow, (100+dx, y+dy))
    screen.blit(base, (100, y))

def draw_menu_button(screen, font, text, rect, image=None, selected=False):
    if image:
        screen.blit(image, rect.topleft)
    else:
        color = (120, 180, 255) if selected else (60, 60, 100)
        pygame.draw.rect(screen, color, rect, border_radius=16)
        pygame.draw.rect(screen, (40, 40, 60), rect, 3, border_radius=16)
        txt = font.render(text, True, (255,255,255))
        tw, th = txt.get_size()
        screen.blit(txt, (rect.x + (rect.width-tw)//2, rect.y + (rect.height-th)//2))

def run_home_screen(assets, user):
    # Setup
    screen = assets["screen"]
    font = assets["font"]
    images = assets["images"]
    textmap = assets["textmap"]

    menu_items = [
        (T("play"), "play", images.get("play_button")),
        (T("gacha"), "gacha", images.get("gacha_button")),
        (T("character"), "character", images.get("character_button")),
        (T("dungeon"), "dungeon_select", images.get("dungeon_button")),
        (T("quit"), "quit", images.get("quit_button"))
    ]
    selected = 0

    running = True
    while running:
        screen.fill((30, 30, 60))
        draw_fancy_title(screen, font, T("game_title"), 60)

        # Draw menu buttons vertically
        menu_rects = []
        for i, (label, _, image) in enumerate(menu_items):
            rect = pygame.Rect(120, 160 + i*70, 320, 50)
            draw_menu_button(screen, font, label, rect, image=image, selected=(selected == i))
            menu_rects.append(rect)

        # User info
        info = f"User: {user.get('username', '???')}   {T('primogems')}: {user.get('primogems', 0)}"
        info_txt = font.render(info, True, (200, 220, 255))
        screen.blit(info_txt, (120, 120))

        pygame.display.flip()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return "quit", user
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    return "quit", user
                if event.key in (pygame.K_DOWN, pygame.K_s):
                    selected = (selected + 1) % len(menu_items)
                if event.key in (pygame.K_UP, pygame.K_w):
                    selected = (selected - 1) % len(menu_items)
                if event.key in (pygame.K_RETURN, pygame.K_SPACE):
                    return menu_items[selected][1], user
            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = event.pos
                for i, rect in enumerate(menu_rects):
                    if rect.collidepoint(mx, my):
                        return menu_items[i][1], user
                        
###########
####EoF####
###########