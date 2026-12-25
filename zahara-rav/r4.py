import sys,numpy as np,cv2
from lib import *
from PIL import Image,ImageDraw,ImageFont
mode,which=sys.argv[1:3]; test=len(sys.argv)>3; DT=which=='d'
NA,NB,XF=672,354,40   # 50fps: A στα δικά του καρέ, B κάθε καρέ δύο φορές
def a(i): return np.array(A[i%NA])
def b(i): return np.array(B[(i%NB)//2])
def bD(i): return np.array(B[int(i*354/672)%177])   # B δύο φορές μέσα στη διάρκεια του A
rs=lambda im,w,h:im if im.shape[1]==w and im.shape[0]==h else cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA)
def word(w,wt,tr):
    sz=900; f=ImageFont.truetype('it.ttf',sz); f.set_variation_by_axes([wt]); im=Image.new('L',(sz*4,sz*2)); d=ImageDraw.Draw(im); x=200
    for ch in 'Reels': d.text((x,150),ch,font=f,fill=255); x+=f.getlength(ch)-sz*tr
    im=im.crop(im.getbbox()); return np.asarray(im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)).astype(np.float32)/255
WT={'paper':(500,.030),'flute':(600,.024),'spine':(500,.030)}[mode]
N=NA if DT else NA+NB
# ── διάταξη: rects των reels, θέση μάσκας ──
if mode!='spine':
    if DT: W,H,rw,mx,my,gap=1920,0,960,0,0,45
    else: W,H,rw,mx,my,gap=1080,0,1080,0,0,30
    rh=round(rw*16/9); ww=rw*(2 if DT else 1); wm=word(ww,*WT); wx,wy=mx,my+rh+gap; H=(wy+wm.shape[0]+3)//2*2
    RX=[(mx,my),(mx+rw,my)] if DT else [(mx,my)]
else:
    if DT: W,H,rw,my,gap=2048,1344,720,32,36
    else: W,H,rw,my,gap=1024,1344,704,24,28
    rh=round(rw*16/9)
    L=rh if DT else round(rh*.6)
    wm=np.rot90(word(L,*WT),1).copy(); 
    if DT:
        x0=(W-(2*rw+2*gap+wm.shape[1]))//2; RX=[(x0,my),(x0+rw+2*gap+wm.shape[1],my)]; wx,wy=x0+rw+gap,my
    else: RX=[(0,my)]; wx,wy=rw+gap,my+rh-L
M=np.zeros((H,W),np.float32); h0,w0=wm.shape; M[wy:wy+h0,wx:wx+w0]=wm
pad=70; y0,y1,x0_,x1=max(0,wy-gap+2) if mode!='spine' else max(0,wy-pad),min(H,wy+h0+pad),max(0,wx-(pad if mode!='spine' else gap-2)),min(W,wx+w0+(pad if not(DT and mode=='spine') else gap-2))
m=M[y0:y1,x0_:x1]; hh,ww_=m.shape; oy,ox=wy-y0,wx-x0_
def sh(img,dx,dy): return cv2.warpAffine(img,np.float32([[1,0,dx],[0,1,dy]]),(img.shape[1],img.shape[0]))
YY,XX=np.mgrid[0:hh,0:ww_].astype(np.float32)
S=1.987 if DT else 1.134
def cont(ims):
    """η εικόνα του reel συνεχίζει πέρα από την άκρη του, στο κουτί της λέξης"""
    if mode=='spine':
        def side(im,left):  # από την πλευρική άκρη, γύρισμα προς τα μέσα
            g=rs(im,rw,rh); g=g[wy-my:wy-my+h0]; s=g[:,::-1][:,:w0] if left else g[:,::-1][:,rw-w0:]
            return s
        f=side(ims[0],True).astype(np.float32)
        if len(ims)>1:
            r=side(ims[1],False).astype(np.float32); e=np.clip((np.arange(w0)/w0-.2)/.6,0,1); e=(e*e*(3-2*e))[None,:,None]; f=f*(1-e)+r*e
    else:
        row=np.hstack([rs(i,rw,rh) for i in ims]); f=row[rh-int(h0*1.0):][::-1].astype(np.float32); f=cv2.resize(f,(w0,h0))
        if len(ims)>1:
            e=np.clip((np.arange(w0)/w0-.40)/.2,0,1);e=(e*e*(3-2*e))[None,:,None]
            l=np.hstack([f[:,:w0//2],f[:,:w0//2][:,::-1]]); r=np.hstack([f[:,w0//2:][:,::-1],f[:,w0//2:]]); f=l*(1-e)+r*e
    f=cv2.GaussianBlur(f,(0,0),{'paper':20,'flute':4,'spine':13 if DT else 7}[mode]*S)
    L0=f.mean(2); lum=cv2.resize(cv2.GaussianBlur(cv2.resize(L0,None,fx=1/8,fy=1/8,interpolation=cv2.INTER_AREA),(0,0),60*S/8),(L0.shape[1],L0.shape[0]),interpolation=cv2.INTER_LINEAR); f*=np.minimum(1,CAP/np.maximum(lum,1))[...,None]
    return cv2.copyMakeBorder(f,oy,hh-oy-h0,ox,ww_-ox-w0,cv2.BORDER_REFLECT_101 if min(h0,w0)>pad+5 else cv2.BORDER_REPLICATE)
CAP={'paper':168,'flute':172,'spine':118}[mode]
mb=(m>.5).astype(np.uint8)
if mode=='paper':
    k=S*1.0
    ins=cv2.GaussianBlur(1-m,(0,0),9*k); sh1=sh(1-m,7*k,10*k); sh1=np.where(sh1==0,sh1,sh1); sh1=cv2.GaussianBlur(sh1,(0,0),8*k); sh2=cv2.GaussianBlur(sh(1-m,3*k,4*k),(0,0),2.2*k)
    dark=(1-.58*np.clip(sh1,0,1))*(1-.34*np.clip(sh2,0,1))
    dark=dark[...,None]
    wall=np.clip(m-sh(m,-1.6*k,-2.2*k),0,1); wall=cv2.GaussianBlur(wall,(0,0),.7)[...,None]
    wc=np.float32([246,246,246])
    rim=np.clip(sh(m,1.6*k,2.0*k)-m,0,1); rim=cv2.GaussianBlur(rim,(0,0),1.0)[...,None]*.0   # λεπτό χείλος στο χαρτί
elif mode=='flute':
    p=(27 if DT else 16); c0=(np.floor((XX-ox)/p)+.5)*p+ox; u=(XX-c0+.5)/(p/2)
    FX=(c0+np.sign(u)*np.abs(u)**1.2*p*4.2).astype(np.float32)
    FS=(.66+.34*np.sqrt(np.clip(1-u*u,0,1)))[...,None]; FH=(np.exp(-((u+.35)/.22)**2)*.30)[...,None]
elif mode=='spine': pass
def lettering(ims,i):
    f=cont(ims); bg=np.full((hh,ww_,3),255,np.float32); mm=m[...,None]
    if mode=='paper':
        # Λάκα: λωρίδα φωτός που περνά απαλά μέσα από τα γράμματα
        per=N/ (N//100); u=(i%per)/25; x=-.35+u/1.9*1.7
        z=(XX/ww_)+(YY/hh)*.16; g=np.exp(-((z-x)/.085)**2)[...,None]*.42
        c=f*dark; c=c+(255-c)*g*.8
        c=c*(1-wall)+wc*wall*(.90+.10*(f/255))
        o=bg*(1-rim); return o*(1-mm)+c*mm
    if mode=='flute':
        c=cv2.remap(f,FX,YY,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)*FS
        c=c+(255-c)*FH*(.35+.65*c.mean(2,keepdims=True)/255)
        return bg*(1-mm)+c*mm
    return bg*(1-mm)+f*mm
def compose(ims,i):
    o=np.full((H,W,3),255,np.uint8)
    L_=np.clip(lettering(ims,i)+.5,0,255).astype(np.uint8); o[y0:y1,x0_:x1]=L_
    for (x,y),im in zip(RX,ims): o[y:y+rh,x:x+rw]=rs(im,rw,rh)
    return o
def frame(i):
    if DT: return compose([a(i),bD(i)],i)
    if i<XF: im=cv2.addWeighted(a(i),ease((i+1)/XF),b(NB-1),1-ease((i+1)/XF),0)
    elif i<NA: im=a(i)
    else:
        j=i-NA; e=ease((j+1)/XF); im=cv2.addWeighted(b(j),e,a(NA-1),1-e,0) if j<XF else b(j)
    return compose([im],i)
if test:
    for i in map(int,sys.argv[3].split(',')): cv2.imwrite(f't/{mode}-{which}{i:03}.png',frame(i)[...,::-1])
else:
    from multiprocessing import Pool
    import subprocess
    c='-pix_fmt yuv420p -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart'.split()
    if DT: h4,lv,mr=(W,H),'5.1',10.5
    else:
        k=1.0
        while -(-(int(W*k)//2*2)//16)*-(-(int(H*k)//2*2)//16)>8704: k-=.002
        h4,lv,mr=(int(W*k)//2*2,int(H*k)//2*2),'4.2',7.2
    print(W,H,h4,flush=True)
    m2='scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,'+('null[r]' if DT else 'split[p][q];[q]scale=%d:%d:flags=lanczos[r]'%h4)
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','50','-i','-','-filter_complex','[0]'+m2,
      *([] if DT else ['-map','[p]','-c:v','libx265','-preset','medium','-crf','20','-tag:v','hvc1','-x265-params',f'open-gop=0:keyint=100:vbv-maxrate={int(mr*900)}:vbv-bufsize={int(mr*1800)}:level-idc=5.1:high-tier=0:log-level=error']+c+[f'out4/rav-{which}-hevc.mp4']),
      '-map','[r]','-c:v','libx264','-preset','slow','-crf','18','-maxrate',f'{mr}M','-bufsize',f'{mr*2}M','-profile:v','high','-level',lv,'-x264-params','aq-mode=3:keyint=100']+c+[f'out4/rav-{which}-h264.mp4'],stdin=subprocess.PIPE)
    with Pool(3) as p:
        for k,o in enumerate(p.imap(frame,range(N),chunksize=4)):
            if k==0: Image.fromarray(o).save(f'out4/rav-{which}.jpg',quality=92,subsampling=0,progressive=True)
            e.stdin.write(o.tobytes())
            if k%50==0: print(k,flush=True)
    e.stdin.close(); print('exit',e.wait())
