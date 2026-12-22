# προσομοίωση υφάσματος: πέφτει πάνω σε φόρμα (ή στο τίποτα) και γράφει κορυφές ανά καρέ
import bpy,sys,math,numpy as np
form,N,F,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene;S.frame_start=1;S.frame_end=F
def col(o,th=.012):
    o.modifiers.new('c','COLLISION');o.collision.thickness_outer=th;o.collision.cloth_friction=6
def lathe(p,seg=64):
    v=[];f=[]
    for r,z in p:
        for k in range(seg):
            a=2*math.pi*k/seg;v.append((r*math.cos(a),r*math.sin(a),z))
    for i in range(len(p)-1):
        for k in range(seg):
            f.append((i*seg+k,i*seg+(k+1)%seg,(i+1)*seg+(k+1)%seg,(i+1)*seg+k))
    f.append(tuple(range(seg))[::-1]);n=(len(p)-1)*seg;f.append(tuple(range(n,n+seg)))
    m=bpy.data.meshes.new('l');m.from_pydata(v,[],f);o=bpy.data.objects.new('l',m);S.collection.objects.link(o);return o
def box(c,s,rot=0,bev=.02):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c,rotation=(0,0,rot));o=bpy.context.object;o.scale=s
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4;bpy.ops.object.modifier_apply(modifier='b')
    b=o.modifiers.new('s','SUBSURF');b.subdivision_type='SIMPLE';b.levels=3;bpy.ops.object.modifier_apply(modifier='s');return o
bpy.ops.mesh.primitive_plane_add(size=14);col(bpy.context.object,.01)
top=.1;W=2.5
if form=='bottle':
    o=lathe([(.30,0),(.33,.03),(.34,.4),(.34,.95),(.31,1.1),(.2,1.26),(.13,1.4),(.115,1.7),(.135,1.72),(.135,1.82),(.12,1.85)]);col(o);top=1.85;W=2.9
elif form=='chair':
    for c,s in [((0,0,.78),(.86,.82,.09)),((0,.38,1.35),(.86,.08,1.15))]+[((x,y,.38),(.06,.06,.76)) for x in(-.38,.38) for y in(-.36,.36)]: col(box(c,s,0,.018))
    top=1.93;W=3.9
elif form=='house':
    for c,s in [((0,0,.45),(1.5,1.0,.9)),((-.28,0,1.15),(.9,.9,.6)),((-.45,.05,1.65),(.42,.6,.5))]: col(box(c,s,.5,.012))
    top=1.9;W=3.9
elif form=='phone':
    o=box((0,0,1.02),(.92,.11,1.94),0,.05);col(o);top=2.0;W=3.6
if form=='mark':
    H=1.95;w=H/1.486/2;a=math.radians(24)
    for sg in(-1,1): col(box((sg*w/2*math.cos(a),-w/2*math.sin(a)+.025,H/2),(w+.02,.07,H),-sg*a,.012),.016)
    top=1.95;W=3.5
bpy.ops.mesh.primitive_grid_add(x_subdivisions=N,y_subdivisions=N,size=W,location=((0.04 if form!='none' else -.1),0.02,top+(float(sys.argv[5]) if len(sys.argv)>5 else .12)));c=bpy.context.object
rng=np.random.default_rng(4);co=np.empty(len(c.data.vertices)*3);c.data.vertices.foreach_get('co',co);co=co.reshape(-1,3)
for k in range(9):
    a=rng.uniform(0,6.28);f=rng.uniform(1,4);co[:,2]+=(.03 if form!='none' else .11)*np.sin(f*(co[:,0]*np.cos(a)+co[:,1]*np.sin(a))+rng.uniform(0,6))
c.data.vertices.foreach_set('co',co.ravel())
if form=='none': c.rotation_euler=(.3,-.12,.3)
else: c.rotation_euler=(0,0,.35)
bpy.ops.object.transform_apply(rotation=True)
m=c.modifiers.new('cl','CLOTH');s=m.settings
s.time_scale=float(sys.argv[6]) if len(sys.argv)>6 else 1;s.quality=7;s.mass=.18;s.tension_stiffness=18;s.compression_stiffness=18;s.shear_stiffness=6;s.bending_stiffness=.35 if form=='none' else .1;s.air_damping=2.2;s.tension_damping=6;s.compression_damping=6
q=m.collision_settings;q.collision_quality=3;q.distance_min=.012;q.use_self_collision=True;q.self_distance_min=.01;q.self_friction=4
m.point_cache.frame_start=1;m.point_cache.frame_end=F
P=[]
for fr in range(1,F+1):
    S.frame_set(fr);e=c.evaluated_get(bpy.context.evaluated_depsgraph_get());v=np.empty(len(e.data.vertices)*3,np.float32);e.data.vertices.foreach_get('co',v)
    M=np.array(c.matrix_world);v=v.reshape(-1,3)@M[:3,:3].T+M[:3,3];P.append(v.astype(np.float32))
f=np.empty(len(c.data.polygons)*4,np.int32);c.data.polygons.foreach_get('vertices',f)
np.savez(out,p=np.array(P),f=f.reshape(-1,4));print(form,'ok',P[-1].min(0),P[-1].max(0))
