# δεξί χέρι 40px πιο μέσα (μόνο το κενό φόντο συμπιέζεται), μετά upscale
import cv2,numpy as np,sys,os
yy,xx=np.mgrid[0:768,0:620].astype('f4');X=xx+560
sm=lambda v:(lambda t:t*t*(3-2*t))(np.clip(v,0,1))
S=float(os.environ.get('SH',40))
st=1022-72*sm((yy-398)/45)
s=S*sm((X-st)/50)*sm((yy-262)/38)
mx,my=(xx+s).astype('f4'),yy
def warp(im):return cv2.remap(im,mx,my,cv2.INTER_CUBIC,borderMode=1)
if sys.argv[1]=='t':
    o=[warp(cv2.imread(f'clean/{n:03d}.png'))[:,110:542] for n in(0,56,112,168,225)];cv2.imwrite('/tmp/w.jpg',np.hstack(o))
else:
    import onnxruntime as o
    so=o.SessionOptions();so.intra_op_num_threads=1;ss=o.InferenceSession('g.onnx',so);k=int(sys.argv[1])
    for n in list(range(0,229,4))[k::4]:
        n=min(n,225);im=warp(cv2.imread(f'clean/{n:03d}.png'))[:,106:546]
        y=ss.run(None,{'x':im[None,:,:,::-1].transpose(0,3,1,2).astype('f4')/255})[0][0].transpose(1,2,0)[:,:,::-1].clip(0,1)*255
        y=.85*y+.15*cv2.resize(im.astype('f4'),None,fx=4,fy=4,interpolation=4)
        cv2.imwrite(f'hi2/{n:03d}.jpg',y.clip(0,255).round().astype('u1'),[1,97])
