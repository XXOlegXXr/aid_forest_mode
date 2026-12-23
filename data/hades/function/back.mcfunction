execute unless score @s hades.y = @s hades.y run return run execute in minecraft:overworld positioned 0 0 0 positioned over motion_blocking run teleport @s ~ ~ ~
execute store result storage hades:return x double 0.015625 run scoreboard players get @s hades.x
execute store result storage hades:return y double 0.015625 run scoreboard players get @s hades.y
execute store result storage hades:return z double 0.015625 run scoreboard players get @s hades.z
function hades:home with storage hades:return
