# προεπισκόπηση: πακετάρει τα καρέ σε λίγα αρχεία (μόνο για το artifact, όχι για το site)
import re,base64,json,os,sys,glob
only2=len(sys.argv)>1
h=open('index.html').read()
if only2:
    h=re.sub(r'<main id="s1".*?</main>','',h,flags=re.S).replace('<body data-s="1"','<body data-s="2"').replace('<button data-k="s" data-v="1">Το ύφασμα</button><button data-k="s" data-v="2">Το βλέμμα</button>','')
b=lambda f,t:f'data:{t};base64,'+base64.b64encode(open(f,'rb').read()).decode()
for f in set(re.findall(r'm/[\w-]+\.svg',h)): h=h.replace(f,b(f,'image/svg+xml'))
h=re.sub(r'<picture><source media="\(min-width:768px\)" srcset="m/fd/([^"]+)\.webp"><img ([^>]*?)src="m/fm/[^"]+"([^>]*)></picture>',r'<img \2data-p="\1"\3>',h)
h=re.sub(r'src="m/c/([^"]+)\.webp"',r'data-c="\1"',h)
assert '.f[src*="/l"]' in h;h=h.replace('.f[src*="/l"]','.f[data-c^="l"]')
P='/root/w/ap/pub/';os.makedirs(P,exist_ok=True)
def pk(n,d):
    J={os.path.basename(f)[:-5]:base64.b64encode(open(f,'rb').read()).decode() for f in glob.glob(d+'/*.webp')}
    open(P+n,'w').write('window.PK=Object.assign(window.PK||{},'+json.dumps({n[:-3]:J},separators=(',',':'))+');');print(n,os.path.getsize(P+n)/1e6,len(J))
pk('fm.js','m/fm');pk('fd.js','m/fd')
if not only2: pk('c.js','m/c')
ld='''<div id="ld"><b></b></div><script>(function(){const L=(f,k,a)=>new Promise(r=>{const s=document.createElement('script');s.src=f;s.onload=()=>{document.querySelectorAll('img['+a+']').forEach(i=>{const d=PK[k][i.getAttribute(a)];if(d)i.src='data:image/webp;base64,'+d});delete PK[k];r()};s.onerror=r;document.body.append(s)});const w=matchMedia('(min-width:768px)').matches?'fd':'fm';const done=()=>document.getElementById('ld').classList.add('ok');'''+("L(w+'.js',w,'data-p').then(done)" if only2 else "L('c.js','c','data-c').then(done);L(w+'.js',w,'data-p')")+'''})()</script></body>'''
h=h.replace('</body>',ld).replace('</style>','#ld{position:fixed;inset:0;z-index:40;background:#000;display:grid;place-items:center;transition:opacity .8s,visibility .8s}#ld.ok{opacity:0;visibility:hidden}#ld b{width:120px;height:1px;background:linear-gradient(90deg,transparent,#fff,transparent);animation:ldx 1.4s ease-in-out infinite}@keyframes ldx{0%{transform:translateX(-90px);opacity:0}50%{opacity:1}100%{transform:translateX(90px);opacity:0}}</style>')
open(P+'index.html','w').write(h);print(len(h))
