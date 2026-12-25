# «Μελάνι από φως»: ζωγραφική με φως σε καθαρό μαύρο, μεταβλητό πάχος, λεπτές δεύτερες γραμμές, λάμψη. Ίδια γραφή με το The Eye
import json,cv2,numpy as np
def smooth(P,step=.35):
    P=np.array(P,float);n=len(P);o=[]
    for i in range(n-1):
        p0,p1,p2,p3=P[max(i-1,0)],P[i],P[i+1],P[min(i+2,n-1)];m=max(3,int(np.hypot(*(p2-p1))/step))
        for f in np.linspace(0,1,m,endpoint=False): o.append(.5*((2*p1)+(-p0+p2)*f+(2*p0-5*p1+4*p2-p3)*f*f+(-p0+3*p1-3*p2+p3)*f**3))
    return np.array(o+[P[-1]])
def wob(r,N,f): f=max(2,min(f,N//3));k=np.hanning(2*f+1);k/=k.sum();v=np.convolve(np.pad(r.normal(0,1,N),f,'edge'),k,'valid')[:N];return v/(v.std()+1e-6)
def draw(strokes,W,H,w,ghost=3.2,seed=1,glow=1.):
    """strokes σε px, w = πάχος γραμμής σε px"""
    r=np.random.default_rng(seed);SS=2;L=np.zeros((H*SS,W*SS),'f4')
    def line(C,wd,b):
        t=np.zeros_like(L)
        for (a,c,e) in zip(C[:-1],C[1:],wd): cv2.line(t,tuple(int(v*SS*16) for v in a),tuple(int(v*SS*16) for v in c),float(b),max(1,int(round(e*SS))),cv2.LINE_AA,4)
        np.maximum(L,t,out=L)
    for C in strokes:
        N=len(C)
        for g,(a,b) in enumerate(((1.,.62),(1.6,.40),(2.2,.24))):
            D=C+np.stack([wob(r,N,60),wob(r,N,60)],1)*ghost*a*.62;line(D,np.full(N,w*.26),b)
        ends=np.minimum(1,np.minimum(np.arange(N),np.arange(N)[::-1])/(N*.04+1)+.35);line(C,w*np.clip(1+.24*wob(r,N,28),.5,1.6)*ends,1.)
    a=cv2.resize(L,(W,H),interpolation=cv2.INTER_AREA);o=np.dstack([a*.955,a*.99,a])
    for s,m in((w*.55,.50),(w*1.7,.42),(w*5,.36),(w*14,.34)): o+=cv2.GaussianBlur(a,(0,0),s)[...,None]*m*glow*np.array([.70,.88,1.05],'f4')
    return ((1-np.exp(-o*2.1))/(1-np.exp(-2.1))*255).clip(0,255).astype('u1')
