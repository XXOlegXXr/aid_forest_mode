execute unless dimension minecraft:overworld unless dimension hades:underworld unless dimension hades:leaf_island run return 0
execute unless data storage hades:state ready run return 0
execute unless entity @a[distance=..2.5] run return 0
execute if items entity @s contents minecraft:ghast_tear unless dimension hades:leaf_island run return run function hades:frame/dark
execute unless items entity @s contents minecraft:ghast_tear unless dimension hades:underworld run function hades:frame/leaf
