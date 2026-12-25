import cv2,numpy as np
for i in (435809,435868,1,435844,45434,547951):
    a=cv2.imread(f'm/m/{i}-i.webp',-1).astype('f4');a=a[...,:3]*(a[...,3:]/255);n=a.shape[0];o=600
    y,x=np.mgrid[0:o,0:o].astype('f4');x=(x-o/2)/(o/2);y=(y-o/2)/(o/2);r=np.hypot(x,y);t=np.arctan2(y,x)
    h=.425;p=.36;R=np.where(r>p,h+(r-p)*.42,r*h/p)*n/2
    im=cv2.remap(a,(n/2+R*np.cos(t)).astype('f4'),(n/2+R*np.sin(t)).astype('f4'),cv2.INTER_AREA)
    m=im.max(2);k=1.0
    im=im*(1.25 if i!=1 else 1.7)*(1-.35*np.clip((r-.75)/.35,0,1))[...,None]
    c=np.exp(-(((x+.13)/.05)**2+((y+.17)/.05)**2)**1.5);im+=c[...,None]*235   # ανταύγεια
    cv2.imwrite(f'm/e/{i}.webp',im.clip(0,255).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,78])
