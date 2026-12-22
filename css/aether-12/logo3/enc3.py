# enc3.py <φάκελος> <έξοδος χωρίς κατάληξη> <level> <στάση τέλους s> <στάση αρχής s> <καρέ poster>: loop εμπρός, στάση, πίσω, στάση (24fps)
import sys,glob,subprocess
from PIL import Image
d,o,lv,h1,h0,ps=sys.argv[1:];F=sorted(glob.glob(f'/root/ae/r4/{d}/[0-9][0-9][0-9].png'));N=len(F)
ps=int(ps);seq=F[ps:]+[F[-1]]*int(float(h1)*24)+F[-2:0:-1]+[F[0]]*int(float(h0)*24)+F[1:ps]
W,H=Image.open(F[0]).size
p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','slow','-crf','22','-aq-mode','3','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-level',lv,'-an','-movflags','+faststart',o+'.mp4'],stdin=subprocess.PIPE)
c={}
for f in seq:
    p.stdin.write(Image.open(f).convert('RGB').tobytes())
p.stdin.close();p.wait();Image.open(F[ps]).convert('RGB').save(o+'.jpg',quality=88);print(o,N,len(seq))
