import bpy,sys,math,numpy as np
from svgpathtools import parse_path
from mathutils import Vector,Euler
D=open('/root/ae/ae.d').read()
sc=bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
S=14.64/28011; CX=-253596+28011/2; CY=-39510+19121/2
subs=parse_path(D).continuous_subpaths()
def outline(name,ext,z,off,mat,bev=0):
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=ext/2;cu.offset=off;cu.resolution_u=1
    if bev: cu.bevel_depth=bev;cu.bevel_resolution=1
    for sp in subs:
        pts=[]
        for seg in sp:
            L=seg.length()
            if L<1: continue
            n=max(1,min(90,int(L*S/.05))) if type(seg).__name__!='Line' else 1
            pts+= [seg.point(k/n) for k in range(n)]
        s=cu.splines.new('POLY');s.points.add(len(pts)-1)
        for p,q in zip(s.points,pts): p.co=((q.real-CX)*S,-(q.imag-CY)*S,0,1)
        s.use_cyclic_u=True
    ob=bpy.data.objects.new(name,cu);sc.collection.objects.link(ob);ob.location.z=z;cu.materials.append(mat);return ob
def mat(n,col,rough=.6,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
lin=lambda h:tuple((((int(h[i:i+2],16)/255)+.055)/1.055)**2.4 for i in(0,2,4))
stone=mat('stone',lin('E9E2D6'),.75)
# λεπτή υφή πέτρας
nt=stone.node_tree;nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=3.2;nz.inputs['Detail'].default_value=9
rp=nt.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].color=(*lin('DACFBF'),1);rp.color_ramp.elements[0].position=.3;rp.color_ramp.elements[1].color=(*lin('F3EEE5'),1);rp.color_ramp.elements[1].position=.7
tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],nz.inputs['Vector']);nt.links.new(nz.outputs['Fac'],rp.inputs['Fac']);nt.links.new(rp.outputs['Color'],nt.nodes['Principled BSDF'].inputs['Base Color'])
glass=mat('glass',lin('3A2C24'),.12,Metallic=.55,Emission_Color=(*lin('FFC58E'),1),Emission_Strength=0)
# φως σε ορισμένα δωμάτια, όχι παντού ίδιο
g=glass.node_tree;vo=g.nodes.new('ShaderNodeTexVoronoi');vo.inputs['Scale'].default_value=1.0;t2=g.nodes.new('ShaderNodeTexCoord');oi=g.nodes.new('ShaderNodeObjectInfo');cx=g.nodes.new('ShaderNodeCombineXYZ');k1=g.nodes.new('ShaderNodeMath');k1.operation='MULTIPLY';k1.inputs[1].default_value=97.;g.links.new(oi.outputs['Random'],k1.inputs[0]);g.links.new(k1.outputs[0],cx.inputs['Z']);ad=g.nodes.new('ShaderNodeVectorMath');sx=g.nodes.new('ShaderNodeVectorMath');sx.operation='MULTIPLY';sx.inputs[1].default_value=(1,1,.05);g.links.new(t2.outputs['Object'],sx.inputs[0]);g.links.new(sx.outputs[0],ad.inputs[0]);g.links.new(cx.outputs[0],ad.inputs[1]);g.links.new(ad.outputs[0],vo.inputs['Vector'])
mr=g.nodes.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=.66;mr.inputs['From Max'].default_value=1.0;sep=g.nodes.new('ShaderNodeSeparateColor');g.links.new(vo.outputs['Color'],sep.inputs['Color']);g.links.new(sep.outputs['Red'],mr.inputs['Value'])
mu=g.nodes.new('ShaderNodeMath');mu.operation='MULTIPLY';lv=g.nodes.new('ShaderNodeValue');lv.name='LV';g.links.new(mr.outputs['Result'],mu.inputs[0]);g.links.new(lv.outputs[0],mu.inputs[1]);g.links.new(mu.outputs[0],g.nodes['Principled BSDF'].inputs['Emission Strength'])
ink=mat('ink',(.0012,.0012,.0012),.9,Specular_IOR_Level=.08)
ground=mat('ground',lin('ECEBE7'),.95)
N=33;FH=.262;SL=.1;H=N*FH
tower=bpy.data.objects.new('tower',None);sc.collection.objects.link(tower)
slab=None;gl=None
for i in range(N):
    z=i*FH
    if i==0:
        gl=outline('gl',FH-SL,z+(FH-SL)/2,-.11,glass);sl=outline('sl',SL-.02,z+FH-SL/2,-.01,stone,.01);a,b=gl,sl
    else:
        a=bpy.data.objects.new(f'g{i}',gl.data);b=bpy.data.objects.new(f's{i}',sl.data)
        for o in(a,b): sc.collection.objects.link(o)
        a.location=(0,0,z+(FH-SL)/2);b.location=(0,0,z+FH-SL/2)
    a.parent=tower;b.parent=tower
rf=outline('roof',.05,H+.03,0,ink);rf.parent=tower
bpy.ops.mesh.primitive_plane_add(size=400);bpy.context.object.data.materials.append(ground)
sun=bpy.data.objects.new('sun',bpy.data.lights.new('sun','SUN'));sc.collection.objects.link(sun);sun.data.angle=math.radians(3)
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background']
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));sc.collection.objects.link(cam);cam.data.type='ORTHO';sc.camera=cam;cam.data.clip_end=500
mix=lambda a,b,t:a+(b-a)*t
def ease(t): t=min(1,max(0,t));return t*t*t*(t*(6*t-15)+10)
T=10.0
def state(t):
    return ease(t/3.4),ease((t-.5)/3.3),ease((t-2.9)/2.1)
def setf(t):
    up,rise,dusk=state(t)
    tower.location.z=-H+rise*H-.02*(1-rise)
    el=math.radians(mix(90,33,up));az=math.radians(-34*up-5*ease((t-1.5)/3.5))
    tgt=Vector((0,0,H*.5*rise*up*.92));d=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)))
    # -y είναι ο θεατής
    cam.location=tgt+d*80;cam.rotation_euler=Euler((math.pi/2-el,0,az))
    cam.data.ortho_scale=mix(18.6,22.5,up)
    se=math.radians(mix(52,31,dusk));sa=math.radians(mix(-52,-74,dusk))
    sun.rotation_euler=Euler((math.pi/2-se,0,sa));
    sun.data.energy=mix(2.0,2.35,dusk);sun.data.color=(1,mix(.93,.70,dusk),mix(.84,.44,dusk))
    k=mix(.50,.34,dusk);bg.inputs[0].default_value=(mix(.95,.78,dusk),mix(.97,.82,dusk),1,1);bg.inputs[1].default_value=k
    lv.outputs[0].default_value=1.35*dusk
r=sc.render;r.engine='CYCLES';c=sc.cycles;c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=2;c.diffuse_bounces=1;c.glossy_bounces=2;c.caustics_reflective=False;c.caustics_refractive=False;c.use_light_tree=False;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.use_fast_gi=False
r.use_persistent_data=True;sc.view_settings.view_transform='Standard';r.image_settings.file_format='PNG';r.image_settings.compression=15
def shoot(t,path,res,spp):
    setf(t);c.samples=spp;c.seed=0;r.resolution_x=r.resolution_y=res;r.filepath=path;bpy.ops.render.render(write_still=True)
if __name__=='__main__':
    import time
    for t in map(float,sys.argv[2].split(',')):
        a=time.time();shoot(t,f'/root/ae/r3/t{t:05.2f}.png',int(sys.argv[1]),int(sys.argv[3]));print('T',t,round(time.time()-a,1),flush=True)
