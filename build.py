import zipfile,os,json
z=zipfile.ZipFile(os.path.expandvars(r'%APPDATA%\.minecraft\versions\26.3\26.3.jar'))
def read(n):return json.loads(z.read('data/minecraft/'+n+'.json'))
from pathlib import Path
import random,math,struct,gzip
M='minecraft:'
H='hades:'
U=H+'underworld'
L=H+'leaf_island'
O=M+'overworld'
def file(n):
 p=Path(n);p.parent.mkdir(parents=True,exist_ok=True);return p
def put(n,d):
 file(n).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n','utf8')
def out(n,d,ns='hades'):put('data/'+ns+'/'+n+'.json',d)
def wg(n,d):out('worldgen/'+n,d)
put('pack.mcmeta',dict(pack=dict(description='Hades Realm & Leaf Archipelago (Vanilla 26.3+)',pack_format=121,min_format=121,max_format=140)))
B=[H+x for x in ['styx_banks','bone_wastes','sculk_abyss']]
for id,base,attr in [(U,'the_nether',{'visual/fog_color':'#350617','visual/fog_end_distance':42.,'visual/fog_start_distance':2.,'gameplay/sky_light_level':0.,'gameplay/respawn_anchor_works':False,'visual/sun_angle':180.}),(L,'overworld',{'visual/sun_angle':0.,'visual/sky_light_factor':1.,'gameplay/sky_light_level':15.,'visual/sky_color':'#75bbff','visual/cloud_height':180.})]:
 d=read('dimension_type/'+base)
 d.update(coordinate_scale=1.,has_fixed_time=True,ambient_light=0. if id==U else .35,timelines=[])
 d['default_clock']=id
 out('world_clock/'+id[6:],{})
 if id==U:d.update(min_y=-64,height=192,logical_height=192)
 d['attributes'].update({M+k:v for k,v in attr.items()})
 out('dimension_type/'+id[6:],d)
n=read('worldgen/noise_settings/caves')
n.update(default_block=M+'deepslate',default_fluid=M+'lava',sea_level=12,material_rule=H+'caves')
n['noise_router']['temperature']=read('worldgen/noise_settings/nether')['noise_router']['temperature']
# Narrow channels crossing the lava plane, limited to a band around Y=13.
def op(kind,left,right):return dict(type=M+kind,left=left,right=right)
def absolute(term):return dict(type=M+'abs',input=term)
ridge=dict(type=M+'noise',noise=M+'ridge',xz_scale=1.5,y_scale=0.)
vertical=dict(type=M+'gradient',axis='y',from_coordinate=3,to_coordinate=23,from_value=-.2,to_value=.2)
river=op('add',op('add',absolute(ridge),absolute(vertical)),-.115)
n['noise_router']['final_density']=op('min',n['noise_router']['final_density'],river)
wg('noise_settings/caves',n)
def cond(c,r):return dict(type=M+'condition',if_true=c,then_run=r)
def block(b):return dict(type=M+'block',result_state=M+b)
def seq(*x):return dict(type=M+'sequence',sequence=x)
wg('material_rule/caves',seq(M+'bedrock_floor',M+'bedrock_roof',*[cond(dict(type=M+'biome',biome_is=b),r) for b,r in zip(B,[seq(cond(M+'on_floor',block('soul_sand')),cond(M+'under_floor',block('blackstone')),cond(M+'on_ceiling',block('basalt'))),cond(M+'on_floor',block('soul_soil')),cond(M+'under_floor',block('sculk'))])]))
out('dimension/underworld',dict(type=U,generator=dict(type=M+'noise',settings=H+'caves',biome_source=dict(type=M+'multi_noise',biomes=[dict(biome=b,parameters=dict(temperature=t,humidity=0,continentalness=0,erosion=0,weirdness=0,depth=0,offset=0)) for b,t in zip(B,[-.48,0,.48])]))))
out('dimension/leaf_island',dict(type=L,generator=dict(type=M+'flat',settings=dict(biome=L,features=False,lakes=False,layers=[dict(block=M+'air',height=1)],structure_overrides=[H+'outer_islands']))))
v=read('worldgen/biome/the_void');v['features']=[]
wg('biome/leaf_island',v)
for i,b in enumerate(B):
 d=read('worldgen/biome/basalt_deltas')
 a=d['attributes'];a[M+'visual/fog_color']=['#410818','#300914','#100819'][i]
 a[M+'gameplay/natural_mob_spawns']['argument']=dict(spawn_costs={M+'warden':dict(charge=1.,energy_budget=.012)},spawns_by_category=dict(monster=[dict(type=M+'warden',weight=1,count=1),dict(type=M+'wither_skeleton',weight=45,count=1)]))
 d.update(carvers=[],features=[[]]*7+[[H+['fire','bones','shriekers'][i]]])
 wg('biome/'+b[6:],d)
f=read('worldgen/placed_feature/fossil_upper')
f['placement'][0]['chance']=3
f['feature']=H+'bones'
g=read('worldgen/feature/fossil_coal')
g.update(overlay_structures=g['fossil_structures'],overlay_processors=M+'fossil_rot',max_empty_corners_allowed=7)
wg('feature/bones',g);wg('placed_feature/bones',f)
for key,support,item in [('fire','soul_sand','soul_fire'),('shriekers','sculk','sculk_shrieker')]:
 f=read('worldgen/placed_feature/patch_soul_fire')
 f['placement'][-1]['predicate']['predicates'][1]['blocks']=M+support
 f['placement'][0]['count']=5
 f['feature']=dict(type=M+'simple_block',to_place=dict(id=M+item))
 wg('placed_feature/'+key,f)
for key,biomes,count,dist,spread,y in [('outer_islands',[L],6,12,2,54),('hades_altar',B,10,24,3,48)]:
 id=H+key
 wg('structure_set/'+key,dict(placement=dict(type=M+'concentric_rings',count=count,distance=dist,spread=spread,salt=0,preferred_biomes=biomes),structures=[dict(structure=id,weight=1)]))
 wg('structure/'+key,dict(type=M+'jigsaw',biomes=biomes,start_pool=id,start_height=dict(absolute=y),size=0,max_distance_from_center=48,use_expansion_hack=False,step='surface_structures',spawn_overrides={}))
 wg('template_pool/'+key,dict(fallback=M+'empty',elements=[dict(weight=1,element=dict(element_type=M+'single_pool_element',location=H+k,processors=M+'empty',projection='rigid')) for k in (['grove','canopy','orchard'] if count==6 else [key])]))
def num(n):return dict(type=M+'uniform',min=n[0],max=n[1]) if isinstance(n,tuple) else n
def item(name,count=1,**components):
 e=dict(type=M+'item',name=M+name);mods=[]
 if count!=1:mods.append(dict(type=M+'set_count',count=num(count)))
 if components:mods.append(dict(type=M+'set_components',components={M+k:v for k,v in components.items()}))
 if mods:e['modifier']=mods
 return e
def pool(entries,rolls=1,**kw):return dict(entries=entries,rolls=num(rolls),**kw)
def nested(*p):return dict(type=M+'loot_table',value=dict(pools=p))
def chest(name,*p):out('loot_table/chests/'+name,dict(type=M+'chest',pools=p))
check=dict(type=M+'location_check',predicate=dict(dimension=U))
head=item('wither_skeleton_skull',custom_name='Череп Стража Аїда')
head['condition']=check
out('loot_table/entities/warden',dict(type=M+'entity',random_sequence=M+'entities/warden',pools=[pool([dict(type=M+'alternatives',children=[head,item('sculk_catalyst')])])]),'minecraft')
zeus='Тризубець Зевса'
chest('hades_treasure',pool([item('trident',custom_name=zeus,enchantments=dict(channeling=1,riptide=3,loyalty=3,impaling=5,unbreaking=10)),item('netherite_hoe',custom_name='Коса Аїда',enchantments=dict(fortune=20,unbreaking=10)),item('spawner'),item('end_portal_frame',3)]),
 pool([nested(*[pool([e]) for e in [item('bedrock',(1,2)),item('light',(8,16),block_state=dict(level='15')),item('barrier',(4,8))]])]),
 pool([item('player_head'),item('dragon_head'),item('reinforced_deepslate',(4,8)),nested(pool([item(x+'_spawn_egg') for x in 'villager allay blaze iron_golem'.split()])),item('potion',custom_name='Еліксир Тіні',potion_contents=dict(custom_effects=[dict(id=M+'invisibility',duration=36000,show_particles=False)]))],2))
def group(s):
 return [item(x,(int(a),int(b))) for row in s.split('|') for a,b,*names in [row.split()] for x in names]
chest('leaf_decor',pool(group('16 32 pale_oak_planks pale_oak_log birch_planks calcite white_concrete|12 24 smooth_quartz|8 16 chiseled_quartz_block|4 8 pearlescent_froglight ochre_froglight sea_lantern'),(2,3)),pool(group('4 8 lantern white_candle yellow_candle flowering_azalea|4 12 iron_chain|1 2 spore_blossom painting pale_oak_sapling cherry_sapling|8 16 glow_berries|2 4 flower_pot pale_oak_hanging_sign glow_item_frame|16 32 white_stained_glass')+[item('bee_nest')],(3,4)),pool([item(x+'_spawn_egg') for x in 'allay parrot fox sniffer bee axolotl'.split()],condition=dict(type=M+'random_chance',chance=.2)))
for key,mat,adj,color,armor,factor,tier,dur,speed,enchant,damage in [
 ('emerald','emerald','Смарагдов',0x00b966,[2.5,7,5.5,2.5],23,'iron',750,7,12,[5.5,3.5,8.5,4.5,1]),
 ('amethyst','amethyst_shard','Аметистов',0x9933ee,[2,5,3,1],7,'gold',32,12,22,[3,1,6,1.5,0]),
 ('lapis','lapis_lazuli','Лазуритов',0x153bee,[2,5,3,1],7,'gold',32,12,22,[3,1,6,1.5,0]),
 ('redstone','redstone','Редстоунов',0xf31517,[1,4,2,1],6,'stone',80,8,10,[2.5,1,5,1,0]),
 ('wood','#minecraft:planks',"Дерев’ян",0x895028,[.5,2,1,.5],3,'',0,0,5,[])]:
 for i,part in enumerate('helmet chestplate leggings boots sword pickaxe axe shovel hoe'.split()):
  if i>=4 and not tier:break
  base=('leather' if i<4 else 'golden' if tier=='gold' else tier)+'_'+part
  r=read('recipe/'+base)
  r['key']['X']=mat if mat.startswith('#') else M+mat
  name=adj+['ий шолом','ий нагрудник','і штани','і чоботи','ий меч','е кайло','а сокира','а лопата','а мотика'][i]
  def mod(stat,value):return dict(type=M+stat,amount=value,id=H+key+'_'+part+'_'+stat,operation='add_value',slot=['head','chest','legs','feet'][i] if i<4 else 'mainhand')
  c=dict(item_name=name,enchantable=dict(value=(25 if i<4 and tier=='gold' else enchant)))
  if i<4:
   c.update(max_damage=factor*[11,16,15,13][i],dyed_color=color,attribute_modifiers=[mod('armor',armor[i])])
  else:
   c.update(max_damage=dur,attribute_modifiers=[mod('attack_damage',damage[i-4]),mod('attack_speed',[-2.4,-2.8,-3.1,-3,-1 if tier=='iron' else -3][i-4])])
   if part!='sword':
    c['tool']=dict(rules=[dict(blocks='#minecraft:incorrect_for_'+tier+'_tool',correct_for_drops=False),dict(blocks='#minecraft:mineable/'+part,speed=speed,correct_for_drops=True)],damage_per_block=1)
  r['result']['components']={M+k:v for k,v in c.items()}
  out('recipe/'+key+'_'+part,r)
def integer(i):return struct.pack('>i',i)
def string(s):
 b=s.encode();return struct.pack('>H',len(b))+b
def tag(x):return bytes([{int:3,str:8,list:9,dict:10}[type(x)]])
def encode(x):
 if isinstance(x,int):return integer(x)
 if isinstance(x,str):return string(x)
 if isinstance(x,list):return (tag(x[0]) if x else b'\0')+integer(len(x))+b''.join(map(encode,x))
 return b''.join(tag(v)+string(k)+encode(v) for k,v in x.items())+b'\0'
def template(key,size):
 palette=[];blocks=[];cells={}
 def setb(x,y,z,b,**props):
  state=dict(id=M+b)
  if props:state['properties']=props
  if state not in palette:palette.append(state)
  cells[x,y,z]=palette.index(state)
 if key=='hades_altar':
  for x in range(11):
   for z0 in range(11):
    t=max(abs(x-5),abs(z0-5))
    for y in range(8):
     b='air'
     if y in [0,7] or t==5:b='polished_blackstone_bricks'
     if t==5 and (abs(x-5)<2 or abs(z0-5)<2) and 1<=y<=4:b='air'
     if abs(x-5)==abs(z0-5)==3:b='soul_lantern' if y==3 else 'chiseled_polished_blackstone'
     if y==1 and t<3:b='gilded_blackstone' if t==1 else 'polished_blackstone'
     setb(x,y,z0,b)
  chestpos=(5,2,5)
 else:
  rng=random.Random(key)
  leaves=['oak_leaves','pale_oak_leaves','birch_leaves','azalea_leaves']
  def leaf(x,y,z,b):setb(x,y,z,b,persistent='true',distance='7',waterlogged='false')
  for x in range(31):
   for k in range(31):
    r=math.hypot(x-15,k-15)+rng.uniform(-.55,.55)
    if r>14:continue
    for y in range(max(0,int(10*(r/14)**2)),11):leaf(x,y,k,rng.choice(leaves))
  for i in range(14):
   angle=math.tau*i/14
   rad=11 if i%2 else 7
   x=15+round(rad*math.cos(angle));k=15+round(rad*math.sin(angle))
   h=rng.randint(15,19);b=rng.choice(leaves)
   for y in range(11,h):leaf(x,y,k,'pale_oak_leaves')
   for dx in range(-3,4):
    for dz in range(-3,4):
     for dy in range(-2,3):
      if dx*dx+dz*dz+dy*dy*1.8<=9:leaf(x+dx,h+dy,k+dz,b)
  for k in range(6,25,2):
   x=max(a for a,y,c in cells if c==k and y==10)
   for y in range(10,rng.randint(2,7),-1):setb(x+1,y,k,'vine',west='true')
  chestpos=(rng.randint(19,23),9,rng.randint(11,19))
 setb(*chestpos,'chest',facing='north')
 for pos,index in cells.items():
  assert all(0<=p<s for p,s in zip(pos,size))
  rec=dict(pos=list(pos),state=index)
  if pos==chestpos:rec['nbt']=dict(id=M+'chest',LootTable=H+'chests/'+('hades_treasure' if key=='hades_altar' else 'leaf_decor'))
  blocks.append(rec)
 raw=b'\x0a\0\0'+encode(dict(size=size,entities=[],blocks=blocks,palette=palette,DataVersion=5023))
 file('data/hades/structure/'+key+'.nbt').write_bytes(gzip.compress(raw,mtime=0))
template('hades_altar',[11,8,11])
for key in ['grove','canopy','orchard','origin']:template(key,[31,22,31])

def fn(key,*lines):
 file('data/hades/function/'+key+'.mcfunction').write_text('\n'.join(lines)+'\n','utf8')
for k in ['tick','load']:out('tags/function/'+k,dict(values=[H+k]),'minecraft')
fn('load','time of hades:underworld set 18000','time of hades:underworld pause','time of hades:leaf_island set 6000','time of hades:leaf_island pause',*[f'scoreboard objectives add hades.{k} dummy' for k in ['x','y','z','timer']], 'scoreboard objectives add hades.mode trigger','execute unless data storage hades:state ready run function hades:prepare')
fn('prepare',*[f'execute in {d} run forceload add -16 -16 {16 if d==L else 15} {16 if d==L else 15}' for d in [U,L]],'schedule function hades:setup 1s replace')
fn('setup',*[f'execute in {d} unless loaded {x} 64 {k} run return run schedule function hades:setup 10t replace' for d in [U,L] for x in ([-1,0,16] if d==L else [-1,0]) for k in ([-1,0,16] if d==L else [-1,0])],
 'execute unless data storage hades:state island in hades:leaf_island store success storage hades:state island byte 1 run place template hades:origin -15 54 -15',
 'execute unless data storage hades:state {island:1b} run return run function hades:retry',
 'execute in hades:underworld positioned 0 64 0 run function hades:hall',
 *[f'execute in {d} run forceload remove -16 -16 {16 if d==L else 15} {16 if d==L else 15}' for d in [U,L]],'data modify storage hades:state ready set value 1b')
fn('retry','data remove storage hades:state island','schedule function hades:setup 1s replace')
fn('hall','fill ~-6 ~ ~-6 ~6 ~6 ~6 minecraft:polished_blackstone_bricks hollow','fill ~-5 ~ ~-5 ~5 ~ ~5 minecraft:polished_blackstone_slab[type=bottom]',*[f'setblock ~{x} ~5 ~{k} minecraft:soul_lantern[hanging=true]' for x in [-4,4] for k in [-4,4]])
match='minecraft:trident[minecraft:custom_name="'+zeus+'"]'
fn('tick','scoreboard players add #tick hades.timer 1','execute if score #tick hades.timer matches 5.. run function hades:scan',f'execute as @e[type=minecraft:trident,tag=!hades.struck] at @s if items entity @s contents {match} run function hades:impact')
fn('impact','execute if entity @s[nbt={inGround:1b}] run return run function hades:strike','execute if entity @s[nbt={DealtDamage:1b}] run function hades:strike')
fn('strike','tag @s add hades.struck','summon minecraft:lightning_bolt ~ ~ ~')
fn('scan','scoreboard players set #tick hades.timer 0','scoreboard players enable @a hades.mode',f'execute as @a[scores={{hades.mode=1..}}] if items entity @s weapon.mainhand {match} run function hades:mode','scoreboard players set @a[scores={hades.mode=1..}] hades.mode 0','execute as @a at @s unless dimension minecraft:the_nether unless dimension minecraft:the_end as @e[type=minecraft:item,distance=..2.5] at @s if items entity @s contents #hades:keys if data entity @s Thrower run function hades:gate')
out('tags/item/keys',dict(values=[M+x for x in ['ghast_tear','bone_meal','pale_oak_sapling']]))
fn('mode','execute if items entity @s weapon.mainhand *[minecraft:enchantments~[{enchantments:"minecraft:riptide"}]] run return run item modify entity @s weapon.mainhand hades:throw','item modify entity @s weapon.mainhand hades:spin')
for k,level in [('throw',0),('spin',3)]:out('item_modifier/'+k,dict(type=M+'set_enchantments',enchantments={M+'riptide':level,M+'channeling':int(level>0)}))

fn('gate','execute unless dimension minecraft:overworld unless dimension hades:underworld unless dimension hades:leaf_island run return 0','execute unless data storage hades:state ready run return 0','execute unless entity @a[distance=..2.5] run return 0','execute if items entity @s contents minecraft:ghast_tear unless dimension hades:leaf_island run return run function hades:frame/dark','execute unless items entity @s contents minecraft:ghast_tear unless dimension hades:underworld run function hades:frame/leaf')
for key,material,d,particle in [('dark','gilded_blackstone',U,'soul_fire_flame'),('leaf','pale_oak_log',L,'end_rod')]:
 lines=[]
 for axis in range(2):
  for x0 in [-1,0]:
   for y0 in [0,-1,-2]:
    checks=[]
    for x,y in [(x,y) for x in range(-1,3) for y in [-1,3]]+[(x,y) for x in [-1,2] for y in range(3)]+[(x,y) for x in range(2) for y in range(3)]:
     a=x+x0
     checks.append(f'if block ~{a if axis==0 else 0} ~{y+y0} ~{a if axis else 0} minecraft:'+(material if x in [-1,2] or y in [-1,3] else 'air'))
    lines.append('execute '+' '.join(checks)+' run return run function hades:open/'+key)
 fn('frame/'+key,*lines)
 fn('open/'+key,f'particle minecraft:{particle} ~ ~1 ~ 0.55 1 0.55 0.04 75','playsound minecraft:block.portal.travel master @a[distance=..12] ~ ~ ~ 0.6 1.2',f'execute if dimension {d} as @a[distance=..2.5] run function hades:back',f'execute if dimension {O} as @a[distance=..2.5] at @s run function hades:enter/{key}','item modify entity @s contents hades:consume')
 fn('enter/'+key,*[f'execute store result score @s hades.{c} run data get entity @s Pos[{i}] 64' for i,c in enumerate('xyz')],f'execute in {d} run teleport @s 0.5 65 0.5','effect give @s minecraft:resistance 6 4 true')
out('item_modifier/consume',dict(type=M+'set_count',count=-1,add=True))
fn('back','execute unless score @s hades.y = @s hades.y run return run execute in minecraft:overworld positioned 0 0 0 positioned over motion_blocking run teleport @s ~ ~ ~',*[f'execute store result storage hades:return {c} double 0.015625 run scoreboard players get @s hades.{c}' for c in 'xyz'],'function hades:home with storage hades:return')
fn('home','$execute in minecraft:overworld run teleport @s $(x) $(y) $(z)')

