# «Χρωστική»: πινελιές ενός πίνακα διαλύονται, γίνονται στρόβιλος γύρω από το κείμενο και ξαναχτίζουν τον επόμενο πίνακα
import numpy as np,cv2,sys,os,math
from numba import njit
Wd,Hd=int(os.environ.get('PW',720)),int(os.environ.get('PH',1280));S0=min(Wd,Hd)/720
SP=2.75*S0*(1 if Hd>Wd else 1.15)
# id: (crop μέσα στον πίνακα l,t,r,b), εστίαση x,y (0-1), ζουμ
P={435809:((.01,.015,.99,.985),.66,.6,1),435868:((.02,.03,.98,.975),.5,.4,1),437881:((.02,.02,.975,.98),.5,.42,1),435844:((.03,.03,.985,.97),.46,.45,1),438817:((.03,.03,.97,.97),.42,.5,1),436532:((.03,.03,.96,.97),.48,.45,1),
436535:((.04,.04,.955,.955),.72,.45,1),436524:((.02,.02,.97,.97),.4,.5,1),436819:((.02,.02,.98,.98),.56,.13,2.3),45434:((.02,.03,.98,.97),.24,.42,1.12),437980:((.02,.02,.97,.97),.5,.5,1),436528:((.02,.02,.98,.98),.55,.45,1),438821:((.03,.03,.97,.97),.7,.5,1),436575:((.02,.02,.98,.98),.55,.4,1)}
def load(i,W=Wd,H=Hd):
    c,fx,fy,z=P[i];im=cv2.imread(f'met/{i}.jpg');h,w=im.shape[:2];im=im[int(c[1]*h):int(c[3]*h),int(c[0]*w):int(c[2]*w)];h,w=im.shape[:2]
    s=max(W/w,H/h)*z;cw,ch=W/s,H/s;x=np.clip(fx*w-cw/2,0,w-cw);y=np.clip(fy*h-ch/2,0,h-ch)
    return cv2.resize(im[int(y):int(y+ch),int(x):int(x+cw)],(W,H),interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC)
def relief(im,lx=-.6,ly=-.5,k=.9):
    g=cv2.cvtColor(im,6).astype('f4')/255;d=g-cv2.GaussianBlur(g,(0,0),6*S0);gx=cv2.Sobel(d,5,1,0);gy=cv2.Sobel(d,5,0,1)
    l=1+k*(-(gx*lx+gy*ly));return (im*np.clip(l,.55,1.6)[...,None]).clip(0,255).astype('u1')
def dabs(i,seed=0):
    im=load(i);r=np.random.default_rng(seed);nx,ny=int(Wd/SP),int(Hd/SP)
    gy,gx=np.mgrid[0:ny,0:nx];x=(gx.ravel()+.5+r.uniform(-.45,.45,nx*ny))*Wd/nx;y=(gy.ravel()+.5+r.uniform(-.45,.45,nx*ny))*Hd/ny
    g=cv2.GaussianBlur(cv2.cvtColor(im,6).astype('f4'),(0,0),1.5*S0);a,b=cv2.Sobel(g,5,1,0),cv2.Sobel(g,5,0,1);B=lambda v:cv2.GaussianBlur(v,(0,0),4*S0)
    th=.5*np.arctan2(2*B(a*b),B(a*a)-B(b*b))+np.pi/2
    xi,yi=x.astype(int).clip(0,Wd-1),y.astype(int).clip(0,Hd-1)
    return x.astype('f4'),y.astype('f4'),th[yi,xi].astype('f4'),cv2.GaussianBlur(im,(0,0),1*S0)[yi,xi].astype('f4')
def match(ca,cb):
    # ποια πινελιά του A γίνεται ποια του B: ίδια κατάταξη φωτεινότητας/θερμότητας, άρα το χρώμα ταξιδεύει
    f=lambda c:(c@np.array([.114,.587,.299],'f4'))+.35*(c[:,2]-c[:,0])
    p=np.empty(len(ca),int);p[np.argsort(f(ca))]=np.argsort(f(cb));return p
@njit(fastmath=True,cache=True)
def splat(img,x,y,L,B,ct,st,col,al,soft):
    H,W=img.shape[:2]
    for n in range(len(x)):
        l,b,a=L[n],B[n],al[n]
        if a<.01: continue
        s=soft[n];R=l+s+1;x0,x1,y0,y1=int(max(0,x[n]-R)),int(min(W-1,x[n]+R)),int(max(0,y[n]-R)),int(min(H-1,y[n]+R));c,q=ct[n],st[n]
        for j in range(y0,y1+1):
            for i in range(x0,x1+1):
                dx,dy=i-x[n],j-y[n];u=dx*c+dy*q;v=-dx*q+dy*c
                e=1-max(0.,abs(u)/l-.55)/.45*.6
                d=max(abs(u)-l,abs(v)-b*e)
                k=.5-d/s
                if k<=0: continue
                if k>1:k=1.
                k*=a;t=v/(b+1e-3)
                sh=.86-.26*t+.16*math.sin(u*.9+n)*0.4
                hl=max(0.,1-abs(t+.45)*2.6)*34*a
                for z in range(3): img[j,i,z]+=((col[n,z]*sh+hl)-img[j,i,z])*k
def smooth(t):t=np.clip(t,0,1);return t*t*t*(t*(t*6-15)+10)
class Tr:
    def __init__(s,a,b,seed=1,mix=None):
        s.A,s.B=dabs(a,1),dabs(b,2) if b else None;n=len(s.A[0]);r=np.random.default_rng(seed);s.n=n
        s.p=match(s.A[3],s.B[3]) if b else np.arange(n)
        s.imA=relief(load(a));s.imB=relief(load(b)) if b else None
        x,y=(s.A[0]-Wd/2)/(Wd/2),(s.A[1]-Hd/2)/(Hd/2)
        s.th=np.arctan2(y,x)+r.normal(0,.28,n);s.rho=1+np.abs(r.normal(0,.34,n))*np.where(r.random(n)<.22,-.45,1);s.z=r.normal(0,.42,n).clip(-1.1,1.35)
        s.d1=(.55*r.random(n)+.45*np.hypot(x,y)/1.42);s.d2=r.random(n)
        s.rot=r.uniform(-3,3,n);s.kc=None
        if mix:
            C=np.concatenate([dabs(m,3)[3] for m in mix]);C=C[r.integers(0,len(C),n)];q=match(s.A[3],C);s.kc=C[q]
    def frame(s,t1,t2,ang,dim=1.,fall=0.):
        # t1: διάλυση 0..1, t2: χτίσιμο 0..1, ang: στροφή στροβίλου
        A=s.A;e1=smooth(t1*1.75-s.d1*.75);th=s.th+ang*(1.15-.35*(s.rho-1));port=Hd>Wd
        rx,ry=(.60*Wd,.385*Hd) if port else (.40*Wd,.60*Hd)
        wob=1+.10*np.sin(3*s.th+ang*2+s.z*2)+.05*np.sin(7*s.th-ang*3)
        X=np.cos(th)*rx*s.rho*wob;Y=np.sin(th)*ry*s.rho*wob;Z=s.z*(.8+.2*np.sin(th*2+ang))
        Y=Y+fall*Hd*(.4+s.d2)*1.2
        f=1/(1-.62*np.clip(Z,-1.4,1.3));Xr,Yr=Wd/2+X*(.82+.18*f),Hd/2+Y*(.82+.18*f)
        ar=np.arctan2(np.cos(th)*ry,-np.sin(th)*rx)+.35*np.sin(s.rot+ang*2)
        x=A[0]*(1-e1)+Xr*e1;y=A[1]*(1-e1)+Yr*e1
        b=np.sin(np.pi*e1)*.16*Wd*(1 if t2<=0 else 0);x=x+b*np.cos(s.th+1.3);y=y+b*np.sin(s.th+1.3)
        an=A[2]+(ar-A[2])*e1;sc=1+(f-1)*e1;c=A[3].copy()
        if s.kc is not None:c+=(s.kc-c)*smooth(e1*1.6-.4)[:,None]
        e=e1
        if t2>0:
            C=s.B;p=s.p;e2=smooth(t2*1.75-s.d1[::-1]*.35-s.d2*.4);x=x*(1-e2)+C[0][p]*e2;y=y*(1-e2)+C[1][p]*e2
            b=np.sin(np.pi*e2)*.12*Wd;x=x+b*np.cos(th+1.6);y=y+b*np.sin(th+1.6)
            an=an+(C[2][p]-an)*e2;sc=sc+(1-sc)*e2;k=smooth(e2*1.8-.8)[:,None];c=c*(1-k)+C[3][p]*k;e=e1*(1-e2)
        depth=(.42+.58*np.clip((s.z+1.0)/1.5,0,1));lum=(1-e)+e*depth
        boost=1+.18*e;c=c*(lum*boost*dim)[:,None]
        img=np.zeros((Hd,Wd,3),'f4');z=s.z*e;o=np.argsort(z,kind='stable') if e.max()>.01 else np.arange(s.n)
        L=3.9*S0*sc*(1+.35*e);B=1.75*S0*sc;soft=1+np.maximum(0,z-.75)*16*S0*e
        al=np.where(z>.75,.62,.96)
        splat(img,x[o].astype('f4'),y[o].astype('f4'),L[o].astype('f4'),B[o].astype('f4'),np.cos(an[o]).astype('f4'),np.sin(an[o]).astype('f4'),c[o].astype('f4'),al[o].astype('f4'),soft[o].astype('f4'))
        if t1<.14 and t2<=0:k=1-smooth(t1/.14);img=img*(1-k)+s.imA*k
        if t2>.8:k=smooth((t2-.8)/.2);img=img*(1-k)+s.imB*k
        if e1.mean()>.5:
            g=cv2.resize(img.clip(0,255),(Wd//4,Hd//4),interpolation=cv2.INTER_AREA);img+=cv2.resize(cv2.GaussianBlur(g,(0,0),9),(Wd,Hd))*.10*min(1,float(e.mean()))
        return img.clip(0,255).astype('u1')
if __name__=='__main__':
    import time
    T=Tr(436535,436524,mix=[436524,436819,45434,438821,436535]);o=[]
    for a in[(0,0,0),(.25,0,.1),(.5,0,.25),(1,0,.6),(1,0,.9),(1,.35,1.1),(1,.6,1.2),(1,1,1.3)]:
        t=time.time();o.append(T.frame(*a));print(a,round(time.time()-t,2))
    cv2.imwrite('/tmp/p.jpg',np.hstack([cv2.resize(i,None,fx=.7,fy=.7,interpolation=3) for i in o[:4]]));cv2.imwrite('/tmp/p2.jpg',np.hstack([cv2.resize(i,None,fx=.7,fy=.7,interpolation=3) for i in o[4:]]))
