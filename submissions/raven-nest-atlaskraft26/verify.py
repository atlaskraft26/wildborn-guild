import bpy as b,glob,os
from mathutils import Vector
for path in sorted(glob.glob('*.glb')):
 b.ops.wm.read_factory_settings(use_empty=True)
 b.context.scene.render.fps=30
 b.ops.import_scene.gltf(disable_bone_shape=True,filepath=os.path.abspath(path))
 meshes=[o for o in b.context.scene.objects if o.type=='MESH' and not o.hide_get() and not o.hide_render]
 print([(o.name,o.type) for o in b.context.scene.objects])
 assert len(meshes)==(2 if path.startswith('PineWith') else 1)
 for o in meshes:
  print(path,o.name,tuple(round(x,3) for x in o.dimensions),tuple(round(x,3) for x in o.location),len(o.data.polygons))
 if path.startswith('PineWith'):assert any(abs(o.location.z-11)<.001 for o in meshes)
 if path.startswith('SK'):
  r=meshes[0].find_armature();assert len(r.pose.bones)==5
  assert len(b.data.actions)==3
  for a in b.data.actions:
   r.animation_data.action=a
   def sample(f):
    b.context.scene.frame_set(f)
    return [v.co.copy() for v in meshes[0].evaluated_get(b.context.evaluated_depsgraph_get()).data.vertices]
   start,stop=a.frame_range;print(start,stop);first=sample(round(start));peak=sample(round((start+stop)/2));end=sample(round(stop))
   dist=lambda v:max((x-y).length for x,y in zip(first,v))
   print(a.name,dist(peak),dist(end));assert dist(peak)>.01 and dist(end)<.001
print('PASS')
