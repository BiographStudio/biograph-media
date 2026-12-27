import bpy,sys,math,numpy as np,time
from mathutils import Vector
a=sys.argv[sys.argv.index('--')+1:];jobs=a[0].split(',');pre=a[1];W,H,S=int(a[2]),int(a[3]),int(a[4])
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
co=np.load('/tmp/3d/clothR.npy');fa=np.load('/tmp/3d/facesR.npy')
me=bpy.data.meshes.new('c');me.vertices.add(len(co));me.vertices.foreach_set('co',co.ravel());me.loops.add(fa.size);me.loops.foreach_set('vertex_index',fa.ravel());me.polygons.add(len(fa));me.polygons.foreach_set('loop_start',np.arange(0,fa.size,4));me.update(calc_edges=True);me.shade_smooth()
o=bpy.data.objects.new('c',me);sc.collection.objects.link(o)
LT={'a':lambda e:(area((-2.9,-1.75,1.25),(-.2,0,0),.6,1.9,150*e),area((3.0,-1.5,-.3),(.3,0,0),.3,2.2,24*e)),
'b':lambda e:(area((2.7,-1.6,1.5),(.2,0,0),.5,1.7,150*e),area((-3.0,-1.3,-.6),(-.3,0,0),.25,2.2,20*e))}
def area(loc,tgt,sx,sy,e):
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;ob=bpy.data.objects.new('l',l);sc.collection.objects.link(ob);ob.location=loc;ob.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
T=(0,-.1,0)
cam=bpy.data.cameras.new('c');co_=bpy.data.objects.new('cam',cam);sc.collection.objects.link(co_);sc.camera=co_;cam.lens=70;cam.sensor_fit='VERTICAL';cam.sensor_height=24
P=W<H;d=2.8 if P else 2.9;co_.location=(.32,-d,.05);co_.rotation_euler=(Vector((0,0,0))-co_.location).to_track_quat('-Z','Y').to_euler();cam.shift_x=.05 if P else 0
r=sc.render;r.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.max_bounces=4;r.resolution_x=W;r.resolution_y=H;r.use_border=True;r.use_crop_to_border=True;X0,X1,Y0,Y1=map(float,a[9].split(','));r.border_min_x=X0;r.border_max_x=X1;r.border_min_y=1-Y1;r.border_max_y=1-Y0;RO=float(a[5]);DI=float(a[6]);HI=float(a[7])

t0=time.time()
for J in jobs:
    mat,L=J.split('-')
    for x in list(bpy.data.objects):
        if x.type=='LIGHT':bpy.data.objects.remove(x)
    me.materials.clear()
    MAT={'linen':((.70,.67,.61),0,.7,.5,0),'latex':((.004,.004,.005),0,.17,0,1),'silk':((.56,.003,.008),0,.33,.25,.25),'chrome':((.9,.9,.91),1,RO,0,0),'gold':((.93,.56,.19),1,.2,0,0),'velvet':((.0,.035,.026),0,.8,1,0),'porcelain':((.80,.79,.77),0,.12,0,1)}
    MAT['lacquer']=(tuple(map(float,a[10].split(','))),0,RO,0,1);c,met,ro,sh,coat=MAT[mat]
    m=bpy.data.materials.new('m');m.use_nodes=True;nt=m.node_tree;b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');I=b.inputs
    I['Base Color'].default_value=(*c,1);I['Metallic'].default_value=met;I['Roughness'].default_value=ro;I['Sheen Weight'].default_value=sh;I['Sheen Roughness'].default_value=.35;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.1 if mat!='lacquer' else .05;I['Coat IOR'].default_value=1.7 if mat=='lacquer' else 1.5
    if mat=='velvet': I['Sheen Tint'].default_value=(.10,.75,.55,1)
    if mat in('linen','silk'):
        n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=700;bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.0008;nt.links.new(n.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],I['Normal'])
    me.materials.append(m)
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.0,.0,.0,1)
    
    if met or mat in('latex','porcelain','lacquer'):
        N=w.node_tree;tc=N.nodes.new('ShaderNodeTexCoord');mp=N.nodes.new('ShaderNodeSeparateXYZ');N.links.new(tc.outputs['Generated'],mp.inputs[0])
        ax=int(DI);cr=N.nodes.new('ShaderNodeValToRGB');cr.color_ramp.interpolation='EASE';E=cr.color_ramp.elements
        ST={0:[(-1,.0),(-.25,.015),(.25,HI*.35),(.62,HI),(.8,HI*.25),(1,.02)],1:[(-1,HI*.8),(-.55,.02),(.1,.01),(.45,HI*.5),(.75,HI),(1,.1)],2:[(-1,.01),(0,.02),(.35,HI*.6),(1,HI)]}[ax]
        while len(E)<len(ST):E.new(.5)
        for e,(p,v) in zip(E,ST):e.position=(p+1)/2;e.color=(v,v,v*1.05,1)
        mr=N.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=-1;mr.inputs[2].default_value=1
        N.links.new(mp.outputs['X' if ax==1 else 'Z'],mr.inputs[0]);N.links.new(mr.outputs[0],cr.inputs[0]);N.links.new(cr.outputs[0],N.nodes['Background'].inputs[0])
    LT[L]({'linen':.52,'porcelain':.42,'chrome':float(a[8]),'lacquer':float(a[8]),'velvet':1.5,'silk':.8,'latex':1.2}.get(mat,1))
    sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
    r.filepath=f'{pre}{J}.png';bpy.ops.render.render(write_still=True);print('T',J,round(time.time()-t0),flush=True)
