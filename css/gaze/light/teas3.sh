cd /root/w/art/light; k=$1; cp k-web-$k.png.json w$k.png.json
python3 - $k <<'P'
import cv2,sys,numpy as np
k=sys.argv[1]
for s,d,g in(('','web',1),('-r','room',.94)):
    a=cv2.imread(f'K-web-{k}{s}.png');r=np.linspace(0,1,a.shape[0]);r=1-.94*np.clip((r-.80)/.07,0,1);cv2.imwrite(f'/root/w/gz/m/{k}/{d}.webp',(a*r[:,None,None]*g).astype('u1'),[64,82])
P
