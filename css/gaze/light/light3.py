# «Μάτι ζωγραφισμένο με φως»: μία συνεχής γραμμή φωτός στον αέρα ενός σκοτεινού δωματίου (δικό μας 3D, τεχνική light painting)
import os,bpy,sys,math,json,numpy as np
from mathutils import Vector
W,H,SM,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
port=H>W
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=SM;S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=6
S.render.resolution_x=W;S.render.resolution_y=H;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - High Contrast'
# μία γραμμή: ουρά φρυδιού → φρύδι → βλέφαρο → κάτω βλέφαρο → ίριδα → κόρη → φεύγει προς τα κάτω (x -1..1, y πάνω +)
P=[(-1.02,.26),(-.88,.55),(-.52,.82),(0,.91),(.48,.79),(.84,.50),(1.0,.22),(.93,.08),(.72,.22),(.40,.45),(0,.54),(-.42,.43),(-.76,.15),(-.98,-.10),(-1.05,-.19),(-.90,-.18),(-.62,-.32),(-.22,-.45),(.22,-.43),(.62,-.23),(.94,.05),(.82,.13),(.60,.21)]
# ίριδα και κόρη: μία σπείρα με το χέρι, από την άκρη του βλεφάρου ως το κέντρο
for a in np.arange(52,52+360*2.55,24):
    q=(a-52)/(360*2.55);r=.385-.02*q if q<.36 else np.interp(q,[.36,.52,.74,.86,1],[.375,.235,.215,.105,.055]);P.append((r*math.cos(math.radians(a))+.005,r*math.sin(math.radians(a))+.0))
P+=[(.09,-.13),(.17,-.36),(.11,-.60),(-.06,-.78),(-.17,-.95),(-.10,-1.09),(.06,-1.09),(.13,-.96),(.05,-.85),(-.07,-.92),(-.07,-1.10),(0,-1.33)]
P=np.array(P)
if not port: q=P[:,1]<-.44;q[:len(P)-11]=False;P[q]=np.stack([P[q,0]*.8,-.44+(P[q,1]+.44)*.66],1)   # οριζόντιο κάδρο: πιο κοντή ουρά, ώστε να ακουμπά στο κάθισμα
n=len(P)
def cr(t):
    i=min(int(t),n-2);f=t-i;p=[P[max(i-1,0)],P[i],P[i+1],P[min(i+2,n-1)]]
    return .5*((2*p[1])+(-p[0]+p[2])*f+(2*p[0]-5*p[1]+4*p[2]-p[3])*f*f+(-p[0]+3*p[1]-3*p[2]+p[3])*f**3)
N=1100;C=np.array([cr(t) for t in np.linspace(0,n-1.001,N)])
sp=np.hypot(*np.gradient(C).__getitem__(0).T);sp=np.convolve(np.pad(sp,20,'edge'),np.ones(41)/41,'valid')
r0=np.random.default_rng(4);wob=lambda f:np.convolve(np.pad(r0.normal(0,1,N),f,'edge'),np.hanning(2*f+1)/np.hanning(2*f+1).sum(),'valid');C=C+np.stack([wob(24),wob(24)],1)*.018+np.stack([wob(9),wob(9)],1)*.003;wd=np.clip(1.15-.75*(sp/sp.mean()-1)+wob(16)*1.1,.35,2.3)   # αργό χέρι = παχύτερο φως
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co
co.location=(0,-5.6,1.75 if port else 1.55);co.rotation_euler=(math.radians(82 if port else 83),0,0);cam.sensor_fit='VERTICAL';cam.lens=24 if port else 30
hh=12/cam.lens  # tan μισού κάθετου
asp=W/H;D=4.0
sc=(.756*asp*hh if port else .54*hh);oy=(.30 if port else .29)*hh
R=co.rotation_euler.to_matrix();pts=[];z=.16*np.sin(np.linspace(0,9,N))+.07*np.sin(np.linspace(0,23,N))
for (x,y),dz in zip(C,z):
    d=D+dz;v=Vector((x*sc*d,(y*sc+oy)*d,-d));pts.append(R@v+co.location)
json.dump([[round(float(.5+x*sc/(asp*hh)/2),5),round(float(.5-(y*sc+oy)/hh/2),5)] for x,y in C[::4]],open(OUT+'.json','w'))
def tube(name,off,rad,st):
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.bevel_depth=rad;cu.bevel_resolution=3;s=cu.splines.new('POLY');s.points.add(N-1)
    for k,p in enumerate(pts): q=p+Vector(off(k));s.points[k].co=(*q,1);s.points[k].radius=float(wd[k]) if off(0)==(0,0,0) else .5
    o=bpy.data.objects.new(name,cu);o.visible_camera=o.visible_glossy=not os.environ.get('HIDE');S.collection.objects.link(o);m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');u=nt.nodes.new('ShaderNodeOutputMaterial');e.inputs[0].default_value=(1,.93,.82,1);e.inputs[1].default_value=st;nt.links.new(e.outputs[0],u.inputs[0]);lp=nt.nodes.new('ShaderNodeLightPath');mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=st;mr.inputs[4].default_value=st*float(os.environ.get('DF',.13));nt.links.new(lp.outputs['Is Diffuse Ray'],mr.inputs[0]);nt.links.new(mr.outputs[0],e.inputs[1]);cu.materials.append(m)
tube('line',lambda k:(0,0,0),.0056,58)
G=[np.stack([wob(60),wob(60),wob(60)],1)*a for a in (.07,.12,.17)]
for j,g in enumerate(G): tube(f'g{j}',lambda k,g=g:tuple(g[k]+1e-6),.0034,(5,2.4,1.2)[j])
if not port: os.environ.setdefault('SH','.44')
exec(open('/root/w/art/light/room3.py').read())
