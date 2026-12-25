# το δωμάτιο: λείος σκούρος σοβάς, μαύρη γυαλισμένη πέτρα στο δάπεδο, η καρέκλα του ζωγράφου στο κέντρο
FZ=float(os.environ.get('FZ',.10))
def mat(name,col,rough,**k):
    m=bpy.data.materials.new(name);m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough
    for a,v in k.items(): b.inputs[a.replace('_',' ')].default_value=v
    return m,b
def box(a,b,m):
    bpy.ops.mesh.primitive_cube_add(size=1,location=[(p+q)/2 for p,q in zip(a,b)]);o=bpy.context.object;o.scale=[abs(q-p) for p,q in zip(a,b)];bpy.ops.object.transform_apply(scale=True);o.data.materials.append(m);return o
def noise(nt,sc,det,vec=None):
    n=nt.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det
    if vec: nt.links.new(vec,n.inputs['Vector'])
    return n
w,b=mat('wall',(.12,.112,.105),.62);nt=w.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,.45);nt.links.new(tc.outputs['Object'],mp.inputs[0])
n=noise(nt,1.3,6,mp.outputs[0]);cr=nt.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.3;cr.color_ramp.elements[0].color=(.075,.069,.064,1);cr.color_ramp.elements[1].position=.75;cr.color_ramp.elements[1].color=(.17,.158,.147,1);nt.links.new(n.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],b.inputs['Base Color'])
n2=noise(nt,5,8,mp.outputs[0]);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.10;bu.inputs['Distance'].default_value=.04;nt.links.new(n2.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
# μαύρη πέτρα: καθρέφτης με ελάχιστα θαμπά νερά
f,b=mat('stone',(0,0,0),.09,IOR=1.7);nt=f.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');n=noise(nt,1.1,7,tc.outputs['Object']);mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=.35;mr.inputs[2].default_value=.7;mr.inputs[3].default_value=.05;mr.inputs[4].default_value=.17;nt.links.new(n.outputs[0],mr.inputs[0]);nt.links.new(mr.outputs[0],b.inputs['Roughness'])
box((-9,-9,FZ-.1),(9,9,FZ),f)   # μαύρο παντού: μόνο η γυαλισμένη πέτρα κάτω από την καρέκλα
# σκαμπό: στρογγυλό κάθισμα από σκούρα καρυδιά, λεπτά πόδια που ανοίγουν, ένα μεταλλικό στεφάνι
wo,b=mat('yellow',(1.0,.60,.0),.14,IOR=1.5);b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.04
me=wo
SX,SY,SH=0,-1.75,float(os.environ.get('SH',.50));t=FZ+SH
bpy.ops.mesh.primitive_cylinder_add(vertices=128,radius=.185,depth=.034,location=(SX,SY,t));o=bpy.context.object;bpy.ops.object.shade_smooth_by_angle(angle=.6);o.data.materials.append(wo);x=o.modifiers.new('b','BEVEL');x.width=.012;x.segments=5
def rod(p0,p1,r,m):
    d=p1-p0;bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=r,depth=d.length,location=(p0+p1)/2);o=bpy.context.object;o.rotation_euler=d.to_track_quat('Z','Y').to_euler();bpy.ops.object.shade_smooth_by_angle(angle=.6);o.data.materials.append(m)
for a in range(3 if 0 else 4):
    an=math.radians(28)+a*math.pi/2;rod(Vector((SX+.115*math.cos(an),SY+.115*math.sin(an),t-.01)),Vector((SX+.19*math.cos(an),SY+.19*math.sin(an),FZ)),.0115,wo)
q=.36;rr=.115+(.19-.115)*(1-q);bpy.ops.mesh.primitive_torus_add(major_radius=rr,minor_radius=.006,major_segments=96,location=(SX,SY,FZ+q*SH));bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(me)
def area(loc,to,size,e,col=(1,.95,.86)):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=size;l.color=col;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=o.visible_glossy=False;return o
area((-1.5,-3.6,1.9),(0,SY,.35),.7,64);area((1.4,-.6,1.5),(0,SY,.35),.5,46)
wl=bpy.data.worlds.new('w');S.world=wl;wl.use_nodes=True;wl.node_tree.nodes['Background'].inputs[0].default_value=(.02,.03,.05,1);wl.node_tree.nodes['Background'].inputs[1].default_value=0
S.render.filepath=OUT;bpy.ops.render.render(write_still=True)
if os.environ.get('BOTH'):   # το ίδιο δωμάτιο, φωτισμένο, χωρίς να φαίνεται η γραμμή
    for o in S.objects:
        if o.type=='CURVE': o.visible_camera=o.visible_glossy=False
    S.render.filepath=OUT.replace('.png','-r.png');bpy.ops.render.render(write_still=True)
