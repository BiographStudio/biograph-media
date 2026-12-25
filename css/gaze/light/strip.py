# λωρίδα πινάκων για το wordmark: οι πίνακες διαδέχονται ο ένας τον άλλον, χωρίς ραφή
import cv2,numpy as np
H=180;P=[('45434',.62,.5),('436532',.30,.0),('435809',.62,.0),('435868',.6,.0),('435844',.45,.0)];w=1000;ov=260;T=[]
for i,y,_ in P:
    im=cv2.imread(f'/root/w/gz/m/d/{i}-p.webp').astype('f4');h0,w0=im.shape[:2];k=w/ w0*1.0;im=cv2.resize(im,(w,int(h0*k)),interpolation=3);a=int((im.shape[0]-H)*y);im=im[a:a+H]
    g=im.mean(2,keepdims=True);im=g+(im-g)*1.25;l=im.mean(2);lo,hi=np.percentile(l,3),np.percentile(l,97);t=np.clip((l-lo)/(hi-lo),0,1);nl=105+t*135;im=im*(nl/(l+1))[...,None];T.append(np.clip(im,0,255))   # αρκετά φωτεινό ώστε να διαβάζονται τα γράμματα
st=w-ov;L=st*len(P);out=np.zeros((H,L,3),'f4');u=np.linspace(0,1,ov)[None,:,None];u=u*u*(3-2*u)
for n,im in enumerate(T):
    W=np.ones((1,w,1),'f4');W[:,:ov]=u;W[:,-ov:]=1-u;ix=(np.arange(w)+n*st)%L;out[:,ix]+=im*W
cv2.imwrite('strip.png',out.clip(0,255).astype('u1'));cv2.imwrite('strip.webp',out.clip(0,255).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,82]);print(out.shape)
