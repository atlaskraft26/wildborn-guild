"""Read-only UE 5.9 editor inspection. Never saves a map or modifies an asset."""
import json, pathlib, hashlib
import unreal
ROOT=pathlib.Path(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir())).resolve()
assert ROOT.name=="Wildborn-Combined-Valley-20261229" and (ROOT/".WB_COMBINED_ISOLATED").exists()
expected={
"SM_NestPine.uasset":("ec1602b4f51affbcde816adc658003f85c69d54f0b3738c56429ed99ab5d043f",918924),
"M_PineStudy.uasset":("1c7aea8384d8259473e870de9269a6a567805cc926a4fe807c93b930f8024a80",4965),
"NestPine.umap":("274ce2503499450fdb15618b8557cfc77871247b481fd7330abec0f3fb171aa2",18539)}
for name,(sha,size) in expected.items():
    p=ROOT/"Content"/name
    assert p.is_file() and p.stat().st_size==size and hashlib.sha256(p.read_bytes()).hexdigest()==sha,name
L=unreal.EditorAssetLibrary
A=unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
E=unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
mesh=L.load_asset("/Game/SM_NestPine")
mat=L.load_asset("/Game/M_PineStudy")
assert isinstance(mesh,unreal.StaticMesh) and isinstance(mat,unreal.MaterialInterface)
def vec(x): return [x.x,x.y,x.z]
def rot(x): return [x.roll,x.pitch,x.yaw]
def path(x): return x.get_path_name() if x else None
def bounds(a):
    c,e=a.get_actor_bounds(False)
    return {"center":vec(c),"extent":vec(e)}
def inspect(p,only_relevant=False):
    assert E.load_level(p),p
    out=[]
    for a in A.get_all_level_actors():
        label=a.get_actor_label()
        tags=[str(t) for t in a.get_editor_property("tags")]
        if only_relevant and not (any(t.startswith("Raven") for t in tags) or any(k.lower() in label.lower() for k in ("pine","crow","grab limb","crown support","cup","PlayerStart","landing rock"))): continue
        row={"label":label,"class":a.get_class().get_name(),"tags":tags,"location":vec(a.get_actor_location()),"rotation":rot(a.get_actor_rotation()),"scale":vec(a.get_actor_scale3d()),"bounds":bounds(a),"meshes":[]}
        for c in a.get_components_by_class(unreal.StaticMeshComponent):
            sm=c.get_editor_property("static_mesh")
            row["meshes"].append({"name":c.get_name(),"asset":path(sm),"location":vec(c.get_world_location()),"rotation":rot(c.get_world_rotation()),"scale":vec(c.get_world_scale()),"collision":str(c.get_collision_enabled()),"materials":[path(c.get_material(i)) for i in range(c.get_num_materials())]})
        out.append(row)
    return out
b=mesh.get_bounds()
r={"mesh":path(mesh),"mesh_bounds":{"origin":vec(b.origin),"extent":vec(b.box_extent)},"mesh_materials":[path(mesh.get_material(i)) for i in range(len(mesh.get_editor_property("static_materials")))],"prototype":inspect("/Game/NestPine"),"valley":inspect("/Game/Wildborn/RavenValley/Lvl_RavenValley",True)}
p=ROOT/"Saved"/"Logs"/"WB_PINE_NATIVE_INSPECT.json"
p.parent.mkdir(parents=True,exist_ok=True)
p.write_text(json.dumps(r,indent=2),encoding="utf8")
unreal.log("WB_PINE_NATIVE_INSPECT_PASS "+str(p))
