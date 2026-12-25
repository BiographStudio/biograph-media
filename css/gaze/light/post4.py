# φως σε μαύρο: λάμψη γύρω από τη γραμμή, χρώμα καρέκλας ανέγγιχτο. post4.py in.png out.png
import cv2,sys,numpy as np
a=cv2.imread(sys.argv[1]).astype('f4')/255;h,w=a.shape[:2];k=min(w,h)/1080
sat=a.max(2)-a.min(2);line=np.clip(a.min(2)-.45,0,1)/.55*np.clip(1-sat*2.2,0,1);q=cv2.resize(line,(w//4,h//4),interpolation=cv2.INTER_AREA)
o=a.copy()
for s,m in((4,.50),(13,.42),(42,.40),(130,.42)): o+=cv2.resize(cv2.GaussianBlur(q,(0,0),s*k/4),(w,h))[...,None]*m*np.array([.70,.88,1.05],'f4')
cv2.imwrite(sys.argv[2],((1-np.exp(-o*1.9))/(1-np.exp(-1.9))*255).clip(0,255).astype('u1'))
