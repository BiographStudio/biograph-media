# Όρθιο αποτύπωμα: ομόκεντρες καθαρές γραμμές γύρω από έναν καμπύλο άξονα, με εσοχή αριστερά. Συνθετικό.
import numpy as np,cv2,json
from skimage.measure import find_contours
from scipy.ndimage import distance_transform_edt,gaussian_filter,map_coordinates
W,H=760,1180;LAM=26.5
def spline(P,n=400):
    P=np.array(P,float);P=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]);o=[]
    for i in range(1,len(P)-2):
        t=np.linspace(0,1,n)[:,None];a,b,c,d=P[i-1:i+3];o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return np.vstack(o)
sp=spline([(388,432),(404,520),(392,612),(338,690),(262,742)])
pad=700;im=np.ones((H+2*pad,W+2*pad),np.uint8)
for x,y in sp:im[int(y)+pad,int(x)+pad]=0
D=gaussian_filter(distance_transform_edt(im).astype(np.float32),5)
y,x=np.mgrid[0:H,0:W].astype(np.float32)
rng=np.random.default_rng(12);nz=lambda s,a:gaussian_filter(rng.normal(size=(H,W)),s)*a*s*3.2
NY=640
# εσοχή αριστερά: οι γραμμές μαζεύονται προς τα μέσα
sh=92*np.exp(-((y-NY)/88)**2)*np.exp(-((x-40)/150)**2)
# ελαφρά λοξή ανάπτυξη προς τα κάτω δεξιά, για να μην είναι τέλειοι κύκλοι
xs=x-sh+nz(95,5)+.05*(y-600);ys=y+nz(95,5)-.05*(x-380)
F=map_coordinates(D,[ys+pad,xs+pad],order=1)
cx,rx=W/2,318;cap=1.10;yt,yb=66+rx*cap,H-66-rx*cap
def inside(p,m=0):
    X,Y=p[:,0],p[:,1];dy=np.where(Y<yt,(Y-yt)/cap,np.where(Y>yb,(Y-yb)/cap,0));return (X-cx)**2+dy**2<(rx-m)**2
wedge=lambda p:(p[:,0]<118-.55*np.abs(p[:,1]-NY-6))      # σφήνα της εσοχής
res=[]
def cut(q,ok,k):
    i=0;n=len(q)
    if ok.all():res.append((k,q));return
    # κλειστή καμπύλη: ξεκίνα από κομμένο σημείο
    s=int(np.argmin(ok));q=np.roll(q,-s,0) if np.allclose(q[0],q[-1]) else q;ok=np.roll(ok,-s) if np.allclose(q[0],q[-1]) or True and len(q)==len(ok) and s and not ok[0] is None and False else (np.roll(ok,-s) if closed else ok)
    a=None
    for i,o in enumerate(np.r_[ok,False]):
        if o and a is None:a=i
        if not o and a is not None:
            if i-a>16:res.append((k,q[a:i]))
            a=None
core=sp[60:-60];res.append((0,core))
for k in range(1,26):
    for c in find_contours(F,k*LAM):
        q=c[:,::-1];closed=np.allclose(q[0],q[-1])
        if len(q)<40:continue
        if closed:q=q[:-1]
        ok=inside(q)&~wedge(q)
        if ok.all():res.append((k,np.vstack([q,q[:1]])));continue
        if closed:s=int(np.argmin(ok));q=np.roll(q,-s,0);ok=np.roll(ok,-s)
        a=None
        for i,o in enumerate(np.r_[ok,False]):
            if o and a is None:a=i
            if not o and a is not None:
                if i-a>26:res.append((k,q[a:i]))
                a=None
# διαγώνιες γραμμές μέσα στη σφήνα
for j in range(-3,5):
    t=np.linspace(0,1,120)[:,None];a=np.array([30,NY+30+j*LAM*1.17]);q=a+t*np.array([125,-78]);w=q+0;w[:,0]+=13
    ok=inside(q)&(w[:,0]<118-.55*np.abs(w[:,1]-NY-6)+8)
    if ok.sum()>14:res.append((13+abs(j),q[ok]))
out=[];rg=np.random.default_rng(4)
for k,q in res:
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))];L=d[-1]
    if L<26:continue
    n=max(3,int(L/17));s=np.linspace(0,L,n);p=np.stack([np.interp(s,d,q[:,i]) for i in(0,1)],1)
    cl=np.allclose(q[0],q[-1])
    for _ in range(3 if n>8 else 0):
        if cl:p=p[:-1];p=.25*np.roll(p,1,0)+.5*p+.25*np.roll(p,-1,0);p=np.vstack([p,p[:1]])
        else:p[1:-1]=.25*p[:-2]+.5*p[1:-1]+.25*p[2:]
    # παύλες: κομμάτια με μικρά κενά, ξεκινά με τυχαίο μέρος
    da=[];tot=0
    while tot<L+80:
        a=rg.choice([rg.uniform(46,110),rg.uniform(120,300)],p=[.42,.58]);da+= [a,17.];tot+=a+17
    out.append(dict(k=int(k),L=float(L),p=p.round(1).tolist(),da=[round(v,1) for v in da],o=round(float(rg.uniform(0,60)),1)))
json.dump(out,open('t/ridge2.json','w'))
def pth(p):
    # Catmull-Rom σε κυβικές
    p=np.array(p);cl=np.allclose(p[0],p[-1]);P=np.vstack([p[-2] if cl else p[0],p,p[1] if cl else p[-1]]);s=f'M{p[0][0]:.1f} {p[0][1]:.1f}'
    for i in range(1,len(P)-2):
        c1=P[i]+(P[i+1]-P[i-1])/6;c2=P[i+1]-(P[i+2]-P[i])/6;s+=f'C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {P[i+1][0]:.1f} {P[i+1][1]:.1f}'
    return s
if __name__=='__main__':
    b=''.join(f'<path d="{pth(r["p"])}" stroke-dasharray="{" ".join(map(str,r["da"]))}" stroke-dashoffset="{r["o"]}"/>' for r in out)
    open('t/r2.html','w').write(f'<body style="margin:0;background:#0b0b0b;display:flex"><svg viewBox="0 0 {W} {H}" height="1000" fill="none" stroke="#fff" stroke-width="5.6" stroke-linecap="round">{b}</svg>');print(len(out),len(b))
