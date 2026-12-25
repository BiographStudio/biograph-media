import cv2,numpy as np,sys
c=cv2.VideoCapture('../hands0.mp4');F=[]
for i in range(452):
    ok,f=c.read()
    F.append(f[:, 560:1180] if i%2==0 or i in(0,300) else None)
w=cv2.createHanningWindow((190,260),5)
g=lambda f:cv2.cvtColor(f,6).astype('f4')[160:420,340:530]
idx=np.arange(0,451,2);d=np.array([cv2.phaseCorrelate(g(F[0]),g(F[i]),w)[0] for i in idx])
A=1-np.cos(np.pi*idx/450)
from numpy.linalg import lstsq
def rob(y):
    m=np.ones(len(y),bool)
    for _ in range(4):
        k=np.stack([A,A**2],1);p=lstsq(k[m],y[m],rcond=None)[0];r=abs(y-k@p);m=r<max(.4,np.median(r)*3)
    return k@p
D=np.stack([rob(d[:,0]),rob(d[:,1])],1);np.save('track.npy',D);print(D[::25],abs(D-d).max(0))
w2=cv2.createHanningWindow((130,80),5)
g2=lambda f:cv2.cvtColor(f,6).astype('f4')[292:372,230:360]
d2=np.array([cv2.phaseCorrelate(g2(F[0]),g2(F[i]),w2)[0] for i in idx]);D2=np.stack([rob(d2[:,0]),rob(d2[:,1])],1);np.save('palm.npy',D2);print(D2[::25],abs(D2-d2).max(0))
r300=D2[150]
H,W=F[0].shape[:2]
for n,i in enumerate(idx):
    f=F[i].astype('f4')
    use0=abs(D2[n]).sum()<abs(D2[n]-r300).sum()
    ref,off=(F[0],D2[n]) if use0 else (F[300],D2[n]-r300)
    p=cv2.warpAffine(ref,np.float32([[1,0,off[0]],[0,1,off[1]]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=1).astype('f4')
    m=np.zeros((H,W),'f4'); x,y=D[n]
    pts=np.array([[272+x,140],[362+x,140],[357.5+x,238+y],[358.5+x,270+y],[363+x,306+y],[272+x,306+y]]);cv2.fillPoly(m,[pts.astype('i4')],1.)
    m=cv2.GaussianBlur(m,(0,0),1.6)[...,None]
    if 30<i<270 or i>330: f=f*(1-m)+p*m
    cv2.imwrite(f'clean/{n:03d}.png',f.clip(0,255).round().astype('u1'))
