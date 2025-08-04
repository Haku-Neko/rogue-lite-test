#################################
#This is the start of core/ui.py#
#################################

import pygame
from core.utils import draw_bar, T
from settings import UI_COLOR, GOOD_COLOR, DANGER_COLOR, STARTING_PERKS, STARTING_SKINS, WEAPON_CONFIGS, GOLD_COLOR

class UI:
    def __init__(self, screen, font):
        self.screen = screen
        self.font = font
        self.big = pygame.font.SysFont(None, 48)
        self.huge = pygame.font.SysFont(None, 72)

    def draw_hud(self, player, time_alive, wave, xp_pct, score):
        w, h = self.screen.get_size()

        hp_rect = pygame.Rect(20, 16, 260, 16)
        draw_bar(self.screen, hp_rect, player.hp / player.max_hp)
        hp_text = self.font.render(f"HP {int(player.hp)}/{int(player.max_hp)}", True, UI_COLOR)
        self.screen.blit(hp_text, (hp_rect.x, hp_rect.y - 18))

        xp_rect = pygame.Rect(20, 48, 260, 10)
        draw_bar(self.screen, xp_rect, xp_pct, fg=(100, 160, 250))
        xp_text = self.font.render(f"XP {int(player.xp)} LV {player.level}", True, UI_COLOR)
        self.screen.blit(xp_text, (xp_rect.x, xp_rect.y + 12))

        stats_text = self.font.render(
            f"Dmg {int(player.damage)}  AS {player.attack_speed:.2f}  MS {int(player.move_speed)}  Crit {int(player.crit_rate*100)}%/{int(player.crit_damage*100)}%",
            True, UI_COLOR
        )
        self.screen.blit(stats_text, (20, 72))

        wave_text = self.font.render(f"{T('wave')} {wave}  {T('time')} {int(time_alive)}s  {T('score')} {score}", True, UI_COLOR)
        self.screen.blit(wave_text, (w - 360, 16))

        wep_text = self.font.render(f"{T('weapon')}: {player.weapon.name.title()}", True, UI_COLOR)
        self.screen.blit(wep_text, (w - 360, 40))

    def draw_levelup(self, choices):
        w, h = self.screen.get_size()
        overlay = pygame.Surface((w, h), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        title = self.huge.render(T("level_up"), True, GOOD_COLOR)
        self.screen.blit(title, (w // 2 - title.get_width() // 2, 80))

        box_w, box_h = 560, 68
        gap = 18
        top = 180
        start_x = w // 2 - box_w // 2
        for i, ch in enumerate(choices):
            r = pygame.Rect(start_x, top + i * (box_h + gap), box_w, box_h)
            pygame.draw.rect(self.screen, (36, 36, 50), r, border_radius=8)
            pygame.draw.rect(self.screen, (100, 100, 140), r, 2, border_radius=8)
            label = self.font.render(ch["name"], True, (230, 230, 240))
            self.screen.blit(label, (r.x + 14, r.y + 18))
        hint = self.font.render(T("choose_buff_prompt"), True, (220, 220, 230))
        self.screen.blit(hint, (w // 2 - hint.get_width() // 2, top + 3 * (box_h + gap) + 8))

    def draw_center_msg(self, text):
        w, h = self.screen.get_size()
        label = self.big.render(text, True, DANGER_COLOR)
        self.screen.blit(label, (w // 2 - label.get_width() // 2, h // 2 - label.get_height() // 2))

    def draw_home(self, selected_weapon, selected_skin, selected_perk):
        w, h = self.screen.get_size()
        title = self.huge.render(T("game_title"), True, GOLD_COLOR)
        self.screen.blit(title, (w // 2 - title.get_width() // 2, 60))

        # Weapons row
        y = 160
        self.screen.blit(self.big.render(T("select_weapon_prompt"), True, UI_COLOR), (60, y - 40))
        names = list(WEAPON_CONFIGS.keys())
        for i, n in enumerate(names):
            r = pygame.Rect(60 + i * 180, y, 160, 60)
            color = (60, 60, 80) if n != selected_weapon else (90, 90, 130)
            pygame.draw.rect(self.screen, color, r, border_radius=8)
            pygame.draw.rect(self.screen, (120, 120, 160), r, 2, border_radius=8)
            label = self.font.render(n.title(), True, UI_COLOR)
            self.screen.blit(label, (r.x + 16, r.y + 20))

        # Skins row
        y2 = 260
        self.screen.blit(self.big.render(T("select_skin_prompt"), True, UI_COLOR), (60, y2 - 40))
        skin_names = list(STARTING_SKINS.keys())
        idx = skin_names.index(selected_skin)
        for i in range(-1, 2):
            name = skin_names[(idx + i) % len(skin_names)]
            r = pygame.Rect(60 + (i + 1) * 220, y2, 200, 60)
            color = (60, 60, 80) if name != selected_skin else (90, 90, 130)
            pygame.draw.rect(self.screen, color, r, border_radius=8)
            pygame.draw.rect(self.screen, (120, 120, 160), r, 2, border_radius=8)
            label = self.font.render(name.title(), True, UI_COLOR)
            self.screen.blit(label, (r.x + 16, r.y + 20))

        # Perk row
        y3 = 360
        self.screen.blit(self.big.render(T("select_perk_prompt"), True, UI_COLOR), (60, y3 - 40))
        perks = STARTING_PERKS
        p = perks[selected_perk]
        r = pygame.Rect(60, y3, 740, 64)
        pygame.draw.rect(self.screen, (60, 60, 80), r, border_radius=8)
        pygame.draw.rect(self.screen, (120, 120, 160), r, 2, border_radius=8)
        self.screen.blit(self.font.render(p["name"], True, UI_COLOR), (r.x + 16, r.y + 20))

        hint = self.font.render(T("start_game_prompt"), True, GOOD_COLOR)
        self.screen.blit(hint, (w // 2 - hint.get_width() // 2, h - 80))

    def draw_summary(self, stats):
        w, h = self.screen.get_size()
        overlay = pygame.Surface((w, h), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 200))
        self.screen.blit(overlay, (0, 0))
        title = self.huge.render(T("summary_title"), True, GOLD_COLOR)
        self.screen.blit(title, (w // 2 - title.get_width() // 2, 70))
        lines = [
            f"{T('score')}: {stats['score']}",
            f"{T('time_alive')}: {int(stats['time'])}s",
            f"{T('wave_reached')}: {stats['wave']}",
            f"{T('enemies_defeated')}: {stats['enemies']}",
            f"{T('elites_defeated')}: {stats['elites']}",
            f"{T('bosses_defeated')}: {stats['bosses']}",
        ]
        for i, t in enumerate(lines):
            self.screen.blit(self.big.render(t, True, UI_COLOR), (w // 2 - 200, 180 + i * 52))
        hint = self.font.render(T("return_home_prompt"), True, GOOD_COLOR)
        self.screen.blit(hint, (w // 2 - hint.get_width() // 2, h - 80))

###########
####EoF####
###########
