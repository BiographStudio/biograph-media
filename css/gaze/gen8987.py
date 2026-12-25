# «Το βλέμμα» v2: ένας πίνακας + μία ίριδα με διάφανη κόρη ανά σκηνή (όχι σειρές καρέ). Όλη η κίνηση γίνεται με transform/opacity
import sys,os,cv2,numpy as np,pig
pig.P.update({8987:((.004,.004,.996,.996),float(os.environ.get('FX','.55')),.47,1.0),547951:((.03,.09,.97,.90),.5,.36,1.0),436833:((.02,.025,.98,.975),.495,.52,1.0),1:((0,0,1,1),.5,.5,1),436532:((.02,.02,.98,.98),.5,.42,1)})
from iris import *
import iris as J
out=sys.argv[1];os.makedirs(out,exist_ok=True)
sv=lambda n,im,q:cv2.imwrite(f'{out}/{n}.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q])
IS=int(os.environ.get('IS',1500))
_l=pig.load
def load(i,W=W,H=H):
    return cv2.resize(cv2.imread('light/mp.png' if port else 'light/dp.png'),(W,H),interpolation=cv2.INTER_AREA) if i==1 else _l(i,W,H)
pig.load=load
for i in map(int,sys.argv[2:]):
    im=frame(i,0,0,0,0) if i!=1 else load(1)
    if i==547951: im=(im*.92).astype('u1')
    sv(f'{i}-p',im,80)
    d=int(np.hypot(W,H)*float(os.environ.get("EX",1)))+8;J.grid(d,d);J._c.clear()
    r=frame(i,0,1.,0,0,sat=1.15 if i!=1 else 1);h=RP*(1+.018*look(N1,TH_:=J.TH)+.012*look(N2,TH_));a=np.clip((J.R-h)/(3*S0)+.4,0,1)
    r=np.dstack([r,(a*255).astype('u1')]);r=cv2.resize(r,(IS,IS),interpolation=cv2.INTER_AREA);sv(f'{i}-i',r,74);J.grid(W,H)
    print(i,[os.path.getsize(f'{out}/{i}-{k}.webp')//1000 for k in 'pi'],flush=True)
