particle minecraft:end_rod ~ ~1 ~ 0.55 1 0.55 0.04 75
playsound minecraft:block.portal.travel master @a[distance=..12] ~ ~ ~ 0.6 1.2
execute if dimension hades:leaf_island as @a[distance=..2.5] run function hades:back
execute if dimension minecraft:overworld as @a[distance=..2.5] at @s run function hades:enter/leaf
item modify entity @s contents hades:consume
