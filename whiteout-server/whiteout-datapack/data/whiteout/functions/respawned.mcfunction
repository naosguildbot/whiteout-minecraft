scoreboard players reset @s wo.deaths
# No bed (or it was broken): wake up somewhere else in the storm
execute unless data entity @s SpawnX run tellraw @s {"text":"You come to somewhere else in the storm. Your things are where you fell.","color":"gray","italic":true}
execute unless data entity @s SpawnX run function whiteout:scatter
