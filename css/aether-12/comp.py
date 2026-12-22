import sys,subprocess,numpy as np
from PIL import Image,ImageFilter
from functools import lru_cache
F='/root/ae/r3/f/%03d.png'
seq=[150]*40+list(range(148,1,-2))+[0]*24+list(range(1,151))
CFG={'m':(1080,2048,1080,.522),'d':(2880,1440,870,.532)}
k=sys.argv[1];W,H,S,cy=CFG[k]
m=Image.new('L',(S,S),0);b=int(S*.07);m.paste(255,(b,b,S-b,S-b));m=m.filter(ImageFilter.BoxBlur(b*.5)).filter(ImageFilter.BoxBlur(b*.45))
rng=np.random.default_rng(1);noise=(rng.random((H,W,3),dtype=np.float32)+rng.random((H,W,3),dtype=np.float32)-1)
@lru_cache(1)
def frame(i):
    im=Image.open(F%i).convert('RGB')
    if S!=1080: im=im.resize((S,S),Image.LANCZOS)
    c=np.array(im);q=18;co=np.array([[c[:q,:q].mean((0,1)),c[:q,-q:].mean((0,1))],[c[-q:,:q].mean((0,1)),c[-q:,-q:].mean((0,1))]])
    # ομαλό φόντο από τις 4 γωνίες, σταθερό έξω από το τετράγωνο
    x0=(W-S)//2;y0=int(H*cy-S/2);u=np.clip((np.arange(W)-x0)/S,0,1)[None,:,None];v=np.clip((np.arange(H)-y0)/S,0,1)[:,None,None]
    sm=lambda t:t*t*(3-2*t);u,v=sm(u),sm(v)
    bg=((co[0,0]*(1-u)+co[0,1]*u)*(1-v)+(co[1,0]*(1-u)+co[1,1]*u)*v)
    out=Image.fromarray(np.clip(np.rint(bg.astype(np.float32)+noise),0,255).astype(np.uint8));out.paste(im,(x0,y0),m);return out
if len(sys.argv)>2:
    frame(int(sys.argv[2])).save(sys.argv[3],quality=90);sys.exit()
frame(150).save(f'/root/ae/vid/ae-building-{k}.jpg',quality=88)
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','slow','-crf','21','-aq-mode','3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-level','4.2' if k=='m' else '5.1','-an','-movflags','+faststart',f'/root/ae/vid/ae-building-{k}.mp4'],stdin=subprocess.PIPE)
for i in seq: p.stdin.write(frame(i).tobytes())
p.stdin.close();p.wait()
