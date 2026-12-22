from PIL import Image
import glob,os
def go(src,dst):
    if os.path.exists(dst) and os.path.getmtime(dst)>os.path.getmtime(src): return
    try: Image.open(src).convert('RGB').save(dst,quality=80,method=4)
    except Exception as e: print('skip',src,e)
C='/root/w/cloth/'
for f in glob.glob(C+'f_D/*.png'): go(f,'m/c/d'+os.path.basename(f)[:3]+'.webp')
for f in glob.glob(C+'f_A/*.png'): go(f,'m/c/a'+os.path.basename(f)[:3]+'.webp')
for i in [*range(8,64,2),*range(64,90,4),89]: go(C+f'v_chair/{i:03d}.png',f'm/c/l{i:03d}.webp')
for i in range(12,133,4): go(C+f'v_out/{i:03d}.png',f'm/c/r{i:03d}.webp')
for f in glob.glob(C+'s/f-*-089.png'): go(f,'m/c/'+os.path.basename(f)[:-8]+'.webp')
