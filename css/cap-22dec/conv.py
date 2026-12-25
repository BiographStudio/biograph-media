import zipfile,pickle,numpy as np,collections,onnx,time
from onnx import helper as H,numpy_helper as N,TensorProto as T
z=zipfile.ZipFile('g.pth');root=z.namelist()[0].split('/')[0]
class St: 
    def __init__(s,k):s.k=k
def rebuild(st,off,size,stride,*a):
    return np.frombuffer(z.read(f'{root}/data/{st.k}'),'<f4')[off:off+int(np.prod(size))].reshape(size)
class U(pickle.Unpickler):
    def find_class(s,m,n):
        if n=='_rebuild_tensor_v2':return rebuild
        if n=='OrderedDict':return collections.OrderedDict
        if n=='_rebuild_parameter':return lambda d,*a:d
        if m=='torch' and 'Storage' in n:return n
        raise Exception((m,n))
    def persistent_load(s,p):return St(p[2])
d=U(z.open(f'{root}/data.pkl')).load(); d=d.get('params',d)
keys=list(d); nodes=[];init=[];x='x';ids=sorted({int(k.split('.')[1]) for k in keys})
for i in ids:
    w=d[f'body.{i}.weight'];nm=f'w{i}'
    if w.ndim==4:
        init+= [N.from_array(w.copy(),nm),N.from_array(d[f'body.{i}.bias'].copy(),f'b{i}')]
        nodes.append(H.make_node('Conv',[x,nm,f'b{i}'],[f'o{i}'],kernel_shape=[3,3],pads=[1,1,1,1]))
    else:
        init.append(N.from_array(w.reshape(-1,1,1).copy(),nm));nodes.append(H.make_node('PRelu',[x,nm],[f'o{i}']))
    x=f'o{i}'
nodes.append(H.make_node('DepthToSpace',[x],['ps'],blocksize=4,mode='CRD'))
init.append(N.from_array(np.array([1,1,4,4],'f4'),'sc'))
nodes.append(H.make_node('Resize',['x','','sc'],['up'],mode='nearest',coordinate_transformation_mode='asymmetric',nearest_mode='floor'))
nodes.append(H.make_node('Add',['ps','up'],['y']))
g=H.make_graph(nodes,'g',[H.make_tensor_value_info('x',T.FLOAT,[1,3,None,None])],[H.make_tensor_value_info('y',T.FLOAT,[1,3,None,None])],init)
m=H.make_model(g,opset_imports=[H.make_opsetid('',13)]);m.ir_version=8;onnx.save(m,'g.onnx')
import onnxruntime as o,cv2
s=o.InferenceSession('g.onnx');im=cv2.imread('../h5.png')[:,680:1120]
t=time.time();y=s.run(None,{'x':im[None,:,:,::-1].transpose(0,3,1,2).astype('f4')/255})[0][0];print(time.time()-t,y.shape)
y=(y.transpose(1,2,0)[:,:,::-1].clip(0,1)*255).round().astype('u1');cv2.imwrite('t.png',y)
cv2.imwrite('cmp.jpg',np.hstack([cv2.resize(im,None,fx=4,fy=4,interpolation=4)[700:1700,300:1300],y[700:1700,300:1300]]))
