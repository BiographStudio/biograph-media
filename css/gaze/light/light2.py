# «Μάτι ζωγραφισμένο με φως»: μία συνεχής γραμμή φωτός στον αέρα ενός σκοτεινού δωματίου (δικό μας 3D, τεχνική light painting)
import os,bpy,sys,math,json,numpy as np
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
asp=W/H;D=4.0
sc=(.84*asp*hh if port else .60*hh);oy=(.26 if port else .22)*hh
R=co.rotation_euler.to_matrix();pts=[];z=.16*np.sin(np.linspace(0,9,N))+.07*np.sin(np.linspace(0,23,N))
for (x,y),dz in zip(C,z):
    d=D+dz;v=Vector((x*sc*d,(y*sc+oy)*d,-d));pts.append(R@v+co.location)
json.dump([[round(float(.5+x*sc/(asp*hh)/2),5),round(float(.5-(y*sc+oy)/hh/2),5)] for x,y in C[::5]],open(OUT+'.json','w'))
def tube(name,off,rad,st):
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.bevel_depth=rad;cu.bevel_resolution=3;s=cu.splines.new('POLY');s.points.add(N-1)
    for k,p in enumerate(pts): q=p+Vector(off(k));s.points[k].co=(*q,1);s.points[k].radius=float(wd[k]) if off(0)==(0,0,0) else .5
    o=bpy.data.objects.new(name,cu);o.visible_camera=o.visible_glossy=not os.environ.get('HIDE');S.collection.objects.link(o);m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');u=nt.nodes.new('ShaderNodeOutputMaterial');e.inputs[0].default_value=(1,.93,.82,1);e.inputs[1].default_value=st;nt.links.new(e.outputs[0],u.inputs[0]);lp=nt.nodes.new('ShaderNodeLightPath');mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=st;mr.inputs[4].default_value=st*float(os.environ.get('DF',.13));nt.links.new(lp.outputs['Is Diffuse Ray'],mr.inputs[0]);nt.links.new(mr.outputs[0],e.inputs[1]);cu.materials.append(m)
tube('line',lambda k:(0,0,0),.0056,58)
G=[np.stack([wob(60),wob(60),wob(60)],1)*a for a in (.12,.19,.26)]
for j,g in enumerate(G): tube(f'g{j}',lambda k,g=g:tuple(g[k]+1e-6),.0034,(5,2.4,1.2)[j])
exec(open('/root/w/art/light/room.py').read())
