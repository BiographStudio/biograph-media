import cv2,numpy as np,subprocess
I=[cv2.imread(f'/tmp/3d/C/F-chrome-{q}.png') for q in 'ba']
rng=np.random.default_rng(2);G=[rng.normal(0,2.2,(1080,1920,1)).astype(np.float32) for _ in range(5)];N=120
p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1920x1080 -r 25 -i - -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -c:v libx264 -preset medium -crf 17 -maxrate 10M -bufsize 16M -profile:v high -level 4.1 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -movflags +faststart /tmp/site/m/s5-new.mp4'.split(),stdin=subprocess.PIPE)
for i in range(N):
    t=2*np.pi*i/N;w=.5-.5*np.cos(t);w=w*w*(3-2*w)*.92;m=cv2.addWeighted(I[0],1-w,I[1],w,0)
    s=1920/2163*(1.012-.012*np.cos(t));cx,cy=2163/2+71+10*np.sin(t),370
    a=cv2.warpAffine(m,np.float64([[s,0,960-cx*s],[0,s,546-cy*s]]),(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    a=np.clip(a.astype(np.float32)*1.2-20+G[i%5],0,255).astype('u1');a[:200]=a[200];a[900:]=a[899];p.stdin.write(a.tobytes())
p.stdin.close();p.wait()
