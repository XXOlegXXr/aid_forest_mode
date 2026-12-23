execute in hades:underworld unless loaded -1 64 -1 run return run schedule function hades:setup 10t replace
execute in hades:underworld unless loaded -1 64 0 run return run schedule function hades:setup 10t replace
execute in hades:underworld unless loaded 0 64 -1 run return run schedule function hades:setup 10t replace
execute in hades:underworld unless loaded 0 64 0 run return run schedule function hades:setup 10t replace
execute in hades:leaf_island unless loaded -1 64 -1 run return run schedule function hades:setup 10t replace
execute in hades:leaf_island unless loaded -1 64 0 run return run schedule function hades:setup 10t replace
execute in hades:leaf_island unless loaded -1 64 16 run return run schedule function hades:setup 10t replace
execute in hades:leaf_island unless loaded 0 64 -1 run return run schedule function hades:setup 10t replace
execute in hades:leaf_island unless loaded 0 64 0 run return run schedule function hades:setup 10t replace
execute in hades:leaf_island unless loaded 0 64 16 run return run schedule function hades:setup 10t replace
execute in hades:leaf_island unless loaded 16 64 -1 run return run schedule function hades:setup 10t replace
execute in hades:leaf_island unless loaded 16 64 0 run return run schedule function hades:setup 10t replace
execute in hades:leaf_island unless loaded 16 64 16 run return run schedule function hades:setup 10t replace
execute unless data storage hades:state island in hades:leaf_island store success storage hades:state island byte 1 run place template hades:origin -15 54 -15
execute unless data storage hades:state {island:1b} run return run function hades:retry
execute in hades:underworld positioned 0 64 0 run function hades:hall
execute in hades:underworld run forceload remove -16 -16 15 15
execute in hades:leaf_island run forceload remove -16 -16 16 16
data modify storage hades:state ready set value 1b
