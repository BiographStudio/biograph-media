import sys,glob
from PIL import Image
f=sorted(glob.glob(sys.argv[1]+'*.jpg'));c=int(sys.argv[2]);w=int(sys.argv[3]);I=[Image.open(x) for x in f];h=int(I[0].height*w/I[0].width);W=Image.new('RGB',(c*(w+4),-(-len(I)//c)*(h+4)),'#0a0')
for i,x in enumerate(I):W.paste(x.resize((w,h)),(i%c*(w+4),i//c*(h+4)))
W.save(sys.argv[4]);print(len(I))
