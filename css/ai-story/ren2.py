# render υφάσματος: ren.py npz καρέ(λίστα) υλικό πλάτος ύψος samples πρόθεμα [dist az elev tz fov]
import bpy,sys,math,os,numpy as np
from mathutils import Vector
npz,frs,mat,w,h,sm,pre=sys.argv[1:8];cam=[float(x) for x in sys.argv[8:13]] or [7.2,0,14,.95,30]
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
d=np.load(npz);P,F=d['p'],d['f']
S.render.engine='CYCLES';S.cycles.device='CPU';S.cycles.samples=int(sm);S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.03
S.cycles.max_bounces=5;S.cycles.caustics_reflective=False;S.cycles.caustics_refractive=False;S.render.use_persistent_data=True
S.render.resolution_x=int(w);S.render.resolution_y=int(h);S.view_settings.view_transform='AgX';S.view_settings.look=os.environ.get('LOOK','AgX - Medium High Contrast')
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
DY=os.environ.get('DYE')
s('Roughness',.36);s('Sheen Weight',.22);s('Sheen Roughness',.3)
nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=90;nz.inputs['Detail'].default_value=2
mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,9,1);tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['UV'],mp.inputs[0]);nt.links.new(mp.outputs[0],nz.inputs[0])
bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.05;bp.inputs['Distance'].default_value=.004;nt.links.new(nz.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],b.inputs['Normal'])
n_=int(round(len(P[0])**.5));uv=me.uv_layers.new(name='uv');li=np.empty(len(me.loops),np.int32);me.loops.foreach_get('vertex_index',li);uv.data.foreach_set('uv',np.stack([li%n_/n_,li//n_/n_],1).astype(np.float32).ravel())
if DY:
    ca=me.color_attributes.new('dye','FLOAT_COLOR','POINT');at_=nt.nodes.new('ShaderNodeVertexColor');at_.layer_name='dye';nt.links.new(at_.outputs[0],b.inputs['Base Color'])
    CL=[(.80,.78,.74),(.52,.004,.008),(.006,.035,.46),(.80,.27,.004),(.003,.16,.075),(.66,.05,.18),(.80,.78,.74)];SW=[40,69,98,127,156,185]
    gu,gv=(np.arange(n_*n_)%n_)/n_,(np.arange(n_*n_)//n_)/n_
    def dye(i):
        c=np.tile(np.array(CL[0]),(n_*n_,1))
        for k,a0 in enumerate(SW):
            w_=(i-a0-1)/13.;q=gv+.16*np.sin(5*gu+k)+.07*np.sin(13*gu+2*k)+.05*np.sin(21*gv+9*gu)
            e_=np.clip((w_*1.5-.15-q)/.16+.5,0,1);e_=(e_*e_*(3-2*e_))[:,None];c=c*(1-e_)+np.array(CL[k+1])*e_
        return np.concatenate([c,np.ones((n_*n_,1))],1).astype(np.float32)
bpy.ops.mesh.primitive_plane_add(size=60);g=bpy.context.object;G=bpy.data.materials.new('g');G.use_nodes=True;q=G.node_tree.nodes['Principled BSDF'];q.inputs['Base Color'].default_value=(.0042,.0042,.0044,1);q.inputs['Roughness'].default_value=.33;q.inputs['Specular IOR Level'].default_value=.35;g.data.materials.append(G)
def area(loc,tgt,sx,sy,e):
    L=bpy.data.lights.new('l','AREA');L.shape='RECTANGLE';L.size=sx;L.size_y=sy;L.energy=e;x=bpy.data.objects.new('l',L);S.collection.objects.link(x);x.location=loc;x.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();x.visible_camera=False
area((-3.4,-.8,3.2),(0,0,.9),.7,4,330);area((3.6,1.6,2.4),(0,0,1),.35,4.5,210);area((.3,3.2,4.6),(0,0,1),3,.5,150);area((0,-5,4.5),(0,0,.6),3,3,16)
if os.environ.get('NEAR'): area((-3.2,-6.2,3.6),(0,-3.4,1.5),.7,3,85);area((3.0,-5.6,1.2),(0,-3.4,1.6),.4,3,34)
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
    me.vertices.foreach_set('co',P[i].ravel())
    if DY: ca.data.foreach_set('color',dye(i).ravel())
    me.update();S.render.filepath=os.path.abspath(f);bpy.ops.render.render(write_still=True)
