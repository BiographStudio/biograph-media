# το δωμάτιο: λείος σκούρος σοβάς, μαύρο ακίνητο νερό που καθρεφτίζει το φως, μία γυαλιστερή πέτρινη σφαίρα
FZ=float(os.environ.get('FZ',.12))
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
f,b=mat('water',(.003,.003,.0035),.035,IOR=1.9);nt=f.node_tree;tc=nt.nodes.new('ShaderNodeTexCoord');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.6,1.5,1);nt.links.new(tc.outputs['Object'],mp.inputs[0]);n=noise(nt,1.5,1.5,mp.outputs[0]);bu=nt.nodes.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.07;bu.inputs['Distance'].default_value=.05;nt.links.new(n.outputs[0],bu.inputs['Height']);nt.links.new(bu.outputs[0],b.inputs['Normal'])
box((-9,-.85,-1),(9,-.65,8),w);box((-9,-9,FZ-.1),(9,-.84,FZ),f)
sm,_=mat('stone',(.012,.011,.011),.07,IOR=1.7)
rs=.27;bpy.ops.mesh.primitive_uv_sphere_add(segments=128,ring_count=64,radius=rs,location=((.86,-1.75,FZ+rs*.86) if port else (1.42,-1.7,FZ+rs*.86)));bpy.ops.object.shade_smooth();bpy.context.object.data.materials.append(sm)
wl=bpy.data.worlds.new('w');S.world=wl;wl.use_nodes=True;wl.node_tree.nodes['Background'].inputs[0].default_value=(.02,.03,.05,1);wl.node_tree.nodes['Background'].inputs[1].default_value=.08
S.render.filepath=OUT;bpy.ops.render.render(write_still=True)
