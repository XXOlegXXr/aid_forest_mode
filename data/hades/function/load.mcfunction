time of hades:underworld set 18000
time of hades:underworld pause
time of hades:leaf_island set 6000
time of hades:leaf_island pause
scoreboard objectives add hades.x dummy
scoreboard objectives add hades.y dummy
scoreboard objectives add hades.z dummy
scoreboard objectives add hades.timer dummy
scoreboard objectives add hades.mode trigger
execute unless data storage hades:state ready run function hades:prepare
