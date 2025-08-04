####################################
#This is the start of core/state.py#
####################################

import pygame
import sys
from settings import WIDTH, HEIGHT, FPS, BG_COLOR, STARTING_PERKS, STARTING_SKINS, LANGUAGE
from core.assets import get_images
from core.ui import UI
from core.utils import T, load_textmap
from core.db import get_or_create_user
from systems.gacha import gacha_pull
from entities.player import Player
from entities.weapon import Weapon
from systems.spawner import Spawner
from core.fx import CameraShake
import json

class GameState:
    def __init__(self):
        self.username = input("Enter your username: ") if sys.stdin.isatty() else "testuser"
        self.user = get_or_create_user(self.username)
        print(f"Welcome, {self.username}! Primogems: {self.user.get('primogems', 0)}")
        
        self.width, self.height = WIDTH, HEIGHT
        self.screen = pygame.display.set_mode((self.width, self.height), pygame.RESIZABLE)
        pygame.display.set_caption("Rogue-lite Fancy")
        
        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont(None, 24)
        self.big_font = pygame.font.SysFont(None, 48)
        self.images = get_images()
        self.ui = UI(self.screen, self.font)
        
        self.state = "home"
        self.running = True
        self.language = LANGUAGE
        self.textmap = load_textmap(self.language)
        
        with open("data/dungeons.json", "r") as f:
            self.dungeons = json.load(f)["dungeons"]

        self.init_state_vars()
        self.init_game_vars()

    def init_state_vars(self):
        # Persistent selection state
        self.weapon_names = ["sword", "claymore", "polearm", "bow", "catalyst"]
        self.selected_weapon = self.weapon_names[0]
        self.skin_names = list(STARTING_SKINS.keys())
        self.selected_skin = self.skin_names[0]
        self.perk_index = 0
        self.banner_selected = 0
        self.gacha_result = None
        self.gacha_history = []
        self.dungeon_selected_idx = 0
        self.selected_dungeon = self.dungeons[0]
        self.char_dropdown_open = None
        self.char_selected_weapon = "sword"
        self.char_selected_skin = "default"
        self.char_selected_perk = "none"
        self.summary_data = {}

    def init_game_vars(self):
        # Variables for a single run
        self.player = None
        self.spawner = None
        self.enemies = pygame.sprite.Group()
        self.bosses = pygame.sprite.Group()
        self.projectiles = pygame.sprite.Group()
        self.effects = pygame.sprite.Group()
        self.fx_group = pygame.sprite.Group()
        self.exp_group = pygame.sprite.Group()
        self.shake = CameraShake()
        self.score = 0
        self.paused_for_level = False
        self.level_choices = []
        self.camera_offset = pygame.Vector2(0, 0)

    def start_new_run(self):
        self.init_game_vars() # Reset all game variables
        weapon = Weapon(self.selected_weapon)
        self.player = Player((self.width // 2, self.height // 2), weapon, skin=self.selected_skin)
        
        # Apply selected perk
        perk = STARTING_PERKS[self.perk_index]
        if isinstance(perk["apply"], list):
            for b in perk["apply"]:
                self.player.apply_buff(b)
        else:
            self.player.apply_buff(perk["apply"])
            
        self.spawner = Spawner(pygame.Rect(0, 0, self.width, self.height), self.selected_dungeon)
        self.state = "play"

    def run(self):
        while self.running:
            dt = self.clock.tick(FPS) / 1000.0
            events = pygame.event.get()
            
            for event in events:
                if event.type == pygame.QUIT:
                    self.running = False
                if event.type == pygame.VIDEORESIZE:
                    self.width, self.height = event.w, event.h
                    self.screen = pygame.display.set_mode((self.width, self.height), pygame.RESIZABLE)
                    self.ui.screen = self.screen # Update UI's screen reference

            self.handle_state(dt, events)
            pygame.display.flip()

    def handle_state(self, dt, events):
        from ui.home_ui import run_home_screen
        from ui.gacha_ui import run_gacha_screen
        from ui.character_ui import run_character_screen
        from ui.dungeon_select_ui import run_dungeon_select_screen
        from ui.summary_ui import run_summary_screen
        from ui.play_ui import run_play_screen

        if self.state == "home":
            self.state = run_home_screen(self, events)
            if self.state == "start_game":
                self.start_new_run()
        elif self.state == "gacha":
            self.state = run_gacha_screen(self, events)
        elif self.state == "character":
            self.state = run_character_screen(self, events)
        elif self.state == "dungeon_select":
            self.state = run_dungeon_select_screen(self, events)
        elif self.state == "summary":
            self.state = run_summary_screen(self, events)
            if self.state == "home":
                self.init_game_vars() # Clean up after viewing summary
        elif self.state == "play":
            self.state = run_play_screen(self, dt, events)
        elif self.state == "quit":
            self.running = False

###########
####EoF####
###########