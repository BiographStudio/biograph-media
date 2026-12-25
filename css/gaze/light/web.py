# «Μάτι ζωγραφισμένο με φως»: μία συνεχής γραμμή φωτός στον αέρα ενός σκοτεινού δωματίου (δικό μας 3D, τεχνική light painting)
import os
import bpy,sys,math,json,numpy as np
from mathutils import Vector
W,H,SM,OUT=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
port=H>W
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=SM;S.cycles.use_denoising=True;S.cycles.denoiser='OPENIMAGEDENOISE';S.cycles.max_bounces=6
S.render.resolution_x=W;S.render.resolution_y=H;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - High Contrast'
# μία γραμμή: ουρά φρυδιού → φρύδι → βλέφαρο → κάτω βλέφαρο → ίριδα → κόρη → φεύγει προς τα κάτω (x -1..1, y πάνω +)
def strokes(port):
    # ένα website ζωγραφισμένο με φως, λίγες καθαρές γραμμές: παράθυρο, μπάρα, εικόνα, τίτλος, κουμπί, κέρσορας
    X,T,B=(.92,1.04,-1.06) if port else (1.40,.96,-.86);S=[]
    arc=lambda cx,cy,rx,a0,a1,n=40,ry=None:[(cx+rx*math.cos(u),cy+(ry or rx)*math.sin(u)) for u in np.linspace(math.radians(a0),math.radians(a1),n)]
    ln=lambda a,b,n=30:[(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u) for u in np.linspace(0,1,n)]
    def rr(x0,y0,x1,y1,r,st=.3,over=.10):
        L=ln((x0+(x1-x0)*st,y1),(x1-r,y1))+arc(x1-r,y1-r,r,90,0,16)+ln((x1,y1-r),(x1,y0+r))+arc(x1-r,y0+r,r,0,-90,16)+ln((x1-r,y0),(x0+r,y0))+arc(x0+r,y0+r,r,-90,-180,16)+ln((x0,y0+r),(x0,y1-r))+arc(x0+r,y1-r,r,180,90,16)+ln((x0+r,y1+.004),(x0+(x1-x0)*(st+over),y1+.014));return L
    def script(x0,x1,y,h,k,sl=.35):
        # γραφή: συνεχόμενες θηλιές σαν χειρόγραφο
        L=[]
        for u in np.linspace(0,1,k*26):
            p=u*k*2*math.pi;a=h*(.72+.28*math.sin(u*9+1.2));yy=a*(1-math.cos(p))/2;L.append((x0+(x1-x0)*u-math.sin(p)*h*.30+yy*sl,y+yy))
        return L
    S.append(rr(-X,B,X,T,.15));b=T-.20
    S.append(ln((-X+.03,b),(X-.03,b+.006),40))
    S.append(sum([arc(-X+.17+.13*q,b+.10,.034,150,-330,30) for q in range(3)],[]))
    # εικόνα: ήλιος και δύο καμπύλες που κυλούν
    h=.78 if port else .72;m=b-h
    wv=lambda y,a,p,x0=-X+.06,x1=X-.06:[(x0+(x1-x0)*u,y+a*math.sin(p+u*5.2)+a*.35*math.sin(p*2+u*11)) for u in np.linspace(0,1,90)]
    S.append(arc((.34 if port else .52),b-.27,.135,80,-650,110)[:]);S.append(wv(m+.27,.13,.5));S.append(wv(m+.10,.07,2.4)[::-1])
    if port:
        S.append(script(-.74,.34,m-.27,.17,8));S.append(script(-.74,-.02,m-.50,.12,8));S.append(rr(-.74,B+.13,-.06,B+.34,.05,.2));cx,cy,k=.20,B+.36,.40
    else:
        S.append(script(-1.22,-.12,m-.28,.17,8));S.append(script(-1.22,-.5,m-.46,.10,8));S.append(rr(.28,B+.16,1.02,B+.38,.05,.2));cx,cy,k=.92,B+.27,.36
    # κέρσορας: μία κίνηση
    S.append(sum([ln((cx+k*a[0],cy-k*a[1]),(cx+k*c[0],cy-k*c[1]),12) for a,c in zip([(0,0),(0,1.0),(.24,.78),(.42,1.16),(.56,1.10),(.40,.73),(.72,.70)],[(0,1.0),(.24,.78),(.42,1.16),(.56,1.10),(.40,.73),(.72,.70),(0,0)])],[]))
    return [np.array(q,float) for q in S]
SS=strokes(port)
r0=np.random.default_rng(4)
def wob(f,N):return np.convolve(np.pad(r0.normal(0,1,N),f,'edge'),np.hanning(2*f+1)/np.hanning(2*f+1).sum(),'valid')
def prep(q):
    a=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(q,axis=0).T))]);k=np.concatenate([[True],np.diff(a)>1e-6]);q,a=q[k],a[k];N=max(60,int(a[-1]/.008));C=np.stack([np.interp(np.linspace(0,a[-1],N),a,q[:,z]) for z in(0,1)],1)
    g=np.hanning(13);g/=g.sum();C=np.stack([np.convolve(np.pad(C[:,z],6,'edge'),g,'valid') for z in(0,1)],1);f=min(60,N//3)
    C=C+np.stack([wob(f,N),wob(f,N)],1)*.045;return C,np.clip(1+wob(min(30,N//4),N)*1.3,.45,1.7)*np.minimum(1,np.minimum(np.arange(N),np.arange(N)[::-1])/14+.25)
SS=[prep(q) for q in SS];rng=np.random.default_rng(2)
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);S.collection.objects.link(co);S.camera=co
co.location=(0,-5.6,1.75 if port else 1.55);co.rotation_euler=(math.radians(82 if port else 83),0,0);cam.sensor_fit='VERTICAL';cam.lens=24 if port else 30
hh=12/cam.lens  # tan μισού κάθετου
asp=W/H;D=3.1
sc=(.84*asp*hh if port else .60*hh);oy=(.26 if port else .22)*hh
R=co.rotation_euler.to_matrix();ALL=[];z0=0
for C,wd in SS:
    pts=[];z=.10*np.sin(np.linspace(z0,z0+3,len(C)));z0+=2
    for (x,y),dz in zip(C,z):
        d=D+dz;v=Vector((x*sc*d,(y*sc+oy)*d,-d));pts.append(R@v+co.location)
    ALL.append((pts,wd))
json.dump([[[round(float(.5+x*sc/(asp*hh)/2),4),round(float(.5-(y*sc+oy)/hh/2),4)] for x,y in C[::4]] for C,_ in SS],open(OUT+'.json','w'))
ms={}
def tube(name,off,rad,st,pts,wd):
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='3D';cu.bevel_depth=rad;cu.bevel_resolution=3;q=cu.splines.new('POLY');q.points.add(len(pts)-1)
    for k,p in enumerate(pts): v=p+Vector(off[k]);q.points[k].co=(*v,1);q.points[k].radius=float(wd[k])
    o=bpy.data.objects.new(name,cu);o.visible_camera=not os.environ.get('HIDE');S.collection.objects.link(o)
    if st not in ms:
        m=bpy.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');u=nt.nodes.new('ShaderNodeOutputMaterial');e.inputs[0].default_value=(1,.93,.82,1);e.inputs[1].default_value=st;nt.links.new(e.outputs[0],u.inputs[0]);ms[st]=m
    cu.materials.append(ms[st])
for pts,wd in ALL:
    N=len(pts);tube('l',np.zeros((N,3)),.0031,52,pts,wd);f=min(60,N//3)
    for a,st in((.05,3.2),(.09,1.3)): tube('g',np.stack([wob(f,N) for _ in range(3)],1)*a,.0022,st,pts,wd*0+.5)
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
