# render υφάσματος: ren.py npz καρέ(λίστα) υλικό πλάτος ύψος samples πρόθεμα [dist az elev tz fov]
import bpy,sys,math,numpy as np
from mathutils import Vector
npz,frs,mat,w,h,sm,pre=sys.argv[1:8];cam=[float(x) for x in sys.argv[8:13]] or [7.2,0,14,.95,30]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
d=np.load(npz);P,F=d['p'],d['f']
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=int(sm);S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03
S.cycles.max_bounces=5;S.cycles.caustics_reflective=False;S.cycles.caustics_refractive=False;S.render.use_persistent_data=True
S.render.resolution_x=int(w);S.render.resolution_y=int(h);S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast'
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;W.node_tree.nodes['Background'].inputs[0].default_value=(0,0,0,1)
me=bpy.data.meshes.new('c');me.from_pydata(P[0].tolist(),[],F.tolist());o=bpy.data.objects.new('c',me);S.collection.objects.link(o)
me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
m=o.modifiers.new('sm','SMOOTH');m.factor=.5;m.iterations=2
m=o.modifiers.new('s','SUBSURF');m.levels=m.render_levels=2
m=o.modifiers.new('t','SOLIDIFY');m.thickness=.006
M=bpy.data.materials.new('m');M.use_nodes=True;nt=M.node_tree;b=nt.nodes['Principled BSDF']
def s(k,v): b.inputs[k].default_value=v
s('Specular IOR Level',.5)
MT={'silk':((.80,.78,.74),.30,0,.35),'black':((.012,.012,.013),.24,0,.5),'chrome':((.92,.92,.93),.07,1,0),'gold':((.95,.62,.28),.2,1,0),'red':((.42,.012,.012),.32,0,.5),'latex':((.01,.01,.011),.05,0,0),
'velvet':((.02,.05,.045),.85,0,1),'linen':((.55,.47,.37),.9,0,.3),'blue':((.03,.07,.35),.3,0,.4),'glass':((.95,.97,1),.02,0,0),'copper':((.8,.28,.15),.16,1,0),'clay':((.45,.17,.09),.7,0,.1),'pearl':((.85,.72,.72),.18,.4,.4),'green':((.05,.16,.06),.4,0,.3),'wax':((.9,.8,.6),.35,0,0)}
c,r,me_,sh=MT[mat];s('Base Color',(*c,1));s('Roughness',r);s('Metallic',me_);s('Sheen Weight',sh);s('Sheen Roughness',.35)
if mat=='glass': s('Transmission Weight',1);s('IOR',1.25);S.cycles.max_bounces=10
if mat=='wax': s('Subsurface Weight',.6);s('Subsurface Radius',(.12,.06,.03))
if mat in('silk','black','red','blue'): s('Anisotropic',.45)
o.data.materials.append(M)
bpy.ops.mesh.primitive_plane_add(size=60);g=bpy.context.object;G=bpy.data.materials.new('g');G.use_nodes=True;q=G.node_tree.nodes['Principled BSDF'];q.inputs['Base Color'].default_value=(.0042,.0042,.0044,1);q.inputs['Roughness'].default_value=.33;q.inputs['Specular IOR Level'].default_value=.35;g.data.materials.append(G)
def area(loc,tgt,sx,sy,e):
    L=bpy.data.lights.new('l','AREA');L.shape='RECTANGLE';L.size=sx;L.size_y=sy;L.energy=e;x=bpy.data.objects.new('l',L);S.collection.objects.link(x);x.location=loc;x.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();x.visible_camera=False
area((-3.4,-.8,3.2),(0,0,.9),.7,4,330);area((3.6,1.6,2.4),(0,0,1),.35,4.5,210);area((.3,3.2,4.6),(0,0,1),3,.5,150);area((0,-5,4.5),(0,0,.6),3,3,16)
D,az,el,tz,fov=cam;C=bpy.data.cameras.new('k');k=bpy.data.objects.new('k',C);S.collection.objects.link(k);S.camera=k;C.sensor_fit='VERTICAL';C.angle=math.radians(fov)
az,el=math.radians(az),math.radians(el);k.location=(D*math.sin(az)*math.cos(el),-D*math.cos(az)*math.cos(el),tz+D*math.sin(el));k.rotation_euler=(Vector((0,0,tz))-k.location).to_track_quat('-Z','Y').to_euler()
S.render.image_settings.file_format='PNG'
a=[int(x) for x in frs.split(',')] if ',' in frs or '-' not in frs else list(range(*[int(x) for x in frs.split('-')]))
import os
MK=os.environ.get('MARK')
if MK:
    exec(open('mk.py').read())
for i in a:
    f=f'{pre}{i:03d}.png'
    if os.path.exists(f): continue
    me.vertices.foreach_set('co',P[i].ravel());me.update();S.render.filepath=os.path.abspath(f);bpy.ops.render.render(write_still=True)
