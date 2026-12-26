# The Shield · καμπάνια προϊόντος. python3 sh4.py -- W H samples out
import bpy,sys,math,random
from mathutils import Vector
W,H,S,out=sys.argv[sys.argv.index('--')+1:][:4];W,H,S=int(W),int(H),int(S)
bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;C=sc.collection
def add(o):C.objects.link(o);return o
def mat(n,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF']
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return m
# ── φακός: μία επιφάνεια με διπλή καμπύλη
HL=7.35;R=8.6;RV=17.
def edge(s):
    a=abs(s)/HL
    top=2.42+.62*a**1.7-.22*math.exp(-(s/1.7)**2)
    low=-2.95+.18*a+1.75*a**4.2+2.15*math.exp(-abs(s/1.28)**2.3)
    r=.95;d=max(0,abs(s)-(HL-r))/r;k=math.sqrt(max(0,1-d*d));mid=1.95
    return (mid+(low-mid)*(.30+.70*k) if d>0 else low),(mid+(top-mid)*(.45+.55*k) if d>0 else top)
def P(s,z):
    a=s/R;q=R-(z-.2)**2/(2*RV);return Vector((q*math.sin(a),-(q*math.cos(a))+R,z))
nu,nv=300,70;V=[];F=[]
for i in range(nu+1):
    s=-HL+2*HL*i/nu;lo,hi=edge(s)
    for j in range(nv+1):V.append(P(s,lo+(hi-lo)*j/nv))
for i in range(nu):
    for j in range(nv):
        a=i*(nv+1)+j;F.append((a,a+nv+1,a+nv+2,a+1))
me=bpy.data.meshes.new('l');me.from_pydata(V,[],F);me.shade_smooth();L=add(bpy.data.objects.new('lens',me))
so=L.modifiers.new('s','SOLIDIFY');so.thickness=.24;so.offset=1
bv=L.modifiers.new('b','BEVEL');bv.width=.055;bv.segments=4;bv.limit_method='ANGLE';bv.angle_limit=math.radians(50);bv.harden_normals=False
# κόκκινο κρύσταλλο που σκουραίνει προς τα πάνω + λεπτή επίστρωση καθρέφτη
g=bpy.data.materials.new('glass');g.use_nodes=True;N=g.node_tree;N.nodes.clear();K=N.links.new
o=N.nodes.new('ShaderNodeOutputMaterial');mx=N.nodes.new('ShaderNodeMixShader');rf=N.nodes.new('ShaderNodeBsdfRefraction');gl=N.nodes.new('ShaderNodeBsdfGlossy');fr=N.nodes.new('ShaderNodeFresnel');tc=N.nodes.new('ShaderNodeNewGeometry');sp=N.nodes.new('ShaderNodeSeparateXYZ');mr=N.nodes.new('ShaderNodeMapRange');cr=N.nodes.new('ShaderNodeValToRGB');ma=N.nodes.new('ShaderNodeMath')
rf.inputs['IOR'].default_value=1.03;rf.inputs['Roughness'].default_value=0;gl.inputs['Roughness'].default_value=.012;gl.inputs['Color'].default_value=(1,.82,.80,1);fr.inputs['IOR'].default_value=1.55
K(tc.outputs['Position'],sp.inputs[0]);K(sp.outputs['Z'],mr.inputs['Value']);mr.inputs['From Min'].default_value=.3;mr.inputs['From Max'].default_value=5.7
cr.color_ramp.elements[0].color=(.95,.035,.03,1);cr.color_ramp.elements[1].color=(.17,.0,.006,1);e=cr.color_ramp.elements.new(.45);e.color=(.8,.009,.014,1)
K(mr.outputs[0],cr.inputs[0]);K(cr.outputs[0],rf.inputs['Color']);ma.operation='MULTIPLY_ADD';ma.inputs[1].default_value=.95;ma.inputs[2].default_value=.13;K(fr.outputs[0],ma.inputs[0]);K(ma.outputs[0],mx.inputs[0]);K(rf.outputs[0],mx.inputs[1]);K(gl.outputs[0],mx.inputs[2]);K(mx.outputs[0],o.inputs[0]);me.materials.append(g)
metal=mat('m',Base_Color=(.82,.80,.78,1),Metallic=1,Roughness=.09);ringm=mat('r',Base_Color=(.95,.94,.92,1),Metallic=1,Roughness=.24);black=mat('k',Base_Color=(.006,.005,.006,1),Roughness=.06,Coat_Weight=1,Coat_Roughness=.02)
# ── βραχίονες: γλυπτή λάμα από γυαλισμένο μέταλλο
objs=[L]
for sx in(-1,1):
    e=P(sx*(HL-.55),1.95);n=46;V=[];F=[]
    tip=Vector((sx*6.1,e.y+13.2,-2.75))
    for i in range(n+1):
        t=i/n;p=Vector((e.x+(sx*.42)*math.sin(math.pi*min(1,t*1.15))+(tip.x-e.x)*t**1.6,e.y-.02+(tip.y-e.y)*t,e.z+.05*t-(4.75)*max(0,(t-.60)/.40)**1.9))
        h=(.86*(1-t)**1.5+.30);th=.13*(1-.25*t)
        for a in range(20):
            w=2*math.pi*a/20;cx,cz=math.cos(w),math.sin(w);q=lambda v,m:math.copysign(abs(v)**m,v)
            V.append(p+Vector((q(cx,.55)*th,0,q(cz,.55)*h*.5*1.7)))
    for i in range(n):
        for a in range(20):F.append((i*20+a,i*20+(a+1)%20,(i+1)*20+(a+1)%20,(i+1)*20+a))
    F+= [tuple(range(20)),tuple(range(n*20,n*20+20))]
    m=bpy.data.meshes.new('t');m.from_pydata(V,[],F);m.shade_smooth();m.materials.append(metal);T=add(bpy.data.objects.new('t',m));objs.append(T)
    # το Ο της μάρκας, κούμπωμα πάνω στον φακό
    c=P(sx*(HL-1.25),1.98);d=(P(sx*(HL-1.25)+.01,1.98)-P(sx*(HL-1.25)-.01,1.98)).normalized();nrm=Vector((d.y,-d.x,0));nrm=nrm if nrm.y<0 else -nrm
    bpy.ops.mesh.primitive_torus_add(major_radius=.56,minor_radius=.115,major_segments=96,minor_segments=24,location=c+nrm*.27);k=bpy.context.object;k.rotation_euler=nrm.to_track_quat('Z','Y').to_euler();k.data.materials.append(ringm);k.data.shade_smooth();objs.append(k)
rt=bpy.data.objects.new('root',None);add(rt)
for q in objs:q.parent=rt
rt.location=(0,0,2.80);rt.rotation_euler=(math.radians(-2.0),0,math.radians(-27))
# ── σκηνή: μαύρη λάκα, κόκκινος δίσκος σαν ήλιος πίσω
def plane(sz,loc,rot,m):
    bpy.ops.mesh.primitive_plane_add(size=sz,location=loc,rotation=rot);p=bpy.context.object;p.data.materials.append(m);return p
plane(400,(0,0,0),(0,0,0),black)
bk=bpy.data.materials.new('bk');bk.use_nodes=True;N=bk.node_tree;N.nodes.clear();K=N.links.new;o=N.nodes.new('ShaderNodeOutputMaterial');em=N.nodes.new('ShaderNodeEmission');tc=N.nodes.new('ShaderNodeTexCoord');mp=N.nodes.new('ShaderNodeMapping');gr=N.nodes.new('ShaderNodeTexGradient');cr=N.nodes.new('ShaderNodeValToRGB');gr.gradient_type='SPHERICAL'
K(tc.outputs['Object'],mp.inputs[0]);mp.inputs['Scale'].default_value=(.021,.021,.021);K(mp.outputs[0],gr.inputs[0]);K(gr.outputs[0],cr.inputs[0]);cr.color_ramp.elements[0].color=(.0035,.0,.0008,1);cr.color_ramp.elements[1].color=(.80,.012,.012,1);e=cr.color_ramp.elements.new(.42);e.color=(.085,.0008,.003,1);K(cr.outputs[0],em.inputs[0]);K(em.outputs[0],o.inputs[0])
plane(300,(6,62,13),(math.pi/2,0,0),bk)
def soft(loc,tgt,a,b,e,c=(1,1,1),vis=True):
    l=bpy.data.lights.new('l','AREA');l.shape='RECTANGLE';l.size=a;l.size_y=b;l.energy=e;l.color=c;q=add(bpy.data.objects.new('l',l));q.location=loc;q.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();q.visible_camera=False;return q
def card(loc,tgt,a,b,e,c=(1,1,1)):
    # μαλακό φως με ντεγκραντέ, σαν ύφασμα διάχυσης σε στούντιο
    m=bpy.data.materials.new('c');m.use_nodes=True;N=m.node_tree;N.nodes.clear();K=N.links.new;o=N.nodes.new('ShaderNodeOutputMaterial');em=N.nodes.new('ShaderNodeEmission');t=N.nodes.new('ShaderNodeTexCoord');sp=N.nodes.new('ShaderNodeSeparateXYZ');r=N.nodes.new('ShaderNodeValToRGB');K(t.outputs['Generated'],sp.inputs[0]);w1=N.nodes.new('ShaderNodeMath');w1.operation='PINGPONG';w1.inputs[1].default_value=.5;K(sp.outputs['X'],w1.inputs[0]);w2=N.nodes.new('ShaderNodeMath');w2.operation='MULTIPLY';w2.inputs[1].default_value=2;K(w1.outputs[0],w2.inputs[0]);w3=N.nodes.new('ShaderNodeMath');w3.operation='MULTIPLY';K(w2.outputs[0],w3.inputs[0]);K(sp.outputs['Y'],w3.inputs[1]);K(w3.outputs[0],r.inputs[0]);r.color_ramp.interpolation='EASE';r.color_ramp.elements[0].color=(0,0,0,1);r.color_ramp.elements[1].color=(*c,1);em.inputs[1].default_value=e;K(r.outputs[0],em.inputs[0]);K(em.outputs[0],o.inputs[0])
    p=plane(1,loc,(0,0,0),m);p.scale=(a,b,1);p.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('Z','Y').to_euler();p.visible_camera=False;p.visible_shadow=False
card((-34,-28,17),(0,0,4),30,34,5.2,(1,.93,.9))
card((44,34,13),(5,5,4),44,30,8,(1,.95,.93))
card((14,-50,30),(0,0,4),34,16,3.2,(1,.9,.88))
card((16,-46,16),(4,0,4),9,9,9)
soft((2,26,24),(0,2,2),26,5,4200,(1,.72,.66))
col=bpy.data.collections.new('steel');[col.objects.link(q) for q in objs[1:]]
for q in(soft((-9,-26,17),(2,-1,4.5),7,7,2600,(1,.97,.95)),soft((17,-24,9),(3,-1,4.5),3,10,1100,(1,.97,.95))):q.light_linking.receiver_collection=col
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.004,.002,.003,1)
cam=bpy.data.cameras.new('c');co=add(bpy.data.objects.new('c',cam));sc.camera=co;co.location=(3.2,-46,8.0);tg=Vector((1.95,3.0,3.45));co.rotation_euler=(tg-co.location).to_track_quat('-Z','Y').to_euler();cam.lens=84;cam.sensor_fit='HORIZONTAL';cam.sensor_width=33;cam.dof.use_dof=True;cam.dof.focus_distance=44.4;cam.dof.aperture_fstop=.045*100/10
r=sc.render;r.engine='CYCLES';c=sc.cycles;c.samples=S;c.use_denoising=True;c.max_bounces=12;c.transmission_bounces=10;c.transparent_max_bounces=10;c.caustics_refractive=True;c.sample_clamp_indirect=6;r.resolution_x=W;r.resolution_y=H;sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - Medium High Contrast';r.filepath=out;bpy.ops.render.render(write_still=True)
