# «Το βλέμμα»: ο πίνακας τεντώνεται ακτινικά και γίνεται ίριδα, η κόρη ανοίγει για το κείμενο, κλείνει στον επόμενο πίνακα
import numpy as np,cv2,os
import pig
from pig import Wd as W,Hd as H,S0,relief,smooth
port=H>W;PAD=int(.35*max(W,H))
cx,cy=W/2,H/2;RP=.435*W if port else .37*H
def grid(w,h):
    global R,TH
    yy,xx=np.mgrid[0:h,0:w].astype('f4');dx,dy=xx-w/2,yy-h/2;R=np.hypot(dx,dy);TH=np.arctan2(dy,dx)
grid(W,H)
def ring(seed,ks,amp):
    r=np.random.default_rng(seed);return lambda t:sum(a*np.sin(k*t+p) for k,a,p in zip(ks,amp,r.uniform(0,6.28,len(ks))))
NTH=4096
def rn(seed,fr):  # περιοδικός θόρυβος γωνίας
    r=np.random.default_rng(seed);f=np.zeros(NTH,complex);k=np.arange(1,fr*4);f[1:fr*4]=np.exp(2j*np.pi*r.random(len(k)))*np.exp(-(k/fr)**2);v=np.fft.ifft(f).real;return (v/np.abs(v).max()).astype('f4')
N1,N2,N3=rn(1,18),rn(2,90),rn(3,300)
def look(n,t):return n[(t/(2*np.pi)*NTH).astype(int)%NTH]
_c={}
def src(i):
    if i not in _c:
        if len(_c)>3:_c.pop(next(iter(_c)))
        im=pig.load(i,W,H);_c[i]=im
    return _c[i]
def iris(i,o,ang):
    # o: 0 πίνακας, 1 ίριδα με ανοιχτή κόρη
    h=RP*o*(1+.018*look(N1,TH+ang)+.012*look(N2,TH+ang));n=o*o*o;g=1-.84*o;tw=.55*o*np.exp(-np.maximum(R-h,0)/(.9*RP))
    rs=R*(1-o)+o*(RP*.62+np.maximum(R-h,0)*g*1.35+n*RP*(.12*look(N1,TH+ang)+.10*look(N2,TH+ang)+.012*look(N3,TH+ang)))
    if o<1: rs=np.where(True,rs,R)
    th=TH+ang+tw
    im=src(i);out=cv2.remap(im,(cx+rs*np.cos(th)).astype('f4'),(cy+rs*np.sin(th)).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    return out,h
hsv=lambda im,s:(lambda g:g+(im-g)*s)(im.mean(2,keepdims=True))
def frame(a,b,o,m,ang,dim=1.,sat=1.):
    # a,b πίνακες· o άνοιγμα κόρης· m 0..1 πόσο έχει περάσει ο b
    A,h=iris(a,o,ang)
    if m>0:
        B,_=iris(b,o,ang);d=(R-h)/(.75*max(W,H));q=m*1.5-.25-d*.55-.22*look(N2,TH+ang)-.12*look(N3,TH+ang);k=smooth(q/.14+.5)[...,None].astype('f4');im=A*(1-k)+B*k
    else: im=A.astype('f4')
    im=relief(im.clip(0,255).astype('u1'),k=.9+.5*o).astype('f4')
    # φωτισμός αίθουσας: προβολέας στη μέση, σκοτάδι στις άκρες, ποτέ λευκό
    lu=im.mean(2,keepdims=True)/255;pale=1-np.clip((im.max(2,keepdims=True)-im.min(2,keepdims=True))/(im.max(2,keepdims=True)+1)*1.9,0,1);im=hsv(im*(1-.62*(1-o)*np.clip(lu-.4,0,1)*(.25+.75*pale)),1+.22*(1-o));q=np.hypot((R*np.cos(TH))/(W*.62),(R*np.sin(TH))/(H*.60));im=im*(1-(1-o)*.5*smooth((q-.35)/.95))[...,None]
    if o>0:
        e=(R-h)/S0;v=np.clip(e/2.2,0,1)                        # κόψη κόρης
        rim=1-.72*o*np.exp(-np.maximum(e,0)/26)                 # σκιά προς την κόρη
        glow=1+.55*o*np.exp(-((e-105)/75)**2)                   # φως στη μέση της ίριδας
        out=1-.8*o*np.clip((R-RP*1.3)/(RP*1.35),0,1)**1.2     # σβήνει προς τις άκρες
        lu=im.mean(2,keepdims=True)/255;im=im*(1-.78*o*np.clip(lu-.25,0,1)**1.1*(.3+.7*pale))
        im=hsv(im,(1+.45*o)*sat)*(rim*glow*out*(v if o>.02 else 1))[...,None]
    return (im*dim).clip(0,255).astype('u1')

if __name__=='__main__':
    import sys
    if sys.argv[1]=='t':
        o=[frame(int(x),0,v,0,0) for x,v in [a.split(':') for a in sys.argv[2:]] for v in[float(v)]]
        f=[cv2.resize(i,None,fx=.6,fy=.6,interpolation=3) for i in o];cv2.imwrite('/tmp/p.jpg',np.hstack(f))
    else:
        out=sys.argv[1];n=int(sys.argv[2]);os.makedirs(out,exist_ok=True)
        for i in map(int,sys.argv[3:]):
            for k in range(n+1): cv2.imwrite(f'{out}/{i}-{k:02d}.webp',frame(i,0,float(smooth(np.float64((k/n)**.85))) if k else 0,0,0),[cv2.IMWRITE_WEBP_QUALITY,74])
            d=int(np.hypot(W,H))+8;grid(d,d)
            c0=(cx,cy);globals()['cx'],globals()['cy']=W/2,H/2
            cv2.imwrite(f'{out}/{i}-i.webp',frame(i,0,1.,0,0),[cv2.IMWRITE_WEBP_QUALITY,70]);grid(W,H)
