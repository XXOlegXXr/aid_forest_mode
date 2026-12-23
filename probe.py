import zipfile,os,json
z=zipfile.ZipFile(os.path.expandvars(r'%APPDATA%\.minecraft\versions\26.3\26.3.jar'))
def read(n):return json.loads(z.read('data/minecraft/'+n+'.json'))
for n in ['dimension_type/overworld','worldgen/biome/basalt_deltas','loot_table/entities/warden','worldgen/structure/igloo','recipe/iron_sword','worldgen/configured_feature/fossil_upper']:
 try:print(read(n))
 except:pass
print([n for n in z.namelist() if 'noise_settings/' in n or 'Trident.class' in n])
