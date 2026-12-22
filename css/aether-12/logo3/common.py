import bpy,math,sys,random
from svgpathtools import parse_path
from shapely.geometry import Polygon,MultiPolygon,box
from shapely.ops import unary_union
from mathutils import Vector,Euler,Matrix
D=open('/root/ae/ae.d').read();S=14.64/28011;CX=-253596+28011/2;CY=-39510+19121/2
sc=bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
lin=lambda h:tuple((((int(h[i:i+2],16)/255)+.055)/1.055)**2.4 if int(h[i:i+2],16)>10 else int(h[i:i+2],16)/255/12.92 for i in(0,2,4))
def rings():
    out=[]
    for sp in parse_path(D).continuous_subpaths():
        pts=[]
        for g in sp:
            if g.length()<1: continue
            n=1 if type(g).__name__=='Line' else max(2,min(120,int(g.length()*S/.04)))
            pts+=[g.point(k/n) for k in range(n)]
        out.append([((q.real-CX)*S,-(q.imag-CY)*S) for q in pts])
    return out
def mark():
    ps=sorted([Polygon(r).buffer(0) for r in rings()],key=lambda p:-p.area);m=ps[0]
    for p in ps[1:]: m=m.difference(p) if m.contains(p.representative_point()) else m.union(p)
    return m
def solid(name,geom,h,z,mat,bev=0,col=None):
    cu=bpy.data.curves.new(name,'CURVE');cu.dimensions='2D';cu.fill_mode='BOTH';cu.extrude=max(h/2-bev,.0001);cu.bevel_depth=bev;cu.bevel_resolution=2;cu.offset=-bev
    for p in (geom.geoms if hasattr(geom,'geoms') else [geom]):
        if p.is_empty or p.geom_type!='Polygon': continue
        for r in [p.exterior,*p.interiors]:
            c=list(r.coords)[:-1];s=cu.splines.new('POLY');s.points.add(len(c)-1)
            for q,v in zip(s.points,c): q.co=(v[0],v[1],0,1)
            s.use_cyclic_u=True
    o=bpy.data.objects.new(name,cu);sc.collection.objects.link(o);o.location.z=z+h/2;cu.materials.append(mat);return o
def rod(pts,r,mat,cyc=False):
    cu=bpy.data.curves.new('rod','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=3;cu.use_fill_caps=True
    s=cu.splines.new('POLY');s.points.add(len(pts)-1)
    for q,v in zip(s.points,pts): q.co=(*v,1)
    s.use_cyclic_u=cyc;o=bpy.data.objects.new('rod',cu);sc.collection.objects.link(o);cu.materials.append(mat);return o
ell=lambda cx,cy,a,b,z,n=160:[(cx+a*math.cos(t*2*math.pi/n),cy+b*math.sin(t*2*math.pi/n),z) for t in range(n)]
def mat(n,col,rough=.6,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*lin(col),1);b.inputs['Roughness'].default_value=rough
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m
def light(kind,loc,size,e,col='FFFFFF',tgt=(0,0,0)):
    l=bpy.data.objects.new('l',bpy.data.lights.new('l',kind));sc.collection.objects.link(l);l.location=loc;l.data.energy=e;l.data.color=lin(col)
    if kind=='AREA': l.data.shape='RECTANGLE';l.data.size,l.data.size_y=size
    elif kind=='SUN': l.data.angle=math.radians(size)
    l.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();return l
def aim(o,loc,tgt=(0,0,0)): o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;bg=w.node_tree.nodes['Background']
def world(c,k): bg.inputs[0].default_value=(*lin(c),1);bg.inputs[1].default_value=k
cam=bpy.data.objects.new('cam',bpy.data.cameras.new('cam'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.clip_end=500;cam.data.sensor_fit='HORIZONTAL'
r=sc.render;r.engine='CYCLES';c=sc.cycles;c.device='CPU';c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=4;c.diffuse_bounces=2;c.glossy_bounces=3;c.use_adaptive_sampling=True;c.adaptive_threshold=.05;c.caustics_reflective=False;c.caustics_refractive=False
r.use_persistent_data=True;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';r.image_settings.file_format='PNG';r.image_settings.compression=15
# μονάδες του σήματος (1692x1156) -> σκηνή
U=14.64/1692;X=lambda x:(x-846)*U;Y=lambda y:(578-y)*U
def main(setf,name):
    import time,os
    r.resolution_x,r.resolution_y=int(sys.argv[1]),int(sys.argv[2]);c.samples=int(sys.argv[3]);n=int(sys.argv[5]) if len(sys.argv)>5 else 0
    os.makedirs(f'/root/ae/r4/{name}',exist_ok=True)
    fr=[(f's{float(t):.2f}',float(t)) for t in sys.argv[4].split(',')] if not n else [(f'{i:03d}',i/(n-1)) for k in(0,1) for i in range(k,n,2)]
    for nm,t in fr:
        p=f'/root/ae/r4/{name}/{nm}.png'
        if n and os.path.exists(p): continue
        a=time.time();setf(t);r.filepath=p;bpy.ops.render.render(write_still=True);print('T',name,nm,round(time.time()-a,1),flush=True)
