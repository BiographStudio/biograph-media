# «Μάτι ζωγραφισμένο με φως»: μία συνεχής γραμμή φωτός στον αέρα ενός σκοτεινού δωματίου (δικό μας 3D, τεχνική light painting)
import bpy,sys,math,json,numpy as np
from mathutils import Vector
W,H,SM,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
port=H>W
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=SM;S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=6
S.render.resolution_x=W;S.render.resolution_y=H;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - High Contrast'
# μία γραμμή: ουρά φρυδιού → φρύδι → βλέφαρο → κάτω βλέφαρο → ίριδα → κόρη → φεύγει προς τα κάτω (x -1..1, y πάνω +)
P=[(-1.02,.30),(-.86,.62),(-.5,.86),(0,.93),(.46,.80),(.82,.52),(.99,.24),(.92,.10),(.70,.22),(.40,.46),(0,.55),(-.42,.43),(-.76,.14),(-.98,-.12),(-1.06,-.22),(-.90,-.20),(-.62,-.33),(-.22,-.46),(.22,-.43),(.62,-.22),(.93,.06),(.80,.10),(.55,.16),(.36,.24),(.10,.42),(-.18,.36),(-.36,.12),(-.34,-.16),(-.12,-.36),(.16,-.36),(.35,-.16),(.37,.10),(.22,.30),(0,.30),(-.17,.17),(-.19,-.02),(-.06,-.16),(.10,-.13),(.16,.01),(.08,.13),(-.04,.10),(-.05,.0),(.05,-.05),(.16,-.18),(.18,-.42),(.05,-.66),(-.16,-.88),(-.20,-1.10),(-.02,-1.22),(.18,-1.12),(.14,-.94),(-.04,-.98),(-.24,-1.26),(-.62,-1.42)]
P=np.array(P);n=len(P)
def cr(t):
    i=min(int(t),n-2);f=t-i;p=[P[max(i-1,0)],P[i],P[i+1],P[min(i+2,n-1)]]
    return .5*((2*p[1])+(-p[0]+p[2])*f+(2*p[0]-5*p[1]+4*p[2]-p[3])*f*f+(-p[0]+3*p[1]-3*p[2]+p[3])*f**3)
N=900;C=np.array([cr(t) for t in np.linspace(0,n-1.001,N)])
sp=np.hypot(*np.gradient(C).__getitem__(0).T);sp=np.convolve(np.pad(sp,20,'edge'),np.ones(41)/41,'valid')
r0=np.random.default_rng(4);wob=lambda f:np.convolve(np.pad(r0.normal(0,1,N),f,'edge'),np.hanning(2*f+1)/np.hanning(2*f+1).sum(),'valid');C=C+np.stack([wob(24),wob(24)],1)*.028+np.stack([wob(9),wob(9)],1)*.006;wd=np.clip(1.15-.75*(sp/sp.mean()-1)+wob(16)*1.1,.35,2.3)   # αργό χέρι = παχύτερο φως
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co
co.location=(0,-5.6,1.75 if port else 1.55);co.rotation_euler=(math.radians(82 if port else 83),0,0);cam.sensor_fit='VERTICAL';cam.lens=24 if port else 30
hh=12/cam.lens  # tan μισού κάθετου
asp=W/H;D=3.1
sc=(.84*asp*hh if port else .60*hh);oy=(.26 if port else .22)*hh
R=co.rotation_euler.to_matrix();pts=[];z=.38*np.sin(np.linspace(0,9,N))+.18*np.sin(np.linspace(0,23,N))
for (x,y),dz in zip(C,z):
    d=D+dz;v=Vector((x*sc*d,(y*sc+oy)*d,-d));pts.append(R@v+co.location)
json.dump([[round(float(.5+x*sc/(asp*hh)/2),5),round(float(.5-(y*sc+oy)/hh/2),5)] for x,y in C[::5]],open(OUT+'.json','w'))
def tube(name,off,rad,st):
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.bevel_depth=rad;cu.bevel_resolution=3;s=cu.splines.new('POLY');s.points.add(N-1)
    for k,p in enumerate(pts): q=p+Vector(off(k));s.points[k].co=(*q,1);s.points[k].radius=float(wd[k]) if off(0)==(0,0,0) else .5
    o=bpy.data.objects.new(name,cu);S.collection.objects.link(o);m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');u=nt.nodes.new('ShaderNodeOutputMaterial');e.inputs[0].default_value=(1,.93,.82,1);e.inputs[1].default_value=st;nt.links.new(e.outputs[0],u.inputs[0]);cu.materials.append(m)
tube('line',lambda k:(0,0,0),.0044,70)
G=[np.stack([wob(60),wob(60),wob(60)],1)*a for a in (.10,.16,.24)]
for j,g in enumerate(G): tube(f'g{j}',lambda k,g=g:tuple(g[k]+1e-6),.0027,(5,2.4,1.2)[j])
def mat(name,col,rough,spec=.5,tex=None):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;return m,b
def box(a,b,m,bev=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=[(p+q)/2 for p,q in zip(a,b)]);o=bpy.context.object;o.scale=[abs(q-p) for p,q in zip(a,b)];bpy.ops.object.transform_apply(scale=True)
    if bev: x=o.modifiers.new('b','BEVEL');x.width=bev;x.segments=3
    o.data.materials.append(m);return o
# τοίχος σοβάς, πάτωμα τσιμεντοκονίαμα που γυαλίζει
w,b=mat('wall',(.105,.10,.10),.9);nt=w.node_tree;no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=3.2;no.inputs['Detail'].default_value=12;bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.35;bu.inputs['Distance'].default_value=.05;nt.links.new(no.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
f,b=mat('floor',(.045,.043,.042),.22);nt=f.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');ck=nt.nodes.new('ShaderNodeTexChecker');ck.inputs['Scale'].default_value=3.4;ck.inputs[1].default_value=(.30,.29,.27,1);ck.inputs[2].default_value=(.02,.02,.02,1);nt.links.new(tc.outputs['Object'],ck.inputs[0]);nt.links.new(ck.outputs[0],b.inputs['Base Color']);no=nt.nodes.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=7;no.inputs['Detail'].default_value=8;mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=.05;mr.inputs[4].default_value=.30;nt.links.new(no.outputs[0],mr.inputs[0]);nt.links.new(mr.outputs[0],b.inputs['Roughness'])
box((-7,-1.05,-.5),(7,-.85,6),w);box((-7,-9,-.72),(7,-.9,-.62),f);box((-7,-1.1,-.62),(7,-1.0,-.50) if 0 else (7,-1.065,-.50),mat('sk',(.03,.03,.03),.5)[0])
wo,_=mat('wood',(.12,.06,.03),.45)
# σκαμπό του ζωγράφου
sx=.72 if port else 1.55;sy=-1.9;t=-.02
bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=.21,depth=.05,location=(sx,sy,t));o=bpy.context.object;o.data.materials.append(wo);x=o.modifiers.new('b','BEVEL');x.width=.012;x.segments=3
for a in range(4):
    an=math.pi/4+a*math.pi/2;p0=Vector((sx+.13*math.cos(an),sy+.13*math.sin(an),t));p1=Vector((sx+.22*math.cos(an),sy+.22*math.sin(an),-.62));d=p1-p0
    bpy.ops.mesh.primitive_cylinder_add(vertices=24,radius=.016,depth=d.length,location=(p0+p1)/2);o=bpy.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();o.data.materials.append(wo)
wl=bpy.data.worlds.new('w');S.world=wl;wl.use_nodes=True;wl.node_tree.nodes['Background'].inputs[0].default_value=(.02,.03,.05,1);wl.node_tree.nodes['Background'].inputs[1].default_value=.12
S.render.image_settings.file_format='OPEN_EXR' if OUT.endswith('x') else 'PNG';S.render.filepath=OUT;bpy.ops.render.render(write_still=True)
