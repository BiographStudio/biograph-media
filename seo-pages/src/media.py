import re,os,json,subprocess
from PIL import Image
G='/home/user/biograph-media/seo-pages';os.makedirs(G,exist_ok=True)
h=open('index.html').read();N=sorted(set(re.findall(r'm/([\w.-]+\.(?:jpg|png))',h))-{'cap-d.jpg','cap-m.jpg'})
M={}
for n in N:
    im=Image.open('m/'+n);im=im.convert('RGBA' if im.mode in('RGBA','LA','P') and n.endswith('png') else 'RGB');b=n.rsplit('.',1)[0]
    M[n]={'s':im.size,'w':[]}
    for w in [600,1000,1500,im.width]:
        if w<im.width and im.width-w<150 or w>im.width: continue
        if w in M[n]['w']: continue
        r=im if w==im.width else im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
        r.save(f'{G}/{b}-{w}.webp',quality=84,method=6);M[n]['w'].append(w)
json.dump(M,open('live/m.json','w'))
