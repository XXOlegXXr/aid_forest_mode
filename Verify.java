import net.minecraft.server.*;
import net.minecraft.server.packs.repository.*;
import net.minecraft.world.level.*;
import net.minecraft.core.registries.Registries;
class Verify {
 public static void main(String[] args) throws Exception {
 net.minecraft.SharedConstants.tryDetectVersion();
 Bootstrap.bootStrap();
 var repo=ServerPacksSource.createPackRepository(java.nio.file.Path.of("checkpacks"),new net.minecraft.world.level.validation.DirectoryValidator(p->false));
 var config=new WorldLoader.InitConfig(new WorldLoader.PackConfig(repo,WorldDataConfiguration.DEFAULT,false,true),net.minecraft.commands.Commands.CommandSelection.DEDICATED,net.minecraft.server.permissions.LevelBasedPermissionSet.GAMEMASTER);
 var pool=java.util.concurrent.ForkJoinPool.commonPool();
 WorldLoader.load(config,c->{
 System.out.println(c.datapackDimensions().lookupOrThrow(Registries.LEVEL_STEM).keySet());
  var world=c.datapackWorldRegistries();
 for(var stem:c.datapackDimensions().lookupOrThrow(Registries.LEVEL_STEM)){
 var gen=stem.generator();
 var ns=gen instanceof net.minecraft.world.level.levelgen.NoiseBasedChunkGenerator ng ? ng.generatorSettings().value() : world.lookupOrThrow(Registries.NOISE_SETTINGS).getOrThrow(net.minecraft.world.level.levelgen.NoiseGeneratorSettings.CAVES).value();
 var rand=net.minecraft.world.level.levelgen.RandomState.create(world.lookupOrThrow(Registries.NOISE),42,ns);
 var state=gen.createState(world.lookupOrThrow(Registries.STRUCTURE_SET),rand,42);
 state.ensureStructuresGenerated();
 for(var ref:state.possibleStructureSets()){
 var set=ref.value();
 if(set.placement() instanceof net.minecraft.world.level.levelgen.structure.placement.ConcentricRingsStructurePlacement ring)
 System.out.println("positions="+state.getRingPositionsFor(ring).stream().distinct().count());
 }
 }
 for(var name:java.util.List.of("origin","canopy","grove","orchard","hades_altar")){
 var template=new net.minecraft.world.level.levelgen.structure.templatesystem.StructureTemplate();
 try{template.load(world.lookupOrThrow(Registries.BLOCK),net.minecraft.nbt.NbtIo.readCompressed(java.nio.file.Path.of("data/hades/structure/"+name+".nbt"),net.minecraft.nbt.NbtAccounter.unlimitedHeap()));}catch(Exception e){throw new RuntimeException(e);}
 System.out.println(name+" "+template.getSize());
 }
 return new WorldLoader.DataLoadOutput<>(1,c.datapackDimensions());},
 (m,r,l,d)->{System.out.println(r.getFunctionLibrary().getFunctions().keySet());System.out.println("Recipes="+r.getRecipeManager().getRecipes().stream().filter(h->h.id().toString().contains("hades:")).count());System.out.println("Loot="+r.fullRegistries().lookup().lookupOrThrow(Registries.LOOT_TABLE).listElementIds().filter(h->h.toString().contains("hades:") || h.toString().contains("minecraft:entities/warden")).toList());return 1;},pool,Runnable::run).join();
 System.exit(0);
 }
}


