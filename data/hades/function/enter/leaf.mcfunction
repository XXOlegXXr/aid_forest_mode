execute store result score @s hades.x run data get entity @s Pos[0] 64
execute store result score @s hades.y run data get entity @s Pos[1] 64
execute store result score @s hades.z run data get entity @s Pos[2] 64
execute in hades:leaf_island run teleport @s 0.5 65 0.5
effect give @s minecraft:resistance 6 4 true
