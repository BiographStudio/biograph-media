# mid.py <1|2|3> <a|d...φώτα> <W> <H> <spp>: τρεις ιδέες για το ανάμεσα, ίδιο χαρτί και φως με το The logo
import sys;K=sys.argv[1]
from common import *
from shapely import affinity as AF
from shapely.geometry import Polygon as P
m=mark();random.seed(3)
def hx(a,b,t): return ''.join('%02X'%round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in(0,2,4))
def col(k): return hx('E8946E','B4472B',min(1,k*1.8)) if k<.55 else hx('B4472B','5E1A17',(k-.55)/.45)
def paper(n,c):
    mt=mat(n,c,.85);q=mt.node_tree;nz=q.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=38;nz.inputs['Detail'].default_value=4;bp=q.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.02;q.links.new(nz.outputs['Fac'],bp.inputs['Height']);q.links.new(bp.outputs['Normal'],q.nodes['Principled BSDF'].inputs['Normal']);return mt
ivory=paper('iv','FBF1E4');BIG=box(-60,-60,60,60);NL=17
if K=='1':   # το αίθριο: το κενό του e σαν αυλή με σκαλοπάτια
    ps=m.geoms if hasattr(m,'geoms') else [m];H=sorted([P(r) for p in ps for r in p.interiors],key=lambda p:p.bounds[0]+p.bounds[2])
    h=max(H,key=lambda p:p.centroid.y);x,y=h.centroid.x,h.centroid.y;h=AF.scale(AF.translate(h,-x,-y),1.05,1.05,origin=(0,0))
    for i in range(NL):
        k=i/(NL-1);hole=h.buffer(.02+.33*i+.012*i*i,quad_segs=24)
        g=BIG if i==0 else BIG.difference(h.buffer(.02+.33*(i-1)+.012*(i-1)**2,quad_segs=24))
        solid(f'l{i}',g,.3,(i-1)*.27,ivory if i==0 else paper(f'p{i}',col(max(0,(i-1)/(NL-2)))),.012)
elif K=='2': # η κοινή γραμμή: μία ευθεία μέσα σε στρώσεις που κυματίζουν
    xs=[-24+.25*i for i in range(193)]
    solid('bar',box(-60,-.13,60,.13),.5,NL*.24-.1,ivory,.02)
    for i in range(1,NL):
        d=.35+.36*i+.022*i*i;a=.05*i;up=[(x,d+a*math.sin(x*.33+i*.16)+a*.5*math.sin(x*.17-1)) for x in xs];dn=[(x,-d+a*math.sin(x*.27+2+i*.14)-a*.4*math.sin(x*.2)) for x in xs]
        solid(f'l{i}',BIG if i==NL-1 else P(up+dn[::-1]).buffer(0),.9,(NL-1-i)*.24-.7,paper(f'p{i}',col((i-1)/(NL-2))),.012)
else:        # σε κάθε μέγεθος: το æ τέσσερις φορές πάνω στην ίδια γραμμή
    S4=[.56,.27,.13,.065];x=-8.55;gs=[];yb=Y(506)
    for s in S4:
        w=14.64*s;gs.append(AF.translate(AF.scale(m,s,s,origin=(0,yb)),x+w/2,-yb));x+=w+.62
    g=unary_union(gs)
    for i in range(NL):
        k=i/(NL-1);solid(f'l{i}',g if i==0 else (BIG if i==NL-1 else g.buffer(.12+.30*i+.02*i*i,quad_segs=24)),.5 if i==0 else .9,(NL-1-i)*.24-.7+(.4 if i==0 else 0),ivory if i==0 else paper(f'p{i}',col((i-1)/(NL-2))),.012)
W,H,sp=int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
cam.data.type='ORTHO';cam.data.ortho_scale={"1":17,"2":19,"3":20.5}[K];az,el=0,math.radians(74);d=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)));cam.location=d*70+Vector((0,0,2));cam.rotation_euler=Euler((math.pi/2-el,0,az))
world('FFE9DC',.35);sun=light('SUN',(-9,8,9),5,3.4,'FFE2C4');r.resolution_x,r.resolution_y=W,H;c.samples=sp
for q in sys.argv[2]:
    aim(sun,{'a':(-9,6,6.5),'b':(5,8,6.5)}[q]);r.filepath=f'/root/ae/r4/mid/{K}{q}.png';bpy.ops.render.render(write_still=True)
