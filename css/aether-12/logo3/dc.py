from common import *
# Γ: κομμάτια στον αέρα που ευθυγραμμίζονται σε ένα μόνο σημείο θέασης
m=mark();random.seed(11)
ink=mat('ink','1B0A22',.38,Coat_Weight=.25,Coat_Roughness=.12);br=mat('brass','D7A45C',.2,Metallic=1.)
root=bpy.data.objects.new('root',None);sc.collection.objects.link(root)
xs=[-20,X(300),X(620),X(810),X(1000),X(1360),20];ys=[20,Y(210),Y(476),Y(536),Y(830),-20]
ps=[]
for i in range(len(xs)-1):
    for j in range(len(ys)-1):
        g=m.intersection(box(xs[i],ys[j+1],xs[i+1],ys[j]))
        for p in (g.geoms if hasattr(g,'geoms') else [g]):
            if p.geom_type=='Polygon' and p.area>.01: ps.append(p)
dep=[(k/(len(ps)-1)-.5)*12 for k in range(len(ps))];random.shuffle(dep);OB=[]
for p,z in zip(ps,dep): o=solid('p',p,1.5,0,ink,.0);o.parent=root;OB.append((o,z))
R=.022
for x,z in((0,-5),(810,1),(1692,5)): rod([(X(x),Y(-260),z),(X(x),Y(1420),z)],R,br).parent=root
for y,z in((0,4),(506,-2),(1156,-6)): rod([(X(-260),Y(y),z),(X(1950),Y(y),z)],R,br).parent=root
rod(ell(X(404),Y(818),404*U,338*U,-3.5),R,br,True).parent=root;rod(ell(X(1254),Y(578),438*U,578*U,3),R,br,True).parent=root
cam.data.type='ORTHO';cam.data.ortho_scale=18.8
sc.view_settings.view_transform='Standard';sc.view_settings.look='None'
# ουρανός: κάθετη διαβάθμιση στην κάμερα
n=w.node_tree;tc=n.nodes.new('ShaderNodeTexCoord');sp=n.nodes.new('ShaderNodeSeparateXYZ');rp=n.nodes.new('ShaderNodeValToRGB');lp=n.nodes.new('ShaderNodeLightPath');b2=n.nodes.new('ShaderNodeBackground');mx=n.nodes.new('ShaderNodeMixShader')
n.links.new(tc.outputs['Window'],sp.inputs[0]);n.links.new(sp.outputs['Y'],rp.inputs['Fac'])
e=rp.color_ramp.elements;e[0].position=0;e[0].color=(*lin('F2D3CF'),1);e[1].position=1;e[1].color=(*lin('9DB9E6'),1);x=e.new(.42);x.color=(*lin('E9DCEB'),1)
n.links.new(rp.outputs['Color'],b2.inputs[0]);n.links.new(lp.outputs['Is Camera Ray'],mx.inputs[0]);n.links.new(bg.outputs[0],mx.inputs[1]);n.links.new(b2.outputs[0],mx.inputs[2]);n.links.new(mx.outputs[0],n.nodes['World Output'].inputs[0])
world('DDE4FF',.4);light('AREA',(-14,12,16),(10,10),2600,'FFF1E2');light('AREA',(16,-4,8),(4,16),1500,'F3B7E4')
ez=lambda t:t*t*t*(t*(6*t-15)+10)
def setf(t):
    k=1-ez(min(1,t/.86))
    for o,z in OB:o.location.z=z
    az=math.radians(-54*k);tl=math.radians(20*k);d=Matrix.Rotation(az,3,'Y')@(Matrix.Rotation(tl,3,'X')@Vector((0,0,1)));cam.location=d*60
    cam.rotation_euler=(Matrix.Rotation(az,3,'Y')@Matrix.Rotation(tl,3,'X')).to_euler()
cam.data.ortho_scale=54
main(setf,'dc')
