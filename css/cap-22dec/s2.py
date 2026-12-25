import cv2,numpy as np,onnxruntime as o
s=o.InferenceSession('g.onnx')
for n in range(0,229,4):
    n=min(n,225); im=cv2.imread(f'clean/{n:03d}.png')[:,106:546]
    y=s.run(None,{'x':im[None,:,:,::-1].transpose(0,3,1,2).astype('f4')/255})[0][0].transpose(1,2,0)[:,:,::-1].clip(0,1)*255
    y=.85*y+.15*cv2.resize(im.astype('f4'),None,fx=4,fy=4,interpolation=4)
    cv2.imwrite(f'hi/{n:03d}.jpg',y.clip(0,255).round().astype('u1'),[1,97])
