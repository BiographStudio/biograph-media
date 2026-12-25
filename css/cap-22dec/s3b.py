import cv2,numpy as np,subprocess,sys
D=np.load('track.npy');P=np.load('palm.npy')
mk=cv2.imread('../mark.png',-1)[...,3].astype('f4')/255
X0=4*4; CW=432*4  # crop within 1760 -> 1728
MW=58*4;MH=int(MW*mk.shape[0]/mk.shape[1]); mk=cv2.resize(mk,(MW,MH),interpolation=cv2.INTER_AREA)
cache={}
def key(n):
    if n not in cache:
        if len(cache)>3: cache.pop(next(iter(cache)))
        cache[n]=cv2.imread(f'hi2/{n:03d}.jpg')
    return cache[n]
yy,xx=np.mgrid[0:3072,0:1760].astype('f4')
def base(n):
    a=int(n//4*4);b=min(a+4,225);w=(n-a)/max(b-a,1)
    if w==0:return key(a)
    out=0
    T=lambda k:(D[k]+P[k])/2
    Tn=T(a)*(1-w)+T(b)*w
    r=[]
    for k in(a,b):
        d=(Tn-T(k))*4
        r.append(cv2.warpAffine(key(k),np.float32([[1,0,d[0]],[0,1,d[1]]]),(1760,3072),flags=1,borderMode=1))
    return cv2.addWeighted(r[0],1-w,r[1],w,0)
ease=lambda x:1-(1-np.clip(x,0,1))**3
sm=lambda x:(lambda v:v*v*(3-2*v))(np.clip(x,0,1))
def frame(f):
    n=f if f<=225 else 450-f
    im=base(n).copy()
    t=(f/30)%5
    rise=ease((t-.45)/1.9); al=sm((t-.45)/.5)*(1-sm((t-4.05)/.7)); 
    if al<=0: return im
    px,py=(P[n]*4)
    cx=(319-106)*4+px; palm=289*4+py
    top=palm+MH*.34-rise*(MH*1.03+MH*.34)-sm((t-4.05)/.9)*14
    x0,y0=cx-MW/2,top
    # region
    R=(int(cx)-420,int(palm)-620,int(cx)+420,int(palm)+130); rx,ry,rX,rY=R
    reg=im[ry:rY,rx:rX].astype('f4')
    M=cv2.warpAffine(mk,np.float32([[1,0,x0-rx],[0,1,y0-ry]]),(rX-rx,rY-ry),flags=1)
    # occlusion: hand contour per column
    g=cv2.GaussianBlur(cv2.cvtColor(reg.astype('u1'),6),(0,0),3).astype('i2')
    h,w=g.shape; bg=np.median(g[:200],0)
    lo=int(palm-ry)-70
    hit=np.abs(g[lo:]-bg)>9; first=np.where(hit.any(0),hit.argmax(0)+lo,h)
    c=slice(max(0,int(x0-rx)-6),int(x0-rx+MW)+6); xs=np.arange(w)[c]; q=np.polyfit(xs,first[c],3); con=np.full(w,h,'f4'); con[c]=np.polyval(q,xs)
    occ=np.clip((con[None]-np.arange(h)[:,None])/3+.5,0,1).astype('f4')
    A=M*occ*al
    small=cv2.resize(M*al,None,fx=.25,fy=.25,interpolation=3); gl=cv2.resize(cv2.GaussianBlur(small,(0,0),22),(w,h),interpolation=1)
    # glow behind and soft light on the palm
    e=np.ones((h,w),'f4');b=40;e[:b]*=np.linspace(0,1,b)[:,None];e[-b:]*=np.linspace(1,0,b)[:,None];e[:,:b]*=np.linspace(0,1,b);e[:,-b:]*=np.linspace(1,0,b)
    reg=reg+(255-reg)*(gl*e*.34)[...,None]
    reg=reg*(1-A[...,None])+np.array([250,252,253],'f4')*A[...,None]
    im[ry:rY,rx:rX]=reg.clip(0,255).astype('u1')
    return im
if __name__=='__main__':
    if sys.argv[1]=='test':
        o=[cv2.resize(frame(int(f))[:,X0:X0+CW],(432,768),interpolation=3) for f in sys.argv[2:]];cv2.imwrite('ct.jpg',np.hstack(o));z=frame(int(sys.argv[-1]));cv2.imwrite('cz.jpg',z[500:1400,300:1400])
    else:
        a,b,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1440x2560 -r 30 -i - -vf noise=alls=2:allf=t -c:v libx264 -preset veryfast -crf 8 -pix_fmt yuv420p {out}'.split(),stdin=subprocess.PIPE)
        for f in range(a,b):p.stdin.write(cv2.resize(frame(f)[:,X0:X0+CW],(1440,2560),interpolation=3).tobytes())
        p.stdin.close();p.wait()
