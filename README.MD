Rogue-lite Prototype (Pygame)

Setup
1) Install Python 3.10+ and pip install pygame
2) Create the folder structure and place the files as listed.
3) Put images into game/data/images/ with names:
   - player.png, enemy.png
   - sword.png, claymore.png, polearm.png, bow.png, catalyst.png
   - projectile.png
   If missing, the game will draw colored boxes with labels.

Run
python -m game.main

Controls
- WASD to move
- Mouse to aim
- Left-click or Space to attack
- 1..5 to change weapon (sword, claymore, polearm, bow, catalyst)
- Level up pauses the game. Press 1/2/3 to pick a buff.
- R to restart after death

Notes
- The code is modular for extension. Add enemy types, status effects, or maps.
- Balance values in settings.py.
- Weapons:
  - Sword: quick arc
  - Claymore: slow, heavy, strong knockback
  - Polearm: longer reach, narrow arc
  - Bow: ranged projectile
  - Catalyst: ranged projectile with AoE on hit
- Buffs include damage, attack speed, move speed, crit rate/damage, max HP, heal on level, lifesteal.
