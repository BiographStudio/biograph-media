from common import *
# Β: τοπογραφικό από κομμένο χαρτί. Οι ισοϋψείς ξεκινούν από το æ.
m=mark();NL=17;random.seed(3)
def hx(a,b,t): return ''.join('%02X'%round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in(0,2,4))
LY=[]
for i in range(NL):
    k=i/(NL-1)
    g=m if i==0 else m.buffer(.16+.30*i+.028*i*i,quad_segs=24)
    col='FBF1E4' if i==0 else (hx('E8946E','B4472B',min(1,k*1.8)) if k<.55 else hx('B4472B','5E1A17',(k-.55)/.45))
    mt=mat(f'p{i}',col,.85);n=mt.node_tree;nz=n.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=38;nz.inputs['Detail'].default_value=4;bp=n.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.02;n.links.new(nz.outputs['Fac'],bp.inputs['Height']);n.links.new(bp.outputs['Normal'],n.nodes['Principled BSDF'].inputs['Normal'])
    LY.append(solid(f'l{i}',g if i<NL-1 else box(-60,-60,60,60),.9 if i else .5,0,mt,.012))
cam.data.type='ORTHO';cam.data.ortho_scale=20.5
world('FFE9DC',.35);sun=light('SUN',(-9,8,9),5,3.4,'FFE2C4')
def setf(t):
    # κύμα που ξεκινά από το γράμμα και απλώνεται, το φως γέρνει μαζί
    for i,o in enumerate(LY):
        q=max(0,min(1,t*1.9-i/(NL-1)*.9));q=q*q*q*(q*(6*q-15)+10)
        o.location.z=(NL-1-i)*(.05+.30*q)-.45
    az=math.radians(-12*t);el=math.radians(90-34*t);d=Vector((math.sin(az)*math.cos(el),-math.cos(az)*math.cos(el),math.sin(el)));tg=Vector((0,0,2.4*t))
    cam.location=tg+d*70;cam.rotation_euler=Euler((math.pi/2-el,0,az))
    aim(sun,(-9,7-4*t,6.5+2*t))
cam.data.ortho_scale=62;cam.data.shift_y=.036
main(setf,'fbd')
