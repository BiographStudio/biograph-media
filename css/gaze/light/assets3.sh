# assets3.sh m|d : εικόνες και βίντεο του The Eye από τα τελικά renders
k=$1; [ $k = m ] && A=".64 .77" && export PW=1080 PH=1920 IS=1700 EX=1.2 || { A=".655 .79"; export PW=2400 PH=1350 IS=1900; }
python3 wave2.py K-eye-$k.png k-eye-$k.png.json $A ${k}p.png
python3 - $k <<'P'
import cv2,sys,numpy as np
k=sys.argv[1];a=cv2.imread(f'K-eye-{k}-r.png');H=a.shape[0];r=np.linspace(0,1,H);r=1-.82*np.clip((r-.795)/.075,0,1);cv2.imwrite(f'/root/w/gz/m/{k}/1-r.webp',(a*r[:,None,None]*.94).astype('u1'),[64,82])
P
(cd ..; python3 gen3.py /tmp/h1$k 1; cp /tmp/h1$k/1-{p,i}.webp ../gz/m/$k/)&
python3 wave2.py K-eye-$k.png k-eye-$k.png.json $A ../mov/o/1-$k.mp4 21; cp ../mov/o/1-$k.mp4 ~/w/gz/m/v/; wait
