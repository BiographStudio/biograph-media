# «Ζωντανός πίνακας»: μένει ακίνητος, κινείται μόνο το χωράφι / η θάλασσα / οι πινελιές. Ομαλό πεδίο μετατόπισης, βρόχος 6s χωρίς ραφή
# python3 mov.py id m|d out.mp4 [crf]   ·  python3 mov.py id m|d out.jpg (δύο ακραία καρέ + διαφορά)
import sys,subprocess,numpy as np,cv2
ID,F,OUT=sys.argv[1:4];CRF=sys.argv[4] if len(sys.argv)>4 else '22'
im=cv2.imread(f'/root/w/gz/m/{F}/{ID}-p.webp');H,W=im.shape[:2];s=min(W,H)/1080;U=W/495   # τα πολύγωνα σε πλάτος 495
yy,xx=np.mgrid[0:H,0:W].astype('f4');X,Y=xx/s,yy/s;N=150;P=2*np.pi
def poly(p,b,v=1.):
    m=np.zeros((H,W),'f4');cv2.fillPoly(m,[(np.array(p,'f4')*U).astype('i4')],v);return cv2.GaussianBlur(m,(0,0),b*U) if b else m
def noise(seed,sc):
    r=np.random.default_rng(seed).normal(0,1,(24,24)).astype('f4');n=cv2.resize(r,(W,H),interpolation=cv2.INTER_CUBIC) if not sc else cv2.resize(cv2.resize(r[:max(4,int(H/s/sc)+3),:max(4,int(W/s/sc)+3)],None,fx=8,fy=8,interpolation=cv2.INTER_CUBIC),(W,H),interpolation=cv2.INTER_CUBIC);return n
if ID=='435809':   # στάχυα: ριπές αέρα ταξιδεύουν πάνω στο χωράφι
    if F=='m':
        a=poly([(0,478),(62,428),(290,422),(306,430),(285,500),(268,582),(0,634)],5);a*=1-poly([(200,380),(250,380),(250,480),(252,640),(188,640),(205,480)],3)
        b=poly([(300,440),(495,410),(495,600),(440,620),(270,600)],10)*.4;c=poly([(28,600),(100,600),(108,690),(20,690)],8)*.55
        b*=1-poly([(260,455),(305,455),(305,510),(260,510)],4);b*=1-poly([(405,500),(450,500),(450,605),(362,605),(362,530)],5)
    else:
        a=poly([(0,137),(95,125),(210,125),(275,92),(355,95),(345,130),(300,150),(215,172),(110,172),(60,160),(0,162)],3.5);a*=1-poly([(305,60),(330,60),(335,200),(305,200)],2)
        for q in([(68,160),(118,150),(126,215),(70,215)],[(152,142),(183,142),(183,205),(152,205)]): a*=1-poly(q,3)
        b=poly([(340,125),(495,110),(495,175),(360,175)],8)*.3;c=poly([(236,172),(262,172),(266,205),(232,205)],4)*.5
    A=np.clip(a+b+c,0,1);n1,n2=noise(1,260),noise(2,120)
    ph=(X*.0115+Y*.006+n1*.7)
    def disp(t):
        g=np.sin(ph-P*t)+.45*np.sin(ph*1.9+n2*.8-P*2*t+1.);return A*6.2*s*g,A*1.6*s*np.sin(ph*1.3-P*t+.8)
    def light(t): return 1+.085*A*np.sin(ph*1.15+.6-P*t)
elif ID=='45434':  # θάλασσα: αργή φουσκοθαλασσιά, ο ουρανός και το Φούτζι ακίνητα
    if F=='m': A=poly([(-60,340),(0,300),(140,170),(200,85),(320,40),(560,50),(560,960),(-60,960)],20)
    else: A=poly([(-40,72),(60,40),(110,0),(225,0),(332,40),(338,140),(232,112),(255,150),(290,212),(370,262),(420,235),(560,205),(560,330),(-40,330)],9);A*=1-poly([(-20,0),(48,0),(48,95),(-20,95)],5);A*=1-poly([(340,195),(400,195),(395,246),(330,250)],4)
    foam=cv2.GaussianBlur((im.max(2).astype('f4')-im.min(2)<70).astype('f4'),(0,0),10*s);n1,n2=noise(3,420),noise(4,150);ph=X*.0068-Y*.0042+n1*.5;p2=X*.016+Y*.010+n2*.9
    def disp(t):
        return A*s*(11*np.cos(ph-P*t)+3.2*foam*np.sin(p2-P*2*t)),A*s*(9*np.sin(ph-P*t)+2.6*foam*np.cos(p2*1.1-P*2*t))
    light=None
else:              # Van Gogh: το πρόσωπο ακίνητο, οι πινελιές γύρω του κυλούν πάνω στη φορά τους
    g=cv2.GaussianBlur(cv2.cvtColor(im,6).astype('f4'),(0,0),2*s);gx,gy=cv2.Sobel(g,5,1,0),cv2.Sobel(g,5,0,1);B=lambda v:cv2.GaussianBlur(v,(0,0),16*s)
    th=.5*np.arctan2(2*B(gx*gy),B(gx*gx)-B(gy*gy))+np.pi/2
    if F=='m': c=(215,430);face=poly([(90,300),(150,285),(330,295),(420,330),(420,470),(330,600),(230,620),(140,580),(85,440)],20);hat=poly([(0,190),(110,60),(260,35),(420,110),(495,190),(495,300),(420,290),(330,280),(100,270),(0,260)],14)
    else: c=(265,185);face=poly([(150,120),(240,95),(360,140),(385,180),(365,240),(330,300),(200,300),(145,215)],12);hat=poly([(0,20),(200,-10),(400,-5),(495,60),(480,130),(390,160),(330,110),(140,85),(20,80)],10)
    A=np.clip(1-face*1.6,0,1)*(1-.45*np.clip(hat,0,1));dx,dy=xx-c[0]*U,yy-c[1]*U;r=np.hypot(dx,dy)+1;tx,ty=-dy/r,dx/r;ux,uy=np.cos(th),np.sin(th);k=ux*tx+uy*ty;vx,vy=B(k*ux),B(k*uy);n1=noise(5,240);ph=np.arctan2(dy,dx)*3+r/s*.006+n1*.9
    def disp(t):
        q=A*s*(8.5*np.sin(ph-P*t)+2.5*np.sin(ph*2+1-P*2*t));return vx*q,vy*q
    light=None
src=im
def frame(t):
    dx,dy=disp(t);f=cv2.remap(src,xx-dx.astype('f4'),yy-dy.astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    if light: f=np.clip(f*light(t)[...,None],0,255).astype('u1')
    return f
if OUT.endswith('.jpg'):
    a,b=frame(0),frame(.5);z=cv2.applyColorMap((np.clip(A,0,1)*255).astype('u1'),cv2.COLORMAP_VIRIDIS);z=cv2.addWeighted(z,.5,im,.5,0);k=700/H if F=='m' else 420/H;o=[cv2.resize(q,None,fx=k,fy=k,interpolation=3) for q in(a,b,z)];cv2.imwrite(OUT,np.hstack(o) if F=='m' else np.vstack(o))
else:
    lv='4.2' if F=='m' else '5.1'
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','25','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','slow','-crf',CRF,'-profile:v','high','-level',lv,'-x264-params','keyint=150','-colorspace','bt709','-color_primaries','bt709','-color_trc','iec61966-2-1','-movflags','+faststart','-an',OUT],stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(frame(i/N).tobytes())
    p.stdin.close();p.wait()
