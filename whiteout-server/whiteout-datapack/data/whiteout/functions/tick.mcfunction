# New players: scatter them, kit them out, welcome them
execute as @a[tag=!wo.arrived] at @s run function whiteout:arrive
# Players who died and are alive again (@e skips dead players)
execute as @e[type=player,scores={wo.deaths=1..}] at @s run function whiteout:respawned
# No creepers. The biome modifier stops them spawning; this catches any from elsewhere
kill @e[type=minecraft:creeper]
