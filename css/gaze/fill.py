# Γεμίσματα του σήματος και του wordmark στο φινάλε: το τόξο κάθε ίριδας που φαίνεται, ξετυλιγμένο. python3 fill.py <φάκελος gaze> <έξοδος>
import cv2,numpy as np,sys,json
G,O=sys.argv[1:3];ids=[436532,45434,435844,435809,435868,8987];ang={};angd={}
want={45434:(200,240),435844:(345,15),435868:(195,235)}
for i in ids:
  for k_ in 'dm':
    im=cv2.imread(f'{G}/{k_}/{i}-i.webp',cv2.IMREAD_UNCHANGED)[...,:3].astype('f4')/255;c=im.shape[0]/2
    def un(a0,half,w,h,r0,r1):
        t=np.deg2rad(np.linspace(a0-half,a0+half,w));r=np.linspace(r1,r0,h)*c;R,T=np.meshgrid(r,t,indexing='ij')
        return cv2.remap(im,(c+R*np.sin(T)).astype('f4'),(c-R*np.cos(T)).astype('f4'),cv2.INTER_CUBIC).clip(0,1)
    b=un(180,180,720,60,.40,.56);hsv=cv2.cvtColor(b,cv2.COLOR_BGR2HSV);sc=hsv[...,1]*np.sqrt(hsv[...,2])
    if i in want:
        l,h=want[i];hu=hsv[...,0];sc=sc*(((hu>=l)&(hu<=h)) if l<h else ((hu>=l)|(hu<=h)))
    s=sc.mean(0);k=np.ones(130);v=np.convolve(np.tile(s,3),k,'same')[720:1440];a=int(v.argmax()/2);(ang if k_=='m' else angd)[i]=(-a)%360
    f=un(a,36,1100,260,.395,.56);h=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
    # τα γράμματα είναι λεπτά: ίδιες αποχρώσεις, περισσότερο φως
    h[...,2]=np.clip(.42+.62*(h[...,2]/np.percentile(h[...,2],92)),0,1);h[...,1]=np.clip(h[...,1]*1.12,0,1)
    f=cv2.cvtColor(h,cv2.COLOR_HSV2BGR);cv2.imwrite(f'{O}/f-{i}.webp',(f*255).clip(0,255).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,80])
print(json.dumps(ang),json.dumps(angd))
