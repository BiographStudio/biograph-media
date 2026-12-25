# Το δεξί μάτι του Van Gogh: r = ίριδα που γυρίζει (οι πινελιές του πίνακα σε κύκλο, με ελαφρύ στρόβιλο), s = ό,τι μένει ακίνητο από πάνω (κόρη, λάμψη, βλέφαρο). python3 eye.py <φάκελος gaze>
import cv2,numpy as np,sys
G=sys.argv[1];im=cv2.imread(f'{G}/d/436532-e.webp').astype('f4');U=3;cx,cy,R=1001.6,578.4,122.;N=int(R*1.25)*2*U
yy,xx=np.mgrid[0:N,0:N].astype('f4');dx,dy=(xx-N/2+.5)/U,(yy-N/2+.5)/U;r=np.hypot(dx,dy);t=np.arctan2(dy,dx)
gb=lambda a,s:cv2.GaussianBlur(a.astype('f4'),(0,0),s*U);sm=lambda x:np.clip(x,0,1)**2*(3-2*np.clip(x,0,1))
flat=cv2.remap(im,cx+dx,cy+dy,cv2.INTER_CUBIC)
# οι πινελιές γύρω από την κόρη (εκεί είναι και ο άξονας), από το καθαρό κάτω τόξο, καθρεφτισμένο ώστε να κλείνει χωρίς ραφή. Στρόγγυλη μάσκα ίριδας στο CSS
PX,PY=-21,-27;RO=R+34;px,py=dx*RO/(N/2/U),dy*RO/(N/2/U);r2=np.hypot(px,py);t2=np.arctan2(py,px)
f=np.clip((r2-40)/(RO-40),0,1);tw=t2+.6*(1-f);u=np.abs(((tw/np.pi)%1)*2-1);src=np.deg2rad(-8)+np.deg2rad(178)*u
b_=PX*np.cos(src)+PY*np.sin(src);edge=-b_+np.sqrt(b_**2-(PX**2+PY**2)+(R*.93)**2);rr=50+(edge-50)*f
ring=cv2.remap(im,(cx+PX+rr*np.cos(src)).astype('f4'),(cy+PY+rr*np.sin(src)).astype('f4'),cv2.INTER_CUBIC)
ring=ring+.45*(ring-gb(ring,1.6));cv2.imwrite(f'{G}/k/eye-r.webp',cv2.resize(ring.clip(0,255),(720,720),interpolation=cv2.INTER_AREA).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,82])
# ακίνητο: κόρη + λάμψη (έλλειψη), πάνω βλέφαρο
ex,ey,ea,eb=-22,-30,47,56;pu=1-sm((np.hypot((dx-ex)/ea,(dy-ey)/eb)-.86)/.22)
lid=1-sm((dy-(-88+.0042*(dx+10)**2))/14);lid*=1-sm((r-R*1.02)/(R*.16))
A=np.maximum(pu,lid);cv2.imwrite(f'{G}/k/eye-s.webp',np.dstack([flat.clip(0,255),A*255]).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,88])
if len(sys.argv)>2:
    o=[flat]
    H=N/2/U;k=RO/H
    for d in(0,45,90,150):
        M=cv2.getRotationMatrix2D((N/2,N/2),-d,k);M[:,2]+=[PX*U,PY*U];q=cv2.warpAffine(ring,M,(N,N));a=(1-sm((r-R*.88)/(R*.14)))[...,None];z=flat*(1-a)+q*a;o.append(z*(1-A[...,None])+flat*A[...,None])
    cv2.imwrite(sys.argv[2],cv2.resize(np.hstack(o),None,fx=.45,fy=.45,interpolation=3).clip(0,255))
