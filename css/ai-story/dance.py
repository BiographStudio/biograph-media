# Χορός υφάσματος: δικός μας λύτης (PBD, numba). Στόχος = κυματιστή επιφάνεια που ακολουθεί χορογραφία, η ουρά ακολουθεί με αδράνεια
import numpy as np,sys,math
from numba import njit
from scipy.interpolate import PchipInterpolator,CubicSpline
A=np.load(sys.argv[1]);N=int(round(A['p'].shape[1]**.5));out=sys.argv[2];W=3.6
from scipy.ndimage import zoom
M=N;N=120;h=W/(N-1)
def up(q): return np.stack([zoom(q[:,c].reshape(M,M),N/M,order=3,grid_mode=False).ravel() for c in range(3)],1)
x=up(A['p'][-1].astype(np.float64))
np.savez(out.replace('.npz','_A.npz'),p=np.array([up(q) for q in A['p']],np.float32),f=(lambda i:np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4))(np.arange(N*N).reshape(N,N)))
g=np.linspace(-W/2,W/2,N);U,V=[a.ravel() for a in np.meshgrid(g,g)]
# καρέ, κέντρο (x,y,z), στροφές (rx,ry,rz), πλάτος κύματος, δύναμη
K=[(0,(.0,.1,.03),(0,0,.35),0,0),
(10,(-.1,.2,.5),(.25,.15,.32),.18,.5),(20,(.1,-.3,2.0),(.6,-.25,.2),.3,1),
(30,(0,.5,3.0),(.18,.1,.1),.26,1),(40,(.1,.5,3.02),(.12,-.12,0),.26,1),      # πάνω, κείμενο 1
(49,(.2,-3.6,1.6),(1.15,.2,-.3),.2,1.2),                                      # πέρασμα μπροστά στον φακό
(59,(0,-.6,.1),(-.05,.05,-.25),.15,1),(69,(-.1,-.7,.08),(.03,-.06,-.2),.14,1),   # κάτω, κείμενο 2
(78,(-.25,-3.4,1.4),(1.2,-.5,.35),.24,1.2),
(88,(0,.5,3.02),(.1,-.14,.3),.28,1),(98,(-.1,.5,3.0),(.18,.1,.15),.28,1),    # πάνω, κείμενο 3
(107,(.35,-3.7,1.7),(1.0,.75,-.2),.22,1.2),
(117,(.1,-.7,.08),(.03,-.05,-.4),.15,1),(127,(0,-.6,.1),(-.04,.05,-.3),.14,1),    # κάτω, κείμενο 4
(136,(0,-3.5,1.5),(1.3,0,.6),.26,1.2),
(146,(0,.5,3.0),(.16,.1,.4),.26,1),(156,(0,.5,3.03),(.1,-.1,.3),.26,1),      # πάνω, κείμενο 5
(165,(-.3,-3.6,1.6),(1.1,-.65,.1),.24,1.2),
(175,(0,-.6,.1),(0,.05,-.1),.15,1),(185,(0,-.7,.08),(.03,-.05,0),.14,1),         # κάτω, κείμενο 6
(196,(0,-2.6,2.0),(1.0,.1,.2),.28,1.2),(208,(0,0,4.6),(.3,0,.1),.2,1.3)]     # φεύγει ψηλά
t=np.array([k[0] for k in K],float);D=np.array([[*k[1],*k[2],k[3],k[4]] for k in K]);I=PchipInterpolator(t,D)
F=int(t[-1])
@njit(cache=True,fastmath=True)
def solve(x,p,N,h,it):
    for _ in range(it):
        for (di,dj,L,k) in ((0,1,h,1.),(1,0,h,1.),(1,1,h*1.41421356,.55),(1,-1,h*1.41421356,.55),(0,2,2*h,.3),(2,0,2*h,.3),(0,6,6*h,.16),(6,0,6*h,.16)):
            for i in range(N-di):
                for j in range(max(0,-dj),N-max(0,dj)):
                    a=i*N+j;b=(i+di)*N+j+dj
                    dx=p[b,0]-p[a,0];dy=p[b,1]-p[a,1];dz=p[b,2]-p[a,2];d=math.sqrt(dx*dx+dy*dy+dz*dz)+1e-9
                    s=.5*k*(d-L)/d
                    if di+abs(dj)>2 and d>L*1.0: s*=2.
                    p[a,0]+=dx*s;p[a,1]+=dy*s;p[a,2]+=dz*s;p[b,0]-=dx*s;p[b,1]-=dy*s;p[b,2]-=dz*s
        for a in range(N*N):
            if p[a,2]<.022:p[a,2]=.022
def rot(rx,ry,rz):
    cx,sx,cy,sy,cz,sz=math.cos(rx),math.sin(rx),math.cos(ry),math.sin(ry),math.cos(rz),math.sin(rz)
    return np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])@np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])
sub=8;dt=1/(24*sub);v=np.zeros_like(x);P=[]
# η μπροστινή άκρη (V<0) τραβά, η πίσω ακολουθεί
lead=.25+.75*np.clip(1-(V+W/2)/W,0,1)**1.4
for f in range(F):
    for s_ in range(sub):
        T=f+s_/sub;c=I(T);amp,k=c[6],c[7];w=T/24*2*math.pi
        ph=2*math.pi*(V/2.6+.18*U)-w*.55;ph2=2*math.pi*(U/2.1-.25*V)+w*.38;ph3=2*math.pi*(V/1.15+U/1.7)-w*.8
        z=amp*(np.sin(ph)+.6*np.sin(ph2)+.18*np.sin(ph3))
        loc=np.stack([U*.97,V*.95,z],1)@rot(*c[3:6]).T+c[:3]
        grow=np.clip((T-(V+W/2)/W*9)/10,0,1) if T<22 else 1.   # ξεκολλά από την άκρη
        acc=(loc-x)*(150*k*lead*grow)[:,None] if np.ndim(grow) else (loc-x)*(150*k*lead)[:,None]
        acc=np.clip(acc,-140,140);acc[:,2]-=2.2 if T>22 else 5
        v=(v+acc*dt)*math.exp(-9.5*dt)
        p=x+v*dt;solve(x,p,N,h,9);v=(p-x)/dt;x=p
    P.append(x.astype(np.float32).copy())
P=np.array(P)
from scipy.ndimage import gaussian_filter
G=P.reshape(F,N,N,3)
R=np.pad(G,((0,0),(8,8),(8,8),(0,0)),mode='reflect',reflect_type='odd')
R=gaussian_filter(R,(.7,1.6,1.6,0))[:,8:-8,8:-8];R[...,2]=np.maximum(R[...,2],.02);P=R.reshape(F,-1,3).astype(np.float32);np.savez(out,p=P,f=np.load(out.replace('.npz','_A.npz'))['f'],k=t);print('ok',P.shape,P[-1].min(0),P[-1].max(0), 'μέγιστη ταχύτητα/καρέ',np.abs(np.diff(P,axis=0)).max())
