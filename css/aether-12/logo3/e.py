# Κτίριο πάνω στο ίδιο τοπογραφικό χαρτί με το The logo. e.py <m|d> <spp> <t,t|all>
import sys,os,time;sys.path[:0]=['/root/ae/r3'];A=sys.argv[:];sys.argv=['x']
import scene as s,bpy,math
from shapely.geometry import Polygon
B=s
def rings():
    out=[]
    for sp in s.subs:
        pts=[]
        for g in sp:
            if g.length()<1: continue
            n=1 if type(g).__name__=='Line' else max(2,min(120,int(g.length()*s.S/.04)))
            pts+=[g.point(k/n) for k in range(n)]
        out.append([((q.real-s.CX)*s.S,-(q.imag-s.CY)*s.S) for q in pts])
    return out
ps=sorted([Polygon(r).buffer(0) for r in rings()],key=lambda p:-p.area);m=ps[0]
for p in ps[1:]: m=m.difference(p) if m.contains(p.representative_point()) else m.union(p)
def hx(a,b,t): return ''.join('%02X'%round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in(0,2,4))
NL=18;PAL=[(0,'D9703F'),(.3,'B8451B'),(.62,'86240F'),(1,'490F07')]
def pal(k):
    for (a,c),(b,d) in zip(PAL,PAL[1:]):
        if k<=b: return hx(c,d,(k-a)/(b-a))
for o in list(bpy.data.objects):
    if o.type=='MESH': bpy.data.objects.remove(o)
for i in range(1,NL):
    k=(i-1)/(NL-2);g=m.buffer(.22+.34*(i-1)+.034*(i-1)**2,quad_segs=24);last=i==NL-1
    if last: from shapely.geometry import box;g=box(-150,-150,150,150)
    mt=s.mat(f'p{i}',s.lin(pal(k)),.9);n=mt.node_tree;nz=n.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=38;nz.inputs['Detail'].default_value=4;bp=n.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.1;bp.inputs['Distance'].default_value=.02;n.links.new(nz.outputs['Fac'],bp.inputs['Height']);n.links.new(bp.outputs['Normal'],n.nodes['Principled BSDF'].inputs['Normal'])
    cu=bpy.data.curves.new(f'l{i}','CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';h=.8;cu.extrude=h/2-.012;cu.bevel_depth=.012;cu.offset=-.012;cu.bevel_resolution=1
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        for r in [p.exterior,*p.interiors]:
            c=list(r.coords)[:-1];q=cu.splines.new('POLY');q.points.add(len(c)-1)
            for a,v in zip(q.points,c): a.co=(v[0],v[1],0,1)
            q.use_cyclic_u=True
    ob=bpy.data.objects.new(f'l{i}',cu);s.sc.collection.objects.link(ob);ob.location.z=-(i-1)*.30-h/2;cu.materials.append(mt)
k,spp=A[1],int(A[2]);cam=s.cam.data;cam.sensor_fit='HORIZONTAL'
W,H=(1080,2048) if k=='m' else (1600,834)
if len(A)>4: W,H=int(W*float(A[4])),int(H*float(A[4]))
s.r.resolution_x,s.r.resolution_y=W,H;s.c.samples=spp;s.c.adaptive_threshold=.07
f=1 if k=='m' else 1920/580
cam.shift_y=(.022 if k=='m' else .032)*H/W
os.makedirs(f'/root/ae/r4/e{k}',exist_ok=True)
def go(t,p):
    a=time.time();s.setf(t);cam.ortho_scale*=f
    s.r.filepath=p;bpy.ops.render.render(write_still=True);print('T',os.path.basename(p),round(time.time()-a,1),flush=True)
if A[3]!='all':
    for t in map(float,A[3].split(',')): go(t,f'/root/ae/r4/e{k}/t{t:.2f}.png')
else:
    for st in (0,1):
        for i in range(st,121,2):
            p=f'/root/ae/r4/e{k}/{i:03d}.png'
            if not os.path.exists(p): go(i/24,p)
