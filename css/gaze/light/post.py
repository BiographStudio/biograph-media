import cv2,sys,numpy as np
a=cv2.imread(sys.argv[1]).astype('f4')/255;h,w=a.shape[:2];k=min(w,h)/1080
g=np.clip(a-.55,0,1)/.45
o=a.copy()
for s,m in((3,.35),(11,.30),(38,.26),(120,.20)): o+=cv2.GaussianBlur(g,(0,0),s*k)*m*(np.array([.86,.95,1.06],'f4') if s>8 else 1)
o=o-np.maximum(o-.9,0)*.4
r=np.random.default_rng(1).normal(0,1,(h,w)).astype('f4');r=cv2.GaussianBlur(r,(0,0),.8);l=o.mean(2);o+=(r*.030*np.clip(1.2-l,0.2,1)*(.4+l**.5))[...,None]
yy,xx=np.mgrid[0:h,0:w];q=np.hypot((xx-w/2)/w*1.25,(yy-h*.45)/h*1.25);o*=(1-.55*np.clip((q-.35)/.45,0,1)**1.4)[...,None]
# ενιαίος θερμός τόνος σαν τυπωμένη φωτογραφία
l=o@np.array([.2,.5,.3],'f4');o=.12*o+.88*np.dstack([l*.885+.0*l,l*.965,l*1.045]);w_=np.clip((l-.72)/.28,0,1)[...,None];o=o*(1-w_)+np.dstack([l*.965,l*.995,l*1.01])*w_
cv2.imwrite(sys.argv[2],(o.clip(0,1)*255).astype('u1'))
