import bpy as b, math, random as R, os
from math import sin,cos,pi
from mathutils import Vector as V
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.render.engine='BLENDER_WORKBENCH'
sh=s.display.shading
sh.light='STUDIO';sh.studio_light='paint.sl';sh.color_type='MATERIAL';sh.show_specular_highlight=False
sh.show_cavity=True;sh.cavity_type='BOTH';sh.curvature_ridge_factor=.16;sh.curvature_valley_factor=.45
s.world=b.data.worlds.new('Paper');s.world.color=(.78,.8,.81)
s.view_settings.view_transform='Standard'
s.display.render_aa='8'
R.seed(21); u=R.uniform
mats={}
def mat(h):
 if h not in mats:
  m=b.data.materials.new(h);m.diffuse_color=[(int(h[i:i+2],16)/255)**2.2 for i in (0,2,4)]+[1];m.roughness=1;mats[h]=m
 return mats[h]
vs=[];fs=[];cs=[];groups={};bone='Root'
def loft(rings,c):
 start=len(vs);n=len(rings[0])
 for row in rings:vs.extend(row)
 groups.setdefault(bone,[]).extend(range(start,len(vs)))
 faces=[tuple(reversed(range(start,start+n)))]
 for j in range(len(rings)-1):
  a=start+j*n
  for i in range(n):
   k=(i+1)%n;faces.append((a+i,a+k,a+n+k,a+n+i))
 faces.append(tuple(range(len(vs)-n,len(vs))))
 fs.extend(faces);cs.extend([c]*len(faces))
def rod(a,d,r,t,c,n=7):
 a=V(a);d=V(d);z=(d-a).normalized();x=z.orthogonal().normalized();y=z.cross(x)
 loft([[p+w*(x*cos(i*2*pi/n)+y*sin(i*2*pi/n)) for i in range(n)] for p,w in [(a,r),(d,t)]],c)
def oval(p,r,c,n=14,lean=0,taper=0):
 rings=[]
 for j in range(n//2+1):
  q=(j/(n//2)-.5)*3.10;z=sin(q);w=cos(q)*(1-taper*z)
  rings.append([(p[0]+lean*z+r[0]*w*cos(i*2*pi/n),p[1]+r[1]*w*sin(i*2*pi/n),p[2]+r[2]*z) for i in range(n)])
 loft(rings,c)
def finish(name):
 me=b.data.meshes.new(name);me.from_pydata(vs,[],fs);me.update()
 if name in ("Nestling","Egg"):
  for face in me.polygons:face.use_smooth=True
 keys=list(dict.fromkeys(cs))
 for k in keys:me.materials.append(mat(k))
 for f,c in zip(me.polygons,cs):f.material_index=keys.index(c)
 o=b.data.objects.new(name,me);s.collection.objects.link(o)
 for g,ids in groups.items():o.vertex_groups.new(name=g).add(ids,1,'REPLACE')
 vs.clear();fs.clear();cs.clear();groups.clear()
 return o
def export(name,*objs):
 b.ops.object.select_all(action='DESELECT')
 for o in objs:o.select_set(True)
 b.context.view_layer.objects.active=objs[0]
 b.ops.export_scene.gltf(filepath=os.path.abspath(name+'.glb'),export_format='GLB',use_selection=True,export_animation_mode='ACTIONS',export_force_sampling=True)
def shot(name,objs,center,view,width,height=900):
 for o in s.objects:o.hide_render=o.type=='MESH' and o not in objs
 if not s.camera:
  b.ops.object.camera_add();s.camera=b.context.object
 cam=s.camera;cam.data.type='ORTHO';cam.data.ortho_scale=width
 cam.location=V(center)+V(view).normalized()*max(2,width*2);cam.rotation_euler=(-V(view)).to_track_quat('-Z','Y').to_euler()
 s.render.resolution_x=1440;s.render.resolution_y=height;s.render.filepath=os.path.abspath(name+'.png')
 b.ops.render.render(write_still=True)
# raven

coal='303644';down='555F70';ink='171C29';dark='252C3B';slate='424D64'
def plume(p,end,normal,width,c,thick=.32):
 p=V(p);d=V(end)-p;side=d.cross(V(normal)).normalized();out=side.cross(d).normalized()
 loft([[p+d*t+width*(out*(curve+thick*size*sin(i*pi/3))+-side*size*cos(i*pi/3)) for i in range(6)] for t,size,curve in [(0,.55,0),(.42,1,.29),(.81,.56,.28),(1,.045,.36)]],c)
oval((-.012,0,.068),(.09,.061,.065),coal,24,.019)
oval((.032,0,.069),(.051,.052,.055),slate,20)
for j in range(4):
 for i in range(11):
  a=(i-5)*.295+.13*(j%2);z=.11-.016*j
  w=(1-((z-.069)/.055)**2)**.5
  p=V((.032+.048*w*cos(a),.05*w*sin(a),z))
  plume(p,p+V((-.01+.018*cos(a)-.004*j,.01*sin(a),-u(.022,.034))),(cos(a),sin(a),.12),.010,R.choice([slate,down] if j<2 else [coal,slate]))
for i in range(-2,3):plume((-.052,i*.007,.049),(-.144+abs(i)*.009,i*.014,.041),(0,0,1),.012,ink)
for k in [-1,1]:
 oval((.006,k*.03,.021),(.021,.014,.017),dark)
 for i in [-1,0,1]:
  p=V((.019,k*.031,.011));m=V((.052-abs(i)*.008,k*.031+i*.015,.009))
  rod(p,m,.004,.003,dark);rod(m,m+V((.009,.002*i,-.006)),.003,.0003,ink)
 bone='Wing'+('L' if k>0 else 'R')
 oval((-.022,k*.052,.076),(.055,.015,.032),dark,18,.018)
 for row in range(3):
  for j in range(6):
   x=.018-j*.007+row*.006;z=.06+j*.008+row*.006
   p=(x,k*(.056+.004*row),z)
   end=(x-.079+.024*row-.004*j,k*(.066+.004*row),z-.036-.004*j+.008*row)
   plume(p,end,(0,k,0),.0085,[[ink,dark],['333D59',coal],[slate,'384159']][row][j%2],.45)
 bone='Root'
bone='Head'
oval((.044,0,.139),(.057,.051,.054),coal,28,.007)
for k in [-1,1]:
 oval((.047,k*.034,.128),(.036,.019,.026),slate,16)
 for j in range(4):
  p=V((.067,k*.048,.117+.005*j))
  plume(p,p+V((-.034,.003*k,-.017+.003*j)),(0,k,0),.006,slate if j%2 else '495468')
 oval((.077,k*.039,.15),(.011,.007,.010),dark,20)
 oval((.079,k*.042,.15),(.0088,.006,.0088),'07080A',20)
for j in range(5):
 for i in range(-4,5):
  x=.073-.013*j;y=i*.009
  z=.139+.054*max(.01,1-((x-.05)/.057)**2-(y/.051)**2)**.5
  p=V((x,y,z-.005))
  plume(p,p+V((-u(.016,.025),y*.25,.01-.005*j+u(-.003,.004))),(0,y*16,1),.007,coal if j<3 else dark)
def bill(points,c):
 loft([[(x,w*cos(i*pi/9),z+h*sin(i*pi/9)) for i in range(18)] for x,w,z,h in points],c)
bill([(.078,.028,.135,.014),(.102,.023,.14,.013),(.125,.016,.139,.011),(.14,.008,.134,.007),(.149,.001,.124,.001)],ink)
bill([(.081,.029,.126,.004),(.141,.004,.128,.001)],'F39497')
bone='Jaw'
bill([(.078,.028,.12,.009),(.109,.019,.12,.007),(.141,.002,.126,.001)],'252939')
bill([(.077,.03,.127,.004),(.108,.021,.127,.003),(.14,.002,.127,.001)],'EF828E')
for k in [-1,1]:rod((.076,k*.029,.125),(.107,k*.02,.126),.005,.002,'FFACA4')

oval((.102,0,.128),(.02,.009,.003),'F6A5A0',12)
bone='Head'
for k in [-1,1]:
 oval((.109,k*.0185,.144),(.004,.002,.0018),'08090B',12)
 plume((.076,k*.022,.144),(.105,k*.021,.149),(0,k,1),.005,coal)
bird=finish('Nestling');bone='Root'
b.ops.object.armature_add(enter_editmode=True);rig=b.context.object;rig.name='Raven'
eb=rig.data.edit_bones;root=eb[0];root.name='Root';root.tail=(0,0,.06)
for name,p,parent in [('Head',(.025,0,.098),'Root'),('Jaw',(.078,0,.125),'Head'),('WingL',(.015,.052,.09),'Root'),('WingR',(.015,-.052,.09),'Root')]:
 e=eb.new(name);e.head=p;e.tail=V(p)+V((0,0,.035));e.parent=eb[parent]
b.ops.object.mode_set(mode='OBJECT');bird.parent=rig;bird.modifiers.new('Skin','ARMATURE').object=rig
s.render.fps=30;rig.animation_data_create()
for name,angles in [('Beg',(-42,34,8)),('Flap',(-6,0,85)),('Duck',(36,0,0))]:
 ac=b.data.actions.new(name);ac.use_fake_user=True;rig.animation_data.action=ac
 for f,t in [(1,0),(10,1),(19,0)]:
  for q in rig.pose.bones:
   q.rotation_mode='ZYX';q.rotation_euler=(0,0,0);q.location=(0,0,0)
   if q.name=='Root' and name=='Duck':q.location.y=-.032*t
   if q.name in ['Head','Jaw']:q.rotation_euler.z=-math.radians(angles[q.name=='Jaw'])*t
   if q.name.startswith('Wing'):
    k=1 if q.name=='WingL' else -1
    q.rotation_euler.y=-k*math.radians(angles[2])*t
    q.rotation_euler.x=k*math.radians(angles[2])*.85*t
   q.keyframe_insert('rotation_euler',frame=f);q.keyframe_insert('location',frame=f)
 s.frame_set(10);shot(name,[bird],(0,0,.102),(.55,-1,.24),.39,1200)
s.frame_set(1);shot('Rest',[bird],(0,0,.098),(.35,-1,.18),.35,1050);export('SK_Nestling',rig,bird)

# egg with shell-conforming pigment flecks
def shell(a,b,h=0):
 z=sin(b);r=(.017+h)*cos(b)*(1-.14*z)
 return V((r*cos(a),r*sin(a),.025+(.025+h)*z))
loft([[shell(i*pi/20,-1.566+j*3.132/24) for i in range(40)] for j in range(25)],'83CEBC')
for j in range(212):
 a=u(0,2*pi);q=math.asin(u(-.97,.96));r=u(.00016,.00115)*(1-.5*sin(q));c=R.choice(['674638','885F44','486E63'])
 start=len(vs);vs.append(shell(a,q,.00011))
 for i in range(6):
  angle=i*pi/3;size=r*u(.62,1.16)
  vs.append(shell(a+cos(angle)*size/(.017*cos(q)),q+sin(angle)*size/.025,.00011))
 for i in range(6):
  fs.append((start,start+i+1,start+1+(i+1)%6));cs.append(c)
egg=finish('Egg');export('SM_Egg',egg)
shot('Egg',[egg],(0,0,.025),(1,-2,.7),.082,1100)
# nest
def pol(r,a,z):return V((r*cos(a),r*sin(a),z))

# crooked woven twigs with split tips
def weave(r,h,angle,span,gauge,color,segments,wave):
 points=[pol(r+wave*sin(3*angle+j*1.9),angle+j*span/segments,h+wave*sin(7*angle+j*1.5)) for j in range(segments+1)]
 rings=[]
 for j,pt in enumerate(points):
  d=(points[min(j+1,segments)]-points[max(0,j-1)]).normalized()
  side=V((0,0,1)).cross(d).normalized();up=d.cross(side)
  rings.append([pt+gauge*(1-.53*j/segments)*(side*cos(i*2*pi/5)+up*sin(i*2*pi/5)) for i in range(5)])
 loft(rings,color)
 if wave>.009 and R.random()<.43:rod(points[-2],points[-1]+pol(.07,angle+span,u(-.045,.045)),gauge*.48,.0016,color,5)
loft([[pol(r+.009*sin(i*5*pi/30),i*pi/30,z) for i in range(60)] for r,z in [(.13,0),(.28,.12),(.316,.18),(.23,.183),(.17,.10),(.05,.096)]],'523426')
for j in range(240):
 h=u(.017,.202);a=u(0,2*pi);r=min(.335,.152+h*1.28)+u(-.009,.022)
 weave(r,h,a,u(.75,1.6),u(.007,.014),R.choice(['5A3629','855136','AA6F43','683D2B','75462F']),4,.017)
for j in range(105):
 weave(u(.234,.337),u(.188,.215),u(0,6.28),u(.48,1.22),u(.005,.011),R.choice(['905438','71422C','A76339']),3,.008)
for j in range(245):
 r=u(.017,.252);h=.1+.109*min(1,(r/.24)**4)+u(0,.01)
 weave(r,h,u(0,6.28),u(.6,1.65),u(.003,.008),R.choice(['B27A45','E0B779','95603A','CF9858']),3,.006)
nest=finish('Lined cup');export('SM_Nest',nest)
shot('Cup',[nest],(0,0,.126),(1,-2,1.65),1.02)
def duplicate(o,p,a):
 obj=o.copy();s.collection.objects.link(obj);obj.location=p;obj.rotation_euler.z=a;return obj
clutch=[duplicate(egg,pol(.029,a,.113),a) for a in (0,2.1,4.2)]
shot('Clutch',[nest]+clutch,(0,0,.12),(.5,-1,2.5),1.02,1220)
rig.location=(0,-.06,.113);rig.animation_data.action=b.data.actions['Beg'];s.frame_set(10)
siblings=[]
for p,a in [((-.09,.065,.115),-.27),((.093,.061,.115),-1.05)]:
 sib=duplicate(bird,p,a);sib.parent=None;sib.modifiers.clear();siblings.append(sib)
shot('Brood',[bird,nest]+siblings,(0,0,.185),(1,-2,1.28),.99)
# pine nest center (.55,0,11) and hop platforms

# conifer boughs
def spray(p,angle,length,lift,width,color,low):
 side=pol(width,angle+pi/2,0);d=pol(length,angle,lift)
 rings=[]
 for t,w in [(0,.22),(.45,1),(1,.02)] if low else [(0,.12),(.35,1),(.74,.68),(1,.018)]:
  mid=p+d*t+V((0,0,-.11*length*sin(t*pi)))
  rings.append([mid+w*(side*cos(a)+V((0,0,width*.55*sin(a)))) for a in [0,pi/2,pi,3*pi/2]])
 loft(rings,color)
def tuft(p,a,r,low):
 c=R.choice(['1E503F','275E47','154538','24543F'])
 spray(p,a,r,.33*r,r*(.52 if low else .31),c,low)
 if low:return
 for k in [-1,1]:
  for j in range(2):
   q=p+pol(.23*j*r,a,.04*r)
   spray(q,a+k*(.75-j*.32),r*(.67+.07*j),r*(.21+.22*j),r*.19,c if j==0 else '347454',False)
for low in [False,True]:
 for j in range(18):rod((0,0,j),(0,0,j+1),.014*(18-j),.014*(17-j)+.002,'654332',9 if low else 16)
 for j in range(9):
  a=j*2*pi/9;rod(pol(.11,a,.74),pol(.54,a,.02),.09,.035,'59392C')
 for x,y,z in [(.55,0,11),(1.18,0,10.86),(1.55,.46,10.74),(1.87,.98,10.56)]:
  p=V((x,y,z-.038));mid=V((x*.55,y*.45,z-.13))
  rod((0,0,z-.45),mid,.072,.058,'634331');rod(mid,p,.06,.04,'634331');rod(p,p+V((.23,.03,0)),.04,.022,'754E32')
  for k in (-1,1):
   tip=mid+V((.31,.34*k,.09));rod(mid,tip,.024,.008,'654332')
   if x>1:

    tuft(tip,k*.77,.35,low)
 for y in [-.14,.14]:rod((0,0,10.7),(.89,y,11),.067,.035,'67422A')
 for j in range(127):
  R.seed(75+j)
  z=2.55+j*.119;a=j*2.39996
  length=u(.68,1.15)*min(2.17,(18.35-z)*.61)
  if 9.7<z<12.37 and cos(a)>-.23:continue
  if z<5.8:length*=u(.21,.8)
  base=V((0,0,z));mid=pol(.55*length,a,z+u(-.22,.07)*length);tip=pol(length,a+.064,z+u(.0,.26)*length)
  rod(base,mid,.04,.021,'654332',5);rod(mid,tip,.022,.006,'654332',5)
  if z<5.8:continue
  size=min(.82,length*.71)
  for k in [-1,1]:
   for h in range(2):
    t=.33+.31*h;start=base.lerp(mid,t/.55) if t<.55 else mid.lerp(tip,(t-.55)/.45)
    tuft(start,a+k*(1.04-.28*h),size*(1.12-.18*h),low)
  tuft(mid.lerp(tip,.66),a,size*.83,low)
 tree=finish('Pine_LOD'+str(int(low)));export('SM_'+tree.name,tree)
 if not low:
  full=tree
  nest.location=(.55,0,11)
  export('PineWithNest',full,nest)
  shot('Perches',[full,nest],(.96,.2,11),(.38,-1,.45),3.55,1120)
 else:
  tree.location=(6,0,0);shot('Pines',[full,tree,nest],(3,0,9),(0,-1,.015),20,2112)
for o in s.objects:o.hide_render=False
nest.location=(0,0,0);full.location=(-6,0,0);egg.location=(.6,0,0)
for o in clutch:o.location.x+=.82
s.frame_set(1)
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Rookery.blend'))
