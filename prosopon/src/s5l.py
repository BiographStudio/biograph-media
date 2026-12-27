# Οθόνη «Choose the mask»: χρώμιο σε όλο το κάδρο, το φως περνά αργά, σκούρες άκρες
import cv2,numpy as np,subprocess,sys
P,O=sys.argv[1],sys.argv[2];N=120
I=[cv2.resize(cv2.imread(f'{P}lacquer-{q}.png'),(2016,1134),interpolation=cv2.INTER_AREA) for q in 'ba']
y,x=np.mgrid[0:1080,0:1920].astype(np.float32);d=np.hypot((x-960)/860,(y-560)/640)
V=np.clip(1.12-.92*np.clip((d-.42)/.75,0,1)**1.15,.16,1)[...,None].astype(np.float32)
rng=np.random.default_rng(2);G=[rng.normal(0,1.8,(1080,1920,1)).astype(np.float32) for _ in range(5)]
p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset medium -crf 17 -maxrate 10M -bufsize 16M -profile:v high -level 4.1 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart {O}'.split(),stdin=subprocess.PIPE)
for i in range(N if len(sys.argv)<4 else 1):
    t=2*np.pi*i/N;w=.5-.5*np.cos(t);w=w*w*(3-2*w)*.92;m=cv2.addWeighted(I[0],1-w,I[1],w,0)
    s=1.012-.012*np.cos(t);a=cv2.warpAffine(m,np.float64([[s,0,960-1008*s+6*np.sin(t)],[0,s,540-567*s]]),(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    p.stdin.write(np.clip((a.astype(np.float32)*1.2-18)*V+G[i%5],0,255).astype('u1').tobytes())
p.stdin.close();p.wait()
