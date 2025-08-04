import random
import pygame

class Spawner:
    def __init__(self, area_rect, dungeon):
        self.dungeon = dungeon
        self.area = area_rect
        self.wave = 1
        self.time_alive = 0.0

        self.pending_enemies = 0
        self.pending_elites = 0
        self.pending_bosses = 0

        self.spawn_cooldown = 0.0
        self.spawn_interval = 0.15  # time between individual spawns within a wave

        # stats
        self.enemies_defeated = 0
        self.elites_defeated = 0
        self.bosses_defeated = 0

        self.setup_wave(self.wave)

    def wave_counts(self, wave):
        if wave >= 20:
            enemies = 2 * wave
            elites = 0
            bosses = 1 if wave % 10 == 0 else 0
        elif wave == 1:
            enemies, elites, bosses = 5, 0, 0
        elif wave == 2:
            enemies, elites, bosses = 6, 0, 0
        elif wave == 3:
            enemies, elites, bosses = 7, 0, 0
        elif wave == 4:
            enemies, elites, bosses = 8, 0, 0
        elif wave == 5:
            enemies, elites, bosses = 5, 1, 0
        elif wave == 6:
            enemies, elites, bosses = 10, 0, 0
        elif wave == 7:
            enemies, elites, bosses = 11, 0, 0
        elif wave == 8:
            enemies, elites, bosses = 12, 0, 0
        elif wave == 9:
            enemies, elites, bosses = 13, 0, 0
        elif wave == 10:
            enemies, elites, bosses = 10, 0, 1
        elif wave == 15:
            enemies, elites, bosses = 15, 1, 0
        elif wave == 20:
            enemies, elites, bosses = 20, 0, 1
        else:
            enemies, elites, bosses = wave, 0, 0
        return enemies, elites, bosses

    def setup_wave(self, wave):
        enemies, elites, bosses = self.wave_counts(wave)
        self.pending_enemies = enemies
        self.pending_elites = elites
        self.pending_bosses = bosses
        self.spawn_cooldown = 0.0

    def update(self, dt, enemies_group, bosses_group, player_pos):
        self.time_alive += dt
        self.spawn_cooldown -= dt

        # Spawn in small batches to avoid instant pop
        if self.spawn_cooldown <= 0:
            spawned_any = False
            # Spawn a few per tick for enemies
            batch = min(3, self.pending_enemies)
            for _ in range(batch):
                pos = self.random_edge_spawn(player_pos)
                from entities.enemy import Enemy
                # Scale stats with wave
                scale = 1.0 + 0.06 * self.wave
                enemies_group.add(Enemy(pos, scale=scale))
                self.pending_enemies -= 1
                spawned_any = True

            # Spawn elites
            if self.pending_elites > 0:
                pos = self.random_edge_spawn(player_pos)
                from entities.enemy import Enemy
                scale = 1.0 + 0.12 * self.wave
                elite = Enemy(pos, scale=scale * 2.2)
                # Mark as elite visually if your Enemy supports it, else tint later in draw
                elite.is_elite = True
                enemies_group.add(elite)
                self.pending_elites -= 1
                spawned_any = True

            # Spawn bosses
            if self.pending_bosses > 0:
                pos = self.random_edge_spawn(player_pos)
                from entities.boss import Boss
                boss_name = f"boss{(self.wave // 10) % 3 + 1}"  # boss1,boss2,boss3 cycling
                boss = Boss(pos, name=boss_name)
                # Optionally scale boss stats here, e.g.:
                boss.hp *= (1 + 0.1 * self.wave)
                bosses_group.add(boss)
                self.pending_bosses -= 1
                spawned_any = True

            if spawned_any:
                self.spawn_cooldown = self.spawn_interval

        # If no pending spawns and alive enemies for this wave are cleared, progress to next wave
        if self.pending_enemies == 0 and self.pending_elites == 0 and self.pending_bosses == 0:
            if len(enemies_group) == 0 and len(bosses_group) == 0:
                self.wave += 1
                if self.wave > 50:
                    # Signal game complete
                    return "complete"
                self.setup_wave(self.wave)

    def random_edge_spawn(self, player_pos):
        x, y, w, h = self.area.x, self.area.y, self.area.width, self.area.height
        margin = 60
        side = random.choice(["top", "bottom", "left", "right"])
        if side == "top":
            return pygame.Vector2(random.randint(x, x + w), y - margin)
        if side == "bottom":
            return pygame.Vector2(random.randint(x, x + w), y + h + margin)
        if side == "left":
            return pygame.Vector2(x - margin, random.randint(y, y + h))
        return pygame.Vector2(x + w + margin, random.randint(y, y + h))

    def skip_wave_wait(self):
        self.next_wave_timer = 0

    def get_enemy_image(self, wave):
        idxs = []
        if wave <= 10:
            idxs = [0]
        elif wave <= 20:
            idxs = [1, 0]
        elif wave <= 30:
            idxs = [2, 1, 0]
        elif wave <= 40:
            idxs = [3, 2, 1, 0]
        else:
            idxs = [4, 3, 2, 1, 0]
        return [self.dungeon["enemies"][i] for i in idxs]

###########
####EoF####
###########