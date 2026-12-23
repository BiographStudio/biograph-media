import sys
from PIL import Image
for tag in sys.argv[1:]:
    f=[Image.open(f'/home/user/t/q/{tag}{i:02d}.jpg') for i in range(20)];w,h=f[0].size;o=Image.new('RGB',(w*10,h*2));[o.paste(x,((i%10)*w,(i//10)*h)) for i,x in enumerate(f)];o.save(f'/home/user/t/q/S{tag}.png')
