scoreboard players add #tick hades.timer 1
execute if score #tick hades.timer matches 5.. run function hades:scan
execute as @e[type=minecraft:trident,tag=!hades.struck] at @s if items entity @s contents minecraft:trident[minecraft:custom_name="Тризубець Зевса"] run function hades:impact
