####################################
#This is the start of ui/play_ui.py#
####################################

import pygame
from core.utils import T, lerp
from settings import BG_COLOR, CAMERA_LERP
from systems.combat import do_enemy_collisions
from systems.level import xp_needed_for, roll_buffs
from entities.exp import ExpOrb

def draw_parallax_bg(screen, images, camera_offset):
    w, h = screen.get_size()
    bg1 = images["bg1"]
    bg2 = images["bg2"]
    
    # Scale backgrounds to fit the screen width, maintaining aspect ratio
    bg1_scaled = pygame.transform.scale(bg1, (w, int(w * bg1.get_height() / bg1.get_width())))
    bg2_scaled = pygame.transform.scale(bg2, (w, int(w * bg2.get_height() / bg2.get_width())))

    # Parallax effect based on camera offset
    screen.blit(bg2_scaled, (0 - camera_offset.x * 0.1, 0 - camera_offset.y * 0.1))
    screen.blit(bg1_scaled, (0 - camera_offset.x * 0.2, 0 - camera_offset.y * 0.2))

def run_play_screen(gs, dt, events):
    # --- UNPACK GAME STATE ---
    screen, ui, player, spawner = gs.screen, gs.ui, gs.player, gs.spawner
    enemies, bosses, projectiles = gs.enemies, gs.bosses, gs.projectiles
    effects, fx_group, exp_group = gs.effects, gs.fx_group, gs.exp_group
    shake = gs.shake
    
    keys = pygame.key.get_pressed()
    mouse_pos_screen = pygame.mouse.get_pos()
    mouse_pos_world = pygame.Vector2(mouse_pos_screen) + gs.camera_offset

    # --- EVENT HANDLING ---
    for event in events:
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                # TODO: Add a pause menu instead of directly going to summary
                gs.summary_data = {
                    "score": gs.score, "time": spawner.time_alive, "wave": spawner.wave,
                    "enemies": spawner.enemies_defeated, "elites": spawner.elites_defeated,
                    "bosses": spawner.bosses_defeated
                }
                return "summary"
            if gs.paused_for_level:
                choice = None
                if event.key == pygame.K_1: choice = 0
                if event.key == pygame.K_2: choice = 1
                if event.key == pygame.K_3: choice = 2
                if choice is not None and choice < len(gs.level_choices):
                    player.apply_buff(gs.level_choices[choice])
                    gs.paused_for_level = False

    if gs.paused_for_level:
        ui.draw_levelup(gs.level_choices)
        return "play"

    # --- UPDATE ---
    player.update(dt, keys, mouse_pos_world)
    player.weapon.update(dt)

    if player.weapon.ready():
        player.weapon.trigger(player, enemies, bosses, projectiles, fx_group)

    enemies.update(dt, player.pos)
    bosses.update(dt, player.pos, projectiles, player)
    projectiles.update(dt, enemies, bosses, player, effects, fx_group, shake)
    effects.update(dt)
    fx_group.update(dt)
    exp_group.update(dt, player)
    shake.update(dt)
    
    game_over = spawner.update(dt, enemies, bosses, player.pos)
    if game_over == "complete":
        # Handle game completion
        pass
        
    do_enemy_collisions(player, enemies, bosses, dt)

    # Check for player death
    if not player.is_alive():
        gs.summary_data = {
            "score": gs.score, "time": spawner.time_alive, "wave": spawner.wave,
            "enemies": spawner.enemies_defeated, "elites": spawner.elites_defeated,
            "bosses": spawner.bosses_defeated
        }
        return "summary"

    # Check for level up
    needed_xp = xp_needed_for(player.level)
    if player.xp >= needed_xp:
        player.xp -= needed_xp
        player.on_level_up()
        gs.level_choices = roll_buffs()
        gs.paused_for_level = True

    # --- CAMERA ---
    target_cam = player.pos - pygame.Vector2(gs.width / 2, gs.height / 2)
    gs.camera_offset.x = lerp(gs.camera_offset.x, target_cam.x, CAMERA_LERP)
    gs.camera_offset.y = lerp(gs.camera_offset.y, target_cam.y, CAMERA_LERP)
    shakescaleable_offset = shake.offset()
    effective_camera_offset = gs.camera_offset + shake_offset

    # --- DRAW ---
    screen.fill(BG_COLOR)
    draw_parallax_bg(screen, gs.images, effective_camera_offset)

    for thing in list(exp_group) + list(enemies) + list(bosses):
        thing.draw(screen, effective_camera_offset)
    
    player.draw(screen, effective_camera_offset)
    
    for p in projectiles:
        pygame.draw.rect(screen, (255, 255, 0), p.rect.move(-effective_camera_offset.x, -effective_camera_offset.y))
        
    for e in effects:
        e.draw(screen, effective_camera_offset)
        
    for f in fx_group:
        screen.blit(f.image, f.rect.move(-effective_camera_offset.x, -effective_camera_offset.y))

    # --- UI DRAW ---
    xp_pct = player.xp / needed_xp if needed_xp > 0 else 1
    ui.draw_hud(player, spawner.time_alive, spawner.wave, xp_pct, gs.score)

    return "play"
                
###########
####EoF####
###########