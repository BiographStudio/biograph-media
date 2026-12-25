H=1.95;w0=H/1.486/2;aa=math.radians(24);v=[];f=[];t=.045
n=20;m2=40
for side in(0,1):
  for sg in(-1,1):
    for i in range(n+1):
      u=i/n*w0;zb=H*.33*(1-i/n)
      for j in range(m2+1): v.append((sg*u*math.cos(aa),-u*math.sin(aa)+side*t,zb+(H-zb)*j/m2+.002))
q_=(n+1)*(m2+1)
for g_ in range(4):
  for i in range(n):
    for j in range(m2):
      a_=g_*q_+i*(m2+1)+j;f.append((a_,a_+m2+1,a_+m2+2,a_+1))
mm=bpy.data.meshes.new('mk');mm.from_pydata(v,[],f);mo=bpy.data.objects.new('mk',mm);S.collection.objects.link(mo)
at=mm.attributes.new('g','FLOAT','POINT');at.data.foreach_set('value',[max(0,1-((p[2]-H*.33*(1-abs(p[0])/(w0*math.cos(aa))))/(H*.86)))**1.7 for p in v])
E_=bpy.data.materials.new('mk');E_.use_nodes=True;tt=E_.node_tree;bb=tt.nodes['Principled BSDF'];bb.inputs['Base Color'].default_value=(.02,.02,.02,1);bb.inputs['Roughness'].default_value=.4;bb.inputs['Emission Color'].default_value=(1,.985,.96,1)
A_=tt.nodes.new('ShaderNodeAttribute');A_.attribute_name='g';Q_=tt.nodes.new('ShaderNodeMath');Q_.operation='MULTIPLY';Q_.inputs[1].default_value=float(MK);tt.links.new(A_.outputs['Fac'],Q_.inputs[0]);tt.links.new(Q_.outputs[0],bb.inputs['Emission Strength']);mo.data.materials.append(E_)
