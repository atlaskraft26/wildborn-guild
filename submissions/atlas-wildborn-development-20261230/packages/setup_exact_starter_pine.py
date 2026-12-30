"""UE 5.9 isolated combined map only; preflight/apply/verify. Exact native pine, scoped support."""
import json, hashlib, math, os, pathlib, traceback
import unreal as U
R=pathlib.Path(U.Paths.convert_relative_path_to_full(U.Paths.project_dir())).resolve()
assert R.name=="Wildborn-Combined-Valley-20261229" and (R/".WB_COMBINED_ISOLATED").is_file(),R
MODE=os.getenv("WB_STARTER_PINE_MODE","preflight")
assert MODE in ("preflight","apply","verify")
assert MODE!="apply" or os.getenv("WB_STARTER_PINE_APPLY")=="YES"
MAP="/Game/Wildborn/RavenValley/Lvl_RavenValley"
SRC="/Game/SM_NestPine"
SOURCEDIGEST="ec1602b4f51affbcde816adc658003f85c69d54f0b3738c56429ed99ab5d043f"
MATDIGEST="1c7aea8384d8259473e870de9269a6a567805cc926a4fe807c93b930f8024a80"
for n,h,l in (("SM_NestPine.uasset",SOURCEDIGEST,918924),("M_PineStudy.uasset",MATDIGEST,4965)):
    p=R/"Content"/n
    assert p.is_file() and p.stat().st_size==l and hashlib.sha256(p.read_bytes()).hexdigest()==h,n
E=U.get_editor_subsystem(U.LevelEditorSubsystem); A=U.get_editor_subsystem(U.EditorActorSubsystem); L=U.EditorAssetLibrary
W=U.get_editor_subsystem(U.UnrealEditorSubsystem).get_editor_world()
assert E.load_level(MAP)
W=U.get_editor_subsystem(U.UnrealEditorSubsystem).get_editor_world()
P=R/"Saved"/"Logs"/("WB_STARTER_PINE_"+MODE+".json")
P.parent.mkdir(exist_ok=True,parents=True)
report={"mode":MODE,"map":MAP,"source_mesh_sha256":SOURCEDIGEST,"source_material_sha256":MATDIGEST,"state":"started","traces":[]}
ROUTE={"RavenCup":(22000,-22000,1100),"RavenA":(22000,-21500,1040),"RavenB":(22000,-20970,960),"RavenC":(22000,-20400,850),"RavenRock":(22000,-19600,650)}
C=ROUTE["RavenCup"]; FLOOR=C[2]-34
# HTML exact source predicts bowl inside x≈1.10m,y≈.016m, floor z≈10.92m.
PINE=(21890.0,-22001.6,-26.0)
HERO="WB exact starter pine (visual)"
PARENT="WB starter pine parent bough top"
BRANCH="WB starter pine parent bough timber"
COLLIDERS=["WB starter pine trunk collision "+str(i) for i in range(3)]
BASE="River pine cup bowl base"
RIMS=["River pine cup rim "+str(i) for i in range(12)]
def vec(v):return [v.x,v.y,v.z]
def v(*p):return U.Vector(*p)
def near(a,b,t=.2):return all(abs(x-y)<=t for x,y in zip(a,b))
def path(a):return a.get_path_name() if a else None
def comp(a):return a.get_editor_property("static_mesh_component")
def sc(a):return vec(a.get_actor_scale3d())
def loc(a):return vec(a.get_actor_location())
def tags(a):return [str(t) for t in a.get_editor_property("tags")]
def label(a):return a.get_actor_label()
def get_by_label(name):
    aa=[a for a in A.get_all_level_actors() if label(a)==name]
    assert len(aa)==1,(name,len(aa))
    return aa[0]
def get_by_tag(name):
    aa=[a for a in A.get_all_level_actors() if name in tags(a)]
    assert len(aa)==1,(name,len(aa))
    return aa[0]
def bounds(a):
    o,e=a.get_actor_bounds(False)
    return vec(o),vec(e)
def snap(a):
    return {"path":path(a),"label":label(a),"loc":loc(a),"scale":sc(a),"rotation":str(a.get_actor_rotation()),"tags":tags(a)}
def collision(a,enabled):
    c=comp(a)
    c.set_collision_profile_name("BlockAll" if enabled else "NoCollision")
    c.set_collision_enabled(U.CollisionEnabled.QUERY_AND_PHYSICS if enabled else U.CollisionEnabled.NO_COLLISION)
    c.set_editor_property("generate_overlap_events",False)
    a.set_actor_enable_collision(enabled)
def hide_runtime(a,hide):
    a.set_actor_hidden_in_game(hide)
    comp(a).set_hidden_in_game(hide)
def spawn(mesh,where,scale,name,material=None,blocking=False,hidden=False,rotation=None):
    a=A.spawn_actor_from_class(U.StaticMeshActor,v(*where),rotation or U.Rotator(),False)
    assert a,name
    a.set_actor_label(name);a.set_folder_path(U.Name("Valley/StarterPine"))
    c=comp(a);assert c.set_static_mesh(mesh) or c.get_editor_property("static_mesh")==mesh
    a.set_actor_scale3d(v(*scale))
    if material:c.set_material(0,material)
    collision(a,blocking);hide_runtime(a,hidden)
    return a
def ray(x,y,z,expect):
    h=U.SystemLibrary.line_trace_single(W,v(x,y,z+5),v(x,y,z-8),U.TraceTypeQuery.TRACE_TYPE_QUERY1,False,[],U.DrawDebugTrace.NONE,False)
    assert h is not None and h.blocking_hit,(x,y,z,"miss")
    assert h.hit_actor in expect,(x,y,z,label(h.hit_actor) if h.hit_actor else None)
    assert h.impact_normal.z>=.55 and abs(h.impact_point.z-z)<=1.0,(x,y,z,vec(h.impact_point),vec(h.impact_normal))
    report["traces"].append({"point":[x,y,z],"impact":vec(h.impact_point),"normal":vec(h.impact_normal),"actor":label(h.hit_actor)})
    return h.impact_point.z
def support(x,y,r,expect):
    zz=[]
    for dx,dy in [(0,0),(r,0),(-r,0),(0,r),(0,-r)] if r else [(0,0)]:
        zz.append(ray(C[0]+x+dx,C[1]+y+dy,FLOOR,expect))
    assert max(zz)-min(zz)<=4,(x,y,r,zz)
def geometry_checks(bowl,parent=None):
    expected=[bowl]+([parent] if parent else [])
    # Actual nest presentation, exact required footprint for whole visual growth
    support(0,0,0,[bowl])
    support(0,0,25,[bowl])
    for sig in (-1,1):
        for scale in (.112,.3,.63,1.):
            distance=15+20.5*(scale-.112)/(1-.112)
            radius=max(2.2,16.5*scale)
            support(0,sig*distance,7.5 if scale==.112 else radius,expected)
            support(0,sig*(distance+4.7),radius,expected)
            support(-40,sig*(distance+4.7),14,expected)
    support(-65,0,14,expected)
    support(-65,0,12,expected)
    # Full player recipient envelope (actual target must be within 25cm Cup).
    for k in range(16):
        a=2*math.pi*k/16
        support(-40+25*math.cos(a),25*math.sin(a),14,expected)
    support(-40,0,14,expected)
    return len(report["traces"])
try:
    visual=L.load_asset(SRC);mat=L.load_asset("/Game/M_PineStudy")
    assert isinstance(visual,U.StaticMesh) and isinstance(mat,U.MaterialInterface)
    b=visual.get_bounds()
    assert near(vec(b.origin),[-21.1263,14.5483,836.5624],.05) and near(vec(b.box_extent),[466.7488,467.5403,865.8786],.05)
    assert visual.get_material(0)==mat
    route=[get_by_tag(t) for t in ROUTE]
    for a,(tag,p) in zip(route,ROUTE.items()): assert near(loc(a),p,.01),(tag,loc(a))
    assert abs(route[0].get_actor_rotation().yaw)<.01,"Cup yaw unexpected"
    start=[a for a in A.get_all_level_actors() if label(a)=="PlayerStart at RavenCup"]
    assert len(start)==1 and near(loc(start[0]),C,.01)
    limbs=[get_by_label(x+" native grab limb") for x in ("RavenA","RavenB","RavenC")]
    keep=route+start+limbs+[get_by_label(x+" crown support") for x in ("RavenA","RavenB","RavenC")]+[get_by_label("River pine trunk")]+[get_by_label("River pine canopy "+str(i)) for i in range(4)]
    before={path(a):snap(a) for a in keep}
    bowl=get_by_label(BASE);rim=[get_by_label(x) for x in RIMS]
    assert near(loc(bowl),[22000,-22000,1046],.05)
    assert comp(bowl).get_collision_enabled()!=U.CollisionEnabled.NO_COLLISION
    mesh=comp(bowl).get_editor_property("static_mesh")
    assert mesh and path(mesh).startswith("/Engine/BasicShapes/Cylinder")
    bark=comp(get_by_label("River pine trunk")).get_material(0)
    assert bark and "M_ValleyBark" in path(bark)
    existing=[a for a in A.get_all_level_actors() if label(a) in [HERO,PARENT,BRANCH]+COLLIDERS]
    report["unchanged_before"]=before
    if MODE=="preflight":
        assert not existing
        assert near(bounds(bowl)[1],[117.5,117.5,20],.15)
        geometry_checks(bowl)
        report["state"]="preflight_pass"
        report["proposed"]={"pine_translation_cm":PINE,"pine_scale":[1,1,1],"bowl_collision_diameter_cm":120,"new_visible_parent_surface":{"center":[C[0]-50,C[1],FLOOR-6],"size":[90,134,12]},"trunk_collider_count":3}
    elif MODE=="apply":
        assert not existing
        assert near(bounds(bowl)[1],[117.5,117.5,20],.15)
        original=geometry_checks(bowl)
        report["preexisting_support_trace_count"]=original
        report["traces"]=[]
        # Do not mutate the native imported asset/material. Pawn route remains independent.
        hero=spawn(visual,PINE,(1,1,1),HERO,mat,False)
        oldscale=sc(bowl);bowl.set_actor_scale3d(v(1.2,1.2,oldscale[2]))
        hide_runtime(bowl,True)
        for a in rim:
            assert comp(a).get_collision_enabled()==U.CollisionEnabled.NO_COLLISION
            hide_runtime(a,True)
        # A small oval bark shelf physically bridges the exact bowl to parent landing/feeding positions.
        # It is visible, collision enabled, and a separate level prop, not part of exact Pine mesh.
        parent=spawn(mesh,(C[0]-50,C[1],FLOOR-6),(.90,1.34,.12),PARENT,bark,True)
        # Visible bark timber joining shelf to new trunk, lower than contact plane.
        spawn(mesh,(C[0]-99,C[1],FLOOR-24),(.36,.36,1.06),BRANCH,bark,False,False,U.Rotator(roll=0,pitch=-90,yaw=0))
        # Conservative inner trunk blockers, inside the actual measured trunk (not new broad canopy collision).
        # Each has a narrow radius20cm, and all are lower than cup.
        # Positions in exact prototype local cm per measured trunk slices.
        for i,(x,y,z,h) in enumerate(((15,1,150,300),(4,-11,450,300),(-12,-8,800,400))):
            spawn(mesh,(PINE[0]+x,PINE[1]+y,PINE[2]+z),(.40,.40,h/100),COLLIDERS[i],None,True,True)
        assert near(bounds(bowl)[1],[60,60,20],.15)
        assert comp(hero).get_collision_enabled()==U.CollisionEnabled.NO_COLLISION
        assert near(bounds(parent)[1],[45,67,6],.15)
        geometry_checks(bowl,parent)
        assert all(snap(a)==before[path(a)] for a in keep)
        assert U.EditorLoadingAndSavingUtils.save_map(W,MAP),"save map failed"
        report["state"]="applied_surface_checks_pass"
    else:
        assert len(existing)==6
        hero=get_by_label(HERO);parent=get_by_label(PARENT);timber=get_by_label(BRANCH)
        assert near(loc(hero),PINE,.05) and near(sc(hero),[1,1,1],.001)
        assert comp(hero).get_editor_property("static_mesh")==visual and comp(hero).get_material(0)==mat
        assert comp(hero).get_collision_enabled()==U.CollisionEnabled.NO_COLLISION
        assert near(bounds(bowl)[1],[60,60,20],.15) and near(bounds(parent)[1],[45,67,6],.15)
        assert near(loc(parent),[C[0]-50,C[1],FLOOR-6],.05)
        assert comp(parent).get_collision_enabled()!=U.CollisionEnabled.NO_COLLISION
        assert comp(timber).get_collision_enabled()==U.CollisionEnabled.NO_COLLISION
        for i,name in enumerate(COLLIDERS):assert comp(get_by_label(name)).get_collision_enabled()!=U.CollisionEnabled.NO_COLLISION
        assert all(a.get_editor_property("hidden") for a in [bowl]+rim), "runtime hidden flag not persisted"
        geometry_checks(bowl,parent)
        report["state"]="fresh_verify_surface_checks_pass"
    U.log("WB_STARTER_PINE_"+report["state"].upper()+" traces="+str(len(report["traces"])))
except Exception as exc:
    report["state"]="failed";report["error"]=repr(exc);report["traceback"]=traceback.format_exc()
    U.log_error("WB_STARTER_PINE_FAIL "+report["traceback"])
    raise
finally:
    P.write_text(json.dumps(report,indent=2),encoding="utf8")
