# Εκδοχές εικόνων για κάθε οθόνη: πλήρης ανάλυση στα μεγάλα, μικρότερο αρχείο στο κινητό
from PIL import Image
import os,sys
M='/tmp/site/m/'
def v(n,w,q=84):
    im=Image.open(M+n+'.webp');h=round(im.height*w/im.width);im.resize((w,h),Image.LANCZOS).save(f'{M}{n}@{w}.webp',quality=q,method=6);print(n,w,os.path.getsize(M+n+'.webp')//1000,os.path.getsize(f'{M}{n}@{w}.webp')//1000)
for k in(1,2,4,5,6,8):v(f'eye-{k}',1200)
v('eye-3',1600);v('eye-7',1400);v('look',3000,82);v('show',1200)
