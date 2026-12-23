scoreboard players set #tick hades.timer 0
scoreboard players enable @a hades.mode
execute as @a[scores={hades.mode=1..}] if items entity @s weapon.mainhand minecraft:trident[minecraft:custom_name="Тризубець Зевса"] run function hades:mode
scoreboard players set @a[scores={hades.mode=1..}] hades.mode 0
execute as @a at @s unless dimension minecraft:the_nether unless dimension minecraft:the_end as @e[type=minecraft:item,distance=..2.5] at @s if items entity @s contents #hades:keys if data entity @s Thrower run function hades:gate
