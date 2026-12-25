import numpy as np,cv2,subprocess
cv2.setNumThreads(1)
def mm(f): 
    a=np.memmap(f,np.uint8,'r'); return a.reshape(-1,1920,1080,3)
A=mm('/home/user/w/A.raw');B=mm('/home/user/w/B.raw')
def ease(x): x=min(max(x,0),1); return x*x*x*(x*(6*x-15)+10)
class Enc:
    def __init__(s,out,w,h,fps=25,crf=17,lvl='4.2'):
        s.p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r',str(fps),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','medium','-crf',str(crf),'-maxrate','14M','-bufsize','20M','-profile:v','high','-level',lvl,'-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-x264-params','aq-mode=3','-threads','2','-movflags','+faststart',out],stdin=subprocess.PIPE)
    def w(s,f): s.p.stdin.write(np.ascontiguousarray(f).tobytes())
    def end(s): s.p.stdin.close(); s.p.wait()
