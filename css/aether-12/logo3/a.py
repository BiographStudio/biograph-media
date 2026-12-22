from common import *
# Α: χρυσό μέσα σε πράσινο μάρμαρο. Το φως γυρίζει χαμηλά.
m=mark();slab=box(-30,-40,30,40).difference(m)
mar=mat('marble','14342B',.42,Coat_Weight=.12,Coat_Roughness=.3)
nt=mar.node_tree;N=nt.nodes;L=nt.links;bs=N['Principled BSDF'];tc=N.new('ShaderNodeTexCoord')
n1=N.new('ShaderNodeTexNoise');n1.inputs['Scale'].default_value=.16;n1.inputs['Detail'].default_value=9;n1.inputs['Distortion'].default_value=1.2;L.new(tc.outputs['Object'],n1.inputs['Vector'])
r1=N.new('ShaderNodeValToRGB');e=r1.color_ramp.elements;e[0].position=.3;e[0].color=(*lin('0B2A22'),1);e[1].position=.72;e[1].color=(*lin('2F6452'),1)
L.new(n1.outputs['Fac'],r1.inputs['Fac'])
def vein(scale,dist,lo,hi,colr,prev,rot):
    mp=N.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,0,rot);mp.inputs['Location'].default_value=(7.3,2.1,0);L.new(tc.outputs['Object'],mp.inputs['Vector'])
    v=N.new('ShaderNodeTexNoise');v.inputs['Scale'].default_value=scale;v.inputs['Detail'].default_value=8;v.inputs['Distortion'].default_value=dist;L.new(mp.outputs['Vector'],v.inputs['Vector'])
    s=N.new('ShaderNodeMath');s.operation='SUBTRACT';s.inputs[1].default_value=.5;L.new(v.outputs['Fac'],s.inputs[0]);a=N.new('ShaderNodeMath');a.operation='ABSOLUTE';L.new(s.outputs[0],a.inputs[0])
    mr=N.new('ShaderNodeMapRange');mr.inputs['From Min'].default_value=lo;mr.inputs['From Max'].default_value=hi;mr.inputs['To Min'].default_value=1;mr.inputs['To Max'].default_value=0;L.new(a.outputs[0],mr.inputs['Value'])
    mx=N.new('ShaderNodeMix');mx.data_type='RGBA';L.new(mr.outputs['Result'],mx.inputs['Factor']);L.new(prev,mx.inputs[6]);mx.inputs[7].default_value=(*lin(colr),1);return mx.outputs[2]
o=vein(.055,1.1,0,.010,'7F9C8C',r1.outputs['Color'],.6);o=vein(.10,1.5,0,.0035,'C9B98F',o,-.5)
L.new(o,bs.inputs['Base Color'])
gold=mat('gold','F2C27A',.42,Metallic=1.);gn=gold.node_tree;nz=gn.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.4;nz.inputs['Detail'].default_value=6;bp=gn.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.10;gn.links.new(nz.outputs['Fac'],bp.inputs['Height']);gn.links.new(bp.outputs['Normal'],gn.nodes['Principled BSDF'].inputs['Normal'])
br=mat('brass','D9A85F',.22,Metallic=1.)
solid('slab',slab,1.2,-1.2,mar,.045)
G=solid('gold',box(-9,-7,9,7),.1,-.62,gold)
R=.018;z=.012
for x in(0,810,1692): rod([(X(x),Y(-190),z),(X(x),Y(1330),z)],R,br)
for y in(0,506,1156): rod([(X(-190),Y(y),z),(X(1882),Y(y),z)],R,br)
rod(ell(X(404),Y(818),404*U,338*U,z),R*.8,br,True);rod(ell(X(1254),Y(578),438*U,578*U,z),R*.8,br,True)
cam.data.type='ORTHO';cam.data.ortho_scale=19.6;aim(cam,(0,-.001,60),(0,0,0));cam.rotation_euler=(0,0,0)
world('E9DCC4',.55)
key=light('AREA',(0,0,0),(9,18),5200,'FFE3BC');fill=light('AREA',(0,10,26),(34,14),1500,'CFE4FF')
def setf(t):
    q=max(0,min(1,(t-.04)/.72));q=q*q*q*(q*(6*q-15)+10);G.location.z=-1.32+1.21*q   # ο χρυσός ανεβαίνει και γεμίζει το χάραγμα
    a=math.radians(205-130*t)   # το φως περνά από αριστερά, πάνω, δεξιά
    aim(key,(17*math.cos(a),15*math.sin(a)*1+3,9.5+4*math.sin(math.pi*t)),(0,0,0))
    aim(fill,(-13+26*t,6,24),(0,0,0))
if __name__=='__main__': main(setf,'a')
