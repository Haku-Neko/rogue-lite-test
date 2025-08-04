########################################
#This is the start of systems/combat.py#
########################################

def do_enemy_collisions(player, enemies, bosses, dt):
    # contact damage over time
    for e in enemies:
        if e.rect.colliderect(player.rect):
            player.take_damage(e.dmg * dt)
    for b in bosses:
        if b.rect.colliderect(player.rect):
            player.take_damage(b.dmg * dt)

###########
####EoF####
###########