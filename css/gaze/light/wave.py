# «The Eye»: ένα αργό κύμα φωτός ταξιδεύει πάνω στη γραμμή, η γραμμή ανασαίνει 2–3px, το νερό ρυτιδώνει. Βρόχος 6s χωρίς ραφή
# python3 wave.py post.png path.json water(0-1) mirror(0-1) out.mp4|out.jpg|out.png [crf]
import sys,json,subprocess,cv2,numpy as np
SRC,PJ,WA,MI,OUT=sys.argv[1:6];CRF=sys.argv[6] if len(sys.argv)>6 else '21';WA=float(WA);MI=float(MI)
im=cv2.imread(SRC);H,W=im.shape[:2]
r=np.linspace(0,1,H);r=1-.86*np.clip((r-.77)/.05,0,1) if H>W else 1-.72*np.clip((r-.80)/.10,0,1)**1.5   # το νερό σβήνει κάτω, για να διαβάζεται η λεζάντα
im=cv2.multiply(im,np.dstack([np.repeat(r[:,None],W,1).astype('f4')]*3),dtype=cv2.CV_8U);s=min(W,H)/1080;Q=4;w,h=W//Q,H//Q;N=150;T=2*np.pi
p=np.array(json.load(open(PJ)),'f4');d=np.r_[0,np.cumsum(np.hypot(*(np.diff(p,axis=0)*[W,H]).T))];u=np.linspace(0,1,900);x=np.interp(u*d[-1],d,p[:,0])*w;y=np.interp(u*d[-1],d,p[:,1])*h
blur=lambda a,r:cv2.GaussianBlur(a,(0,0),r*s/Q)
def splat(v):
    a=np.zeros((h,w),'f4')
    for yy in(y,2*MI*h-y):
        i=(x>=0)&(x<w-1)&(yy>=0)&(yy<h-1);np.add.at(a,(yy[i].astype(int),x[i].astype(int)),v[i])
    return a
den=blur(splat(np.ones(900)),46)+1e-4
def pulse(t): # δύο πλατιές κορυφές, η μία πιο απαλή
    c=.5+.5*np.cos(T*(u*2-t));e=.5+.5*np.cos(T*(u*3-t*1+.3));return c**2.2*.8+e**3*.2
small=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA).max(2).astype('f4')/255;lines=np.clip(small-.62,0,1)/.38;soft=1/(1+4.5*blur(lines,70))
yy,xx=np.mgrid[0:H,0:W].astype('f4');X,Y=xx/s,yy/s;sea=1/(1+np.exp(-(Y-WA*H/s-10).clip(-300,300)/5));dep=np.clip((yy/H-WA)/(1-WA),0,1);wall=1-np.clip((Y-(WA*H/s-60))/50,0,1)
px,py=X*.0052+Y*.0031,Y*.0047-X*.0022;wy=Y*(.095-.045*dep)
qx=xx[::Q,::Q][:h,:w]
def frame(t):
    dx=wall*2.6*np.sin(px-T*t)+sea*(1.0+3.4*dep)*(np.sin(wy-T*2*t)+.5*np.sin(wy*1.7+X*.004-T*3*t+1));dy=wall*2.8*np.sin(py+1.1-T*t)+sea*1.2*np.sin(wy*.8-T*2*t+.6)
    f=cv2.remap(im,xx-dx*s,yy-dy*s,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)
    v=pulse(t);k=np.clip(blur(splat(v),46)/den,0,1)            # πόσο φως έχει εδώ η γραμμή
    m=np.clip(den/den.max()*30,0,1);k=k*m+.42*(1-m)
    g=lines*k;g=blur(g,16)*.30+blur(g,60)*.42;g*=soft*1.5   # το φως απλώνεται στον τοίχο
    gain=cv2.resize(np.clip(.90+.14*k,0,1.02),(W,H),interpolation=cv2.INTER_LINEAR);add=cv2.resize(g*255*.55,(W,H),interpolation=cv2.INTER_LINEAR)
    a=cv2.multiply(f,cv2.merge([gain]*3),dtype=cv2.CV_8U);b=cv2.merge([add*.86,add*.95,add*1.03]);return cv2.add(a,b,dtype=cv2.CV_8U)
if __name__=='__main__':
    if OUT.endswith('png'): cv2.imwrite(OUT,frame(0))
    elif OUT.endswith('jpg'): cv2.imwrite(OUT,np.hstack([cv2.resize(frame(t),None,fx=720/H,fy=720/H,interpolation=3) for t in(0,.25,.5,.75)[:4 if H>W else 2]]))
    else:
        lv='4.2' if H>W else '5.1'
        pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','25','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p']+['-c:v','libx264','-preset','slow','-crf',CRF,'-profile:v','high','-level',lv,'-x264-params','keyint=150','-colorspace','bt709','-color_primaries','bt709','-color_trc','iec61966-2-1','-movflags','+faststart','-an']+[OUT],stdin=subprocess.PIPE)
        for i in range(N): pr.stdin.write(frame(i/N).tobytes())
        pr.stdin.close();pr.wait()
