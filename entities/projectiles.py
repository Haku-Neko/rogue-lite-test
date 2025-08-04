##############################################
#This is the start of entities/projectiles.py#
##############################################

import pygame
from settings import PROJECTILE_SPEED
from core.utils import circle_rect_collision
from core.assets import get_images

IMAGES = None

class Projectile(pygame.sprite.Sprite):
    def __init__(self, pos, direction, owner, name="bow", aoe=False):
        super().__init__()
        global IMAGES
        if IMAGES is None:
            IMAGES = get_images()
        self.image = IMAGES["projectile"]
        self.rect = self.image.get_rect(center=(int(pos.x), int(pos.y)))
        self.pos = pygame.Vector2(pos)
        self.dir = pygame.Vector2(direction).normalize()
        self.owner = owner
        self.timer = 0
        self.lifetime = 2.5
        self.speed = PROJECTILE_SPEED
        self.radius = 10
        self.name = name
        self.aoe = aoe
        self.is_player = True

    def update(self, dt, enemies, bosses, player, effects_group, fx_group, shake):
        self.timer += dt
        if self.timer > self.lifetime:
            self.kill()
            return
        self.pos += self.dir * self.speed * dt
        self.rect.center = (int(self.pos.x), int(self.pos.y))

        # Player projectiles hit enemies and bosses
        if hasattr(self.owner, "is_player") and self.owner.is_player:
            for e in enemies:
                if self.rect.colliderect(e.rect) or circle_rect_collision(self.pos.x, self.pos.y, self.radius, e.rect):
                    dmg = self.owner.damage
                    mult = 0.8 if self.name == "bow" else 0.7
                    if self.name not in ("bow", "catalyst"):
                        mult = 1.0
                    # crit
                    import random
                    if random.random() < self.owner.crit_rate:
                        dmg *= self.owner.crit_damage
                    total = dmg * mult
                    dead = e.hit(total, self.dir, 90)
                    if self.owner.lifesteal > 0:
                        self.owner.heal(total * self.owner.lifesteal)
                    shake.add(2.0)
                    from core.fx import FloatingText
                    fx_group.add(FloatingText(str(int(total)), e.pos, color=(255, 230, 120)))
                    if self.aoe:
                        from systems.effects import Explosion
                        effects_group.add(Explosion(self.pos.xy))
                        for e2 in enemies:
                            if e2 == e:
                                continue
                            if (e2.pos - self.pos).length() <= 68:
                                e2.hit(total * 0.6, (e2.pos - self.pos).normalize(), 60)
                    self.kill()
                    break
            for b in bosses:
                if self.rect.colliderect(b.rect):
                    dmg = self.owner.damage
                    # crit
                    import random
                    if random.random() < self.owner.crit_rate:
                        dmg *= self.owner.crit_damage
                    total = dmg
                    dead = b.hit(total, self.dir, 90)
                    if self.owner.lifesteal > 0:
                        self.owner.heal(total * self.owner.lifesteal)
                    shake.add(2.0)
                    from core.fx import FloatingText
                    fx_group.add(FloatingText(str(int(total)), b.pos, color=(255, 100, 255)))
                    self.kill()
                    break
        # Boss projectiles hit player
        else:
            if self.rect.colliderect(player.rect):
                dmg = self.owner.dmg if hasattr(self.owner, "dmg") else 10
                player.take_damage(dmg)
                shake.add(2.0)
                from core.fx import FloatingText
                fx_group.add(FloatingText(str(int(dmg)), player.pos, color=(255, 80, 80)))
                self.kill()

def update_projectiles(projectiles, dt, enemies, bosses, player, effects, fx_group, shake):
    for p in projectiles:
        p.update(dt, enemies, bosses, player, effects, fx_group, shake)
        
###########
####EoF####
###########