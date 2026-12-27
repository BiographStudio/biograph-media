# Prosopon · The house, τρίτη έκδοση: πέντε προϊόντα μόδας. python3 house3.py -- <box|bag|scarf|shield|button> W H samples out
import bpy,math,sys
from mathutils import Vector
k,W,H,S,out=sys.argv[sys.argv.index('--')+1:];W,H,S=int(W),int(H),int(S)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene
def mat(c,ro,met=0,coat=0,bump=0,cr=.05):
    m=bpy.data.materials.new('m');m.use_nodes=True;nt=m.node_tree;I=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED').inputs
    I['Base Color'].default_value=(*c,1);I['Roughness'].default_value=ro;I['Metallic'].default_value=met;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=cr
    if bump:
        n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=900;b=nt.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.0004;tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],n.inputs['Vector']);nt.links.new(n.outputs[0],b.inputs['Height']);nt.links.new(b.outputs[0],I['Normal'])
    return m
def decal(img,w,loc,rot,c,ro=.25,met=0,par=None):
    im=bpy.data.images.load(f'/tmp/3d/T/{img}.png');h=w*im.size[1]/im.size[0]
    me=bpy.data.meshes.new('d');me.from_pydata([(-w/2,0,-h/2),(w/2,0,-h/2),(w/2,0,h/2),(-w/2,0,h/2)],[],[(0,1,2,3)]);uv=me.uv_layers.new();
    for l,u in zip(uv.data,[(0,0),(1,0),(1,1),(0,1)]):l.uv=u
    m=mat(c,ro,met);nt=m.node_tree;t=nt.nodes.new('ShaderNodeTexImage');t.image=im;p=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');nt.links.new(t.outputs['Alpha'],p.inputs['Alpha'])
    me.materials.append(m);o=bpy.data.objects.new('d',me);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.parent=par;return o
def box(sx,sy,sz,loc,m,bev=.0016,par=None,rz=0):
    bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(scale=True);o.location=loc;o.rotation_euler[2]=rz
    b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4;o.data.materials.append(m);o.parent=par
    bpy.ops.object.shade_smooth();b.harden_normals=True;return o
def empty(loc,rz):
    e=bpy.data.objects.new('e',None);sc.collection.objects.link(e);e.location=loc;e.rotation_euler[2]=rz;return e
def soft(loc,tgt,sx,sy,e,c=(1,1,1)):
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=c;o=bpy.data.objects.new('l',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def sweep(m):
    P=[];n=24;R=.7;yb=1.6
    prof=[(-6,0)]+[(yb-R+R*math.sin(a),R-R*math.cos(a)) for a in [i/n*math.pi/2 for i in range(n+1)]]+[(yb,6)]
    for y,z in prof:P+=[(-8,y,z),(8,y,z)]
    me=bpy.data.meshes.new('s');me.from_pydata(P,[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(prof)-1)]);me.materials.append(m);o=bpy.data.objects.new('s',me);sc.collection.objects.link(o);me.shade_smooth()
cam=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cam);sc.collection.objects.link(co);sc.camera=co;cam.sensor_fit='VERTICAL';cam.sensor_height=24;cam.lens=62
def look(l,t):co.location=l;co.rotation_euler=(Vector(t)-Vector(l)).to_track_quat('-Z','Y').to_euler()
wd=bpy.data.worlds.new('w');sc.world=wd;wd.use_nodes=True;bgn=wd.node_tree.nodes['Background'].inputs

def spot(loc,tgt,deg,e,c=(1,1,1),r=.004,bl=.02):
    l=bpy.data.lights.new('s','SPOT');l.spot_size=math.radians(deg);l.spot_blend=bl;l.energy=e;l.color=c;l.shadow_soft_size=r;o=bpy.data.objects.new('s',l);sc.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def cyl(r,h,loc,m,bev=.002,par=None,rot=(0,0,0),v=192):
    bpy.ops.mesh.primitive_cylinder_add(vertices=v,radius=r,depth=h);o=bpy.context.object;o.location=loc;o.rotation_euler=rot;o.parent=par;o.data.materials.append(m)
    if bev:
        x=o.modifiers.new('b','BEVEL');x.width=bev;x.segments=4;x.limit_method='ANGLE'
    bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40)) if not par else None
    for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
    return o
def wrap(img,w,R,z,c,ro=.3,par=None):   # λογότυπο τυλιγμένο γύρω από κύλινδρο
    o=decal(img,w,(0,0,z),(0,0,0),c,ro,0,par);im=bpy.data.images[-1] if 0 else [i for i in bpy.data.images if i.filepath.endswith(img+'.png')][0];h=w*im.size[1]/im.size[0];n=64
    V=[];F=[];U=[]
    for i in range(n+1):
        a=(i/n-.5)*w/R
        for j in(0,1):V.append((R*math.sin(a),-R*math.cos(a),(j-.5)*h));U.append((i/n,j))
    for i in range(n):F.append((2*i,2*i+2,2*i+3,2*i+1))
    me=bpy.data.meshes.new('w');me.from_pydata(V,[],F);uv=me.uv_layers.new()
    for p in me.polygons:
        p.use_smooth=True
        for li in p.loop_indices:uv.data[li].uv=U[me.loops[li].vertex_index]
    me.materials.append(o.data.materials[0]);o.data=me
def glass(c,ior=1.47):
    m=bpy.data.materials.new('g');m.use_nodes=True;I=next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs
    I['Base Color'].default_value=(*c,1);I['Roughness'].default_value=0;I['Transmission Weight'].default_value=1;I['IOR'].default_value=ior;return m

E=0;W8=(.95,.93,.91);DOF=None
import numpy as np
def cloth(npz,m,sub=1,thick=.0008,z=0):
    d=np.load(npz);v=d['v'];f=d['f'];n=int(round(len(v)**.5));me=bpy.data.meshes.new('cl');me.from_pydata(v.tolist(),[],f.tolist());uv=me.uv_layers.new()
    vi=np.empty(len(me.loops),int);me.loops.foreach_get('vertex_index',vi);uv.data.foreach_set('uv',np.stack([(vi%n)/(n-1),(vi//n)/(n-1)],1).astype('f').ravel())
    me.materials.append(m);o=bpy.data.objects.new('cl',me);sc.collection.objects.link(o);o.location.z=z;me.shade_smooth()
    s=o.modifiers.new('sm','SMOOTH');s.factor=.5;s.iterations=3;s=o.modifiers.new('s','SUBSURF');s.levels=s.render_levels=sub+1;s=o.modifiers.new('t','SOLIDIFY');s.thickness=thick;return o
def silkn(nt,p):   # μικρά κύματα και ύφανση, ώστε το μετάξι να μη μοιάζει με πλαστικό
    tc=nt.nodes.new('ShaderNodeTexCoord');prev=None
    for sc_,st,di,ax in((9,.55,.010,(1,1,.28)),(34,.35,.0028,(1,1,.22)),(1500,.30,.0003,(1,1,1))):
        mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=ax;n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc_;n.inputs['Detail'].default_value=3;b=nt.nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=st;b.inputs['Distance'].default_value=di
        nt.links.new(tc.outputs['Object'],mp.inputs[0]);nt.links.new(mp.outputs[0],n.inputs['Vector']);nt.links.new(n.outputs[0],b.inputs['Height'])
        if prev:nt.links.new(prev.outputs[0],b.inputs['Normal'])
        prev=b
    nt.links.new(prev.outputs[0],p.inputs['Normal'])
def silk(c,ro=.30,disc=None,sheen=.35):   # disc=(u,v,r,χρώμα)
    m=mat(c,ro);nt=m.node_tree;p=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');p.inputs['Sheen Weight'].default_value=sheen;p.inputs['Sheen Roughness'].default_value=.3;p.inputs['Anisotropic'].default_value=0;p.inputs['Specular IOR Level'].default_value=.42;silkn(nt,p)
    uv=nt.nodes.new('ShaderNodeUVMap');wv=nt.nodes.new('ShaderNodeTexNoise');wv.inputs['Scale'].default_value=9;mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(120,3,1);bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.10;bp.inputs['Distance'].default_value=.0006
    nt.links.new(uv.outputs[0],mp.inputs[0]);nt.links.new(mp.outputs[0],wv.inputs['Vector']);nt.links.new(wv.outputs[0],bp.inputs['Height'])
    if disc:
        u,v,r,c2=disc;vm=nt.nodes.new('ShaderNodeVectorMath');vm.operation='DISTANCE';vm.inputs[1].default_value=(u,v,0);nt.links.new(uv.outputs[0],vm.inputs[0]);lt=nt.nodes.new('ShaderNodeMapRange');lt.inputs[1].default_value=r-.0012;lt.inputs[2].default_value=r+.0012;lt.inputs[3].default_value=1;lt.inputs[4].default_value=0;nt.links.new(vm.outputs['Value'],lt.inputs[0])
        mx=nt.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[6].default_value=(*c,1);mx.inputs[7].default_value=(*c2,1);nt.links.new(lt.outputs[0],mx.inputs[0]);nt.links.new(mx.outputs[2],p.inputs['Base Color'])
    return m
def leather(c,ro=.34,s=420,b=.35):
    m=mat(c,ro,coat=.25,cr=.22);nt=m.node_tree;p=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');t=nt.nodes.new('ShaderNodeTexVoronoi');t.feature='DISTANCE_TO_EDGE';t.inputs['Scale'].default_value=s;bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=b;bp.inputs['Distance'].default_value=.0006;tc=nt.nodes.new('ShaderNodeTexCoord');nt.links.new(tc.outputs['Object'],t.inputs['Vector']);nt.links.new(t.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],p.inputs['Normal']);return m
def torus(R,r,loc,m,rot=(0,0,0),par=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=256,minor_segments=40);t=bpy.context.object;t.location=loc;t.rotation_euler=rot;t.parent=par;t.data.materials.append(m);t.data.shade_smooth();return t
steel=lambda:mat((.80,.79,.78),.10,1)
if k=='box':
    R=(.44,.002,.006);sweep(mat(R,.6));pm=mat((.50,.002,.006),.30,bump=.16,coat=.35,cr=.18);ins=mat((.80,.78,.75),.5);bgn[0].default_value=(.5,.02,.02,1);bgn[1].default_value=.07;E=.62
    # τρία κουτιά που αιωρούνται ανοιχτά, το ένα μέσα στη στήλη του άλλου
    z=.0
    for i,(r,h,rz) in enumerate([(.205,.150,.0),(.158,.118,.0),(.112,.088,.0)]):
        e=empty((0,0,z),rz)
        bpy.ops.mesh.primitive_cylinder_add(vertices=256,radius=r-.004,depth=h,end_fill_type='NOTHING',location=(0,0,h/2));o=bpy.context.object;o.parent=e;q=o.modifiers.new('s','SOLIDIFY');q.thickness=.005;q.offset=-1;q=o.modifiers.new('b','BEVEL');q.width=.0012;q.segments=3;q.limit_method='ANGLE';o.data.materials.append(pm);o.data.shade_smooth()
        cyl(r-.006,.004,(0,0,.003),pm,.0008,e);cyl(r-.0095,.002,(0,0,h*.55),ins,.0003,e)
        wrap('veil',r*1.05,r-.0034,h*.36,W8,par=e)
        lz=h+.040-i*.006;lh=h*.34;cyl(r,lh,(0,0,lz+lh/2),pm,.0022,e)
        g=bpy.data.lights.new('g','POINT');g.energy=.55*(r/.2)**2;g.color=(1,.90,.82);g.shadow_soft_size=r*.35;go=bpy.data.objects.new('g',g);sc.collection.objects.link(go);go.location=(0,0,h-.004);go.parent=e
        z+=lz+lh+.034-i*.004
        if i==2:decal('f',.150,(0,0,lz+lh+.0006),(-math.pi/2,0,0),W8,.35,0,e)
    spot((-1.7,-3.0,1.55),(.03,.55,.355),21,800,(1,.94,.89),.004);soft((1.7,-.6,1.2),(0,0,.3),.25,1.8,9,(1,.72,.68));soft((-1.5,.2,1.0),(0,0,.35),.12,1.6,6,(1,.85,.8));look((0,-2.75,.70),(0,0,.355))
if k=='bag':
    sweep(mat((.62,.60,.57),.72));bgn[0].default_value=(1,1,1,1);bgn[1].default_value=.16;E=.55
    lt=leather((.006,.006,.007),.30,300,.55);pat=mat((.42,.002,.006),.07,coat=1,cr=.02);st=steel()
    e=empty((0,0,0),.30);R=.19;zc=R+.001;rx=(math.pi/2,0,0);d=.082
    cyl(R,d,(0,0,zc),lt,.020,e,rx)
    for y in(-d/2+.012,d/2-.012):torus(R-.0005,.0032,(0,y,zc),lt,rx,e)
    # μισή όψη σε λάκα: το τρίτο Ο
    q=cyl(R-.024,.006,(0,-d/2-.0015,zc),pat,.0022,e,rx);c=box(.4,.4,.5,(-.2,-d/2,zc),pat,.0001,e);c.hide_render=True;bb=q.modifiers.new('x','BOOLEAN');bb.operation='DIFFERENCE';bb.object=c;bb.solver='EXACT';q.modifiers.move(1,0)
    torus(R-.022,.0036,(0,-d/2-.001,zc),st,rx,e)
    # λαβή-κρίκος
    torus(.082,.0085,(0,0,2*R+.070),st,(math.pi/2,0,.10),e)
    for x in(-.0,):box(.034,.030,.040,(x,0,2*R-.002),lt,.006,e)
    decal('veil',.112,(-.083,-d/2-.0008,zc),(0,0,0),(.80,.79,.78),.2,1,e)
    spot((-1.9,-2.4,1.65),(.02,.5,.32),17.5,620,(1,.95,.89),.005);soft((1.7,-.8,1.2),(0,0,.2),.5,1.5,9);soft((-.6,-1.6,1.3),(0,0,.2),.25,1.2,5);look((0,-2.1,.46),(0,0,.262))
if k=='scarf':
    sweep(mat((.030,.029,.029),.7));bgn[0].default_value=(1,1,1,1);bgn[1].default_value=.03;E=.65
    e=cloth('/tmp/3d/sim_head.npz',silk((.74,.71,.67),.43,(.5,.355,.135,(.42,.002,.006)),.6),1,.0009,.72)
    for o in [x for x in sc.objects if x.name.startswith('s')]:o.location.z=-.9
    spot((-2.1,-1.35,1.55),(0,-.02,.52),20,440,(1,.95,.90),.05,.35);soft((1.5,.5,1.1),(0,0,.5),.25,1.5,14);soft((.2,1.3,1.6),(0,1.6,.6),1.2,1.2,10)
    look((-.42,-1.95,.62),(0,-.02,.455))
if k=='shield':
    sweep(mat((.74,.72,.69),.55));bgn[0].default_value=(1,1,1,1);bgn[1].default_value=.30;E=.45
    e=empty((0,0,.0),.42);e.rotation_euler=(0,0,.30)
    # μονοκόμματος φακός, καμπύλη γύρω από το πρόσωπο
    n=160;mz=28;V=[];F=[]
    def edge_t(u):a=abs(u);return .033+.010*a-.003*math.cos(u*3)
    def edge_b(u):
        a=abs(u);nose=.040*math.exp(-(u/.13)**2);return -.027+nose*.62+.026*max(0,a-.5)
    for i in range(n+1):
        u=i/n*2-1;an=u*1.02;R=.082
        for j in range(mz+1):
            t=j/mz;z=edge_b(u)*(1-t)+edge_t(u)*t;r=R+.05*(z)**2;V.append((r*math.sin(an)*1.06,-r*math.cos(an)*1.0+.30*z*.22,z))
    for i in range(n):
        for j in range(mz):a=i*(mz+1)+j;F.append((a,a+mz+1,a+mz+2,a+1))
    me=bpy.data.meshes.new('ln');me.from_pydata(V,[],F);lm=bpy.data.materials.new('lens');lm.use_nodes=True;nt=lm.node_tree;nt.nodes.clear();ou=nt.nodes.new('ShaderNodeOutputMaterial');tr=nt.nodes.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.86,.045,.055,1);gl=nt.nodes.new('ShaderNodeBsdfGlossy');gl.inputs['Roughness'].default_value=.015;gl.inputs['Color'].default_value=(1,.93,.92,1);fr=nt.nodes.new('ShaderNodeLayerWeight');fr.inputs[0].default_value=.22;mx=nt.nodes.new('ShaderNodeMixShader')
    ge=nt.nodes.new('ShaderNodeNewGeometry');mt=nt.nodes.new('ShaderNodeMath');mt.operation='SUBTRACT';mt.use_clamp=True;nt.links.new(fr.outputs[0],mt.inputs[0]);nt.links.new(ge.outputs['Backfacing'],mt.inputs[1]);nt.links.new(mt.outputs[0],mx.inputs[0]);nt.links.new(tr.outputs[0],mx.inputs[1]);nt.links.new(gl.outputs[0],mx.inputs[2]);nt.links.new(mx.outputs[0],ou.inputs[0]);me.materials.append(lm);o=bpy.data.objects.new('ln',me);sc.collection.objects.link(o);me.shade_smooth();o.parent=e;o.location=(0,0,.0285)
    s=o.modifiers.new('t','SOLIDIFY');s.thickness=.0026;b=o.modifiers.new('b','BEVEL');b.width=.0007;b.segments=3;b.limit_method='ANGLE'
    bk=mat((.006,.006,.007),.08,coat=1)
    for sx in(-1,1):
        x=sx*.0735;c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.extrude=.0036;c.bevel_depth=.0011;c.bevel_resolution=5;sp=c.splines.new('BEZIER');sp.bezier_points.add(3)
        for p,(X,Y,Z) in zip(sp.bezier_points,[(x,-.046,.050),(x*1.0,.040,.051),(x*.975,.076,.043),(x*.95,.104,.006)]):p.co=(X,Y,Z);p.handle_left_type=p.handle_right_type='AUTO'
        q=bpy.data.objects.new('t',c);c.materials.append(mat((.30,.29,.29),.16,1));sc.collection.objects.link(q);q.parent=e
    spot((1.15,1.25,1.0),(-.02,-.03,.02),19,135,(1,.95,.90),.003);soft((-.9,-.9,.8),(0,0,.03),.5,.9,3.2);soft((-.62,-.75,.16),(0,0,.04),.07,.9,1.1);soft((.75,-.75,.3),(0,0,.04),.10,.9,1.0)
    look((-.10,-.82,.135),(-.004,-.012,.026));cam.lens=74
if k=='button':
    n=420;V=[];F=[]
    def Z(x,y):
        s=.0065/(1+math.exp((x-.068-.004*math.sin(y*9))/.0022));fold=.016*math.exp(-((x+.17+.35*y)/.045)**2)+.022*math.exp(-((x-.21+.25*y)/.05)**2)-.010*math.exp(-((x+.10+.38*y)/.05)**2)
        return s+fold+.004*math.sin(y*8+x*3)
    for j in range(n+1):
        for i in range(n+1):x=(i/n-.5)*.9;y=(j/n-.5)*1.1;V.append((x,y,Z(x,y)))
    for j in range(n):
        for i in range(n):a=j*(n+1)+i;F.append((a,a+1,a+n+2,a+n+1))
    me=bpy.data.meshes.new('c');me.from_pydata(V,[],F);m=mat((.0035,.0035,.004),.80);nt=m.node_tree;p=next(q for q in nt.nodes if q.type=='BSDF_PRINCIPLED');p.inputs['Sheen Weight'].default_value=.10;p.inputs['Sheen Roughness'].default_value=.35
    tc=nt.nodes.new('ShaderNodeTexCoord');bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.7;bp.inputs['Distance'].default_value=.0010
    wv=nt.nodes.new('ShaderNodeTexWave');wv.bands_direction='DIAGONAL';wv.inputs['Scale'].default_value=190;wv.inputs['Distortion'].default_value=1.6;wv.inputs['Detail'].default_value=2;wv.inputs['Detail Scale'].default_value=2
    nz=nt.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1400;ad=nt.nodes.new('ShaderNodeMath');ad.operation='ADD'
    nt.links.new(tc.outputs['Object'],wv.inputs['Vector']);nt.links.new(tc.outputs['Object'],nz.inputs['Vector']);nt.links.new(wv.outputs[-1] if wv.outputs[-1].type=='VALUE' else wv.outputs[0],ad.inputs[0]);nt.links.new(nz.outputs[0],ad.inputs[1]);nt.links.new(ad.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],p.inputs['Normal'])
    me.materials.append(m);o=bpy.data.objects.new('c',me);sc.collection.objects.link(o);me.shade_smooth()
    # ραφή: μικρές βελονιές δίπλα στην άκρη
    th=mat((.030,.030,.032),.5)
    for i in range(46):
        y=-.42+i*.0185;x=.054+.004*math.sin(y*9);bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,radius=1,location=(x,y,Z(x,y)+.0004));t=bpy.context.object;t.scale=(.0011,.0058,.0011);t.data.materials.append(th);t.data.shade_smooth()
    st=steel();en=mat((.52,.002,.006),.05,coat=1,cr=.01);r=.047
    for i,y in enumerate((.172,0,-.172)):
        x=-.004;z=Z(x,y)+.006
        torus(r-.0055,.0055,(x,y,z+.005),st);torus(r-.0135,.0011,(x,y,z+.0085),st) if i else None
        if i==0:torus(r-.0125,.0014,(x,y,z+.0045),st)
        if i==1:cyl(r-.007,.007,(x,y,z+.0045),en,.0016)
        if i==2:
            q=cyl(r-.007,.007,(x,y,z+.0045),en,.0012);c=box(.2,.2,.2,(x-.1,y,z),en,.0001);c.hide_render=True;bb=q.modifiers.new('x','BOOLEAN');bb.operation='DIFFERENCE';bb.object=c;bb.solver='EXACT';q.modifiers.move(1,0)
    bgn[0].default_value=(1,1,1,1);bgn[1].default_value=.03;E=.75
    spot((-1.4,1.3,.80),(0,0,0),22,250,(1,.95,.90),.025,.4);soft((.8,.7,.8),(0,0,0),.12,1.2,6);soft((.1,-.6,1.4),(0,-.1,0),.5,.12,3)
    look((.26,-.60,.88),(.0,-.012,0));cam.dof.use_dof=True;cam.dof.focus_distance=(Vector((.26,-.6,.88))-Vector((0,0,.01))).length;cam.dof.aperture_fstop=1.1
r=sc.render;r.engine='CYCLES';c=sc.cycles;c.samples=S;c.use_denoising=True;c.max_bounces=12;c.transparent_max_bounces=24;c.sample_clamp_indirect=6;c.caustics_reflective=False;c.caustics_refractive=False;r.resolution_x=W;r.resolution_y=H
sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast'
sc.view_settings.exposure=E;r.filepath=out;bpy.ops.render.render(write_still=True)
