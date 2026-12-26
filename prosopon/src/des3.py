# Οθόνη 1: η έρημος στα φυσικά της χρώματα, με λίγη ζωντάνια (αντίθεση + ήπιο χρώμα)
import cv2,numpy as np,subprocess,sys
from numpy.polynomial import polynomial as P
c=cv2.VideoCapture('/tmp/g/5973746.mp4');n0=int(c.get(7))-112;c.set(1,112);B=np.load('desB.npy').astype(float);n=len(B);t=np.linspace(0,1,n)
fit=lambda v,d=3:P.polyval(t,P.polyfit(t,v,d))
bot=fit(B[:,1]+B[:,3]);top=fit(B[:,1]);cx=fit(B[:,0]+B[:,2]/2,2);h=bot-top
v=np.arange(256)/255.;cur=v+.20*(v*v*(3-2*v)-v)*1.6;cur=np.clip(cur*1.10-.012,0,1);LUT=(cur*255).astype('u1')
yy=np.linspace(0,1,1080,dtype=np.float32)[:,None];SH=((1+0*yy)*256).astype('u2')[...,None]
def frame(f,i,vib=1.42):
    H=h[i]/.80;W=H*16/9;y0=max(0,min(top[i]-.115*H,2160-H));x0=min(max(cx[i]-W*.5,0),3840-W);s=1080/H
    a=cv2.warpAffine(f,np.float64([[s,0,-x0*s],[0,s,-y0*s]]),(1920,1080),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    a=cv2.LUT(a,LUT);g=cv2.cvtColor(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR);a=cv2.addWeighted(a,vib,g,1-vib,0)
    return ((a.astype('u2')*SH)>>8).astype('u1')
if len(sys.argv)>1:
    o=[]
    for i in(0,45,95):
        c.set(1,112+i);o.append(cv2.resize(frame(c.read()[1],i),(960,540),interpolation=3))
    cv2.imwrite('des3.jpg',np.vstack(o));sys.exit()
X=14;N=n-X;p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 20 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset medium -crf 19 -maxrate 12M -bufsize 18M -profile:v high -level 4.1 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart /tmp/w/s1n.mp4'.split(),stdin=subprocess.PIPE)
hd=[]
for i in range(n):
    f=frame(c.read()[1],i)
    if i<X:hd.append(f);continue
    j=i-X
    if j>=N-X:k=(j-(N-X)+1)/(X+1);f=cv2.addWeighted(f,1-k,hd[j-(N-X)],k,0)
    p.stdin.write(f.tobytes())
p.stdin.close();p.wait()
