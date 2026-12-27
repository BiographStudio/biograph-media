# Prosopon · από το index.html στα δύο code blocks του site (EN, ΕΛ). python3 live.py [shield-sha]
import re,os,sys,subprocess
from PIL import Image
SZ={'eye':'(max-width:767px) 100vw, 56vw','web':'(max-width:767px) 71vh, 98vh','look':'(max-width:767px) 250vw, 216vh','house':('(max-width:767px) 82vw, 33.4vw','(max-width:767px) 82vw, 50vw')}
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A,B=open('/tmp/w/shas').read().split()
CID={'en':os.environ.get('CEN','CIDEN'),'el':os.environ.get('CEL','CIDEL')}
G='/home/user/biograph-media';J='https://cdn.jsdelivr.net/gh/BiographStudio/biograph-media@'
MAP={}
for sha in (A,B)+tuple(sys.argv[1:]):
    for f in subprocess.run(['git','-C',G,'ls-tree','-r','--name-only',sha],capture_output=True,text=True).stdout.split():MAP[f[len('prosopon/'):]]=J+sha+'/'+f
src=open(R+'/index.html').read()
css=re.search(r'<style>(.*?)</style>',src,re.S)[1];css=css[css.index('/* ΒΑΣΗ'):]
body=re.search(r'<main>(.*)</main>',src,re.S)[1]
# ── CSS parser με φωλιασμένα @
def parse(s):
    out=[];i=0;s=re.sub(r'/\*.*?\*/','',s,flags=re.S)
    while True:
        j=s.find('{',i)
        if j<0:return out
        h=s[i:j].strip();d=1;k=j+1
        while d:d+={'{':1,'}':-1}.get(s[k],0);k+=1
        b=s[j+1:k-1];out.append((h,parse(b) if re.match(r'@(media|supports)',h) else b.strip()));i=k
def split(s):
    r=[];d=0;c=''
    for ch in s:
        d+={'(':1,'[':1,')':-1,']':-1}.get(ch,0)
        if ch==',' and d==0:r.append(c.strip());c=''
        else:c+=ch
    return r+[c.strip()]
KF=set(re.findall(r'@keyframes ([\w-]+)',css))
DROP=re.compile(r'(\.top|\.wm|\.bu\b|\.menu|#mn\b|scrollbar|body::after|\.lgs|\[data-g)')
def decl(b):
    b=re.sub(r'(?<![\w-])(animation(?:-name)?)\s*:([^;}]*)',lambda m:m[1]+':'+re.sub(r'(?<![\w.-])('+'|'.join(sorted(KF,key=len,reverse=True))+r')(?![\w.(-])',r'pr-\1',m[2]),b)
    return re.sub(r'url\(#([\w-]+)',r'url(#pr-\1',b)
def sel(x,l):
    if DROP.search(x) or x.startswith('html'):return None
    m=re.match(r'\[data-l=(\w+)\]\s*(.*)',x)
    if m:
        if m[1]!=l or m[2] in('.el','.en'):return None
        x=m[2]
    x=re.sub(r'([.#])([A-Za-z_][\w-]*)',r'\1pr-\2',x)
    if x in(':root','body'):return '#page .pr'
    x=x.replace('main>','.pr>') if x.startswith('main>') else x
    return '#page '+x if x.startswith('.pr>') else '#page .pr '+x
def emit(t,l):
    o=''
    for h,b in t:
        if h.startswith('@keyframes'):
            n=h.split()[1]
            if n!='bar':o+='@keyframes pr-'+n+'{'+b+'}\n'
        elif h.startswith('@'):
            c=emit(b,l)
            if c.strip():o+=h+'{'+c+'}\n'
        else:
            s=[y for y in(sel(x,l) for x in split(h)) if y]
            if s:o+=','.join(s)+'{'+decl(b)+'}\n'
    return o
T=parse(css)
POS={'o3':'--in:0 0 0 50%'}
def video(m):
    d=m[0];cls=(re.search(r'class="([^"]*)"',d) or ['',''])[1];srcs=re.findall(r'<source([^>]*)>',d);mob=desk=None
    for a in srcs:
        n=re.search(r'm/([\w-]+)\.mp4',a)[1]
        if 'media' in a:mob=n
        else:desk=n
    if desk=='next':
        q='srgb/shared/crete-hero.mp4';po=J+'645175dcedb3375b9f8a9ee1502b6a6a3d729606/shared/crete-hero.jpg'
        return f'<data class="bio-pl" aria-hidden="true" style="--pm:url({po});--fl:contrast(.84) brightness(1.04) saturate(1.1)"></data><video autoplay muted loop playsinline webkit-playsinline disablepictureinpicture disableremoteplayback loading="lazy" preload="metadata" poster="{po}"><source src="{J}c441ac6aeacbcfb93ba3552537c2c8d8eb94458f/{q}" type="video/mp4"></video>'
    k=mob or desk;pm=MAP.get(k+'.jpg') or MAP[desk+'.jpg'];pd=MAP[desk+'.jpg'];M=' media="(max-width:767px)"'
    s=(f'<source{M if mob else ""} src="{MAP["hevc/"+k+".mp4"]}" type=\'video/mp4; codecs="hvc1.1.6.L120.90"\'>' if 'hevc/'+k+'.mp4' in MAP else '')+(f'<source{M} src="{MAP[mob+".mp4"]}" type="video/mp4">' if mob else '')+f'<source src="{MAP[desk+".mp4"]}" type="video/mp4">'
    st=f'--pm:url({pm})'+(f';--pd:url({pd})' if pd!=pm else '')+(';'+POS[desk] if desk in POS else '')
    ps=' bio-ps' if desk.startswith('reel') else ''
    return f'<data class="bio-pl{ps}" aria-hidden="true" style="{st}"></data><video{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} autoplay muted loop playsinline webkit-playsinline disablepictureinpicture disableremoteplayback {"preload=\"auto\"" if desk=="hero" else "loading=\"lazy\" preload=\"metadata\""}>{s}</video>'
ALT={'Private tailoring':'Ιδιωτικό tailoring','Prosopon homepage':'Η αρχική του Prosopon','Collection index, seven looks':'Η συλλογή, επτά looks','Eyewear, Shield':'Γυαλιά, Shield','Look page, Armour':'Η σελίδα του look Armour','Chapter two, The mask':'Δεύτερο κεφάλαιο, η μάσκα','The show at 18:20':'Το σόου στις 18:20','Choose the mask':'Επιλογή μάσκας','The Witness':'Ο μάρτυρας','The Stranger':'Ο άγνωστος','The Guest':'Η καλεσμένη','The Patron':'Η προστάτιδα','The Muse':'Η μούσα','The Heir':'Η κληρονόμος','The Oracle':'Ο μάντης','The Rebel':'Η ανυπότακτη','Silk':'Μετάξι','Breath':'Ανάσα','Veil':'Πέπλο','Glass':'Γυαλί','The show':'Το σόου','Armour, look five':'Armour, το πέμπτο look','The scarf':'Το μαντίλι','The box':'Το κουτί','The bag':'Η τσάντα','The Shield':'Το Shield','The buttons':'Τα κουμπιά'}
NP=re.search(r'<style>/\* ΚΑΝΕΝΑ ΚΟΥΜΠΙ PLAY.*?</style>',open('/tmp/w/live/zahara.html').read(),re.S)[0]
def menu(l):
    f={'en':'ai-productions','el':'el-ai-productions'}[l];old={'en':'6b2a7bcf760b4d16c2ae67f4','el':'6b2a7b82d99b3176bd1d06ee'}[l]
    h=open(f'/tmp/w/live/{f}.html').read();s=h[h.index('/* ΜΕΝΟΥ ΤΗΣ ΣΕΛΙΔΑΣ'):];s=s[:s.index('/* HEADER ΧΩΡΙΣ ΜΠΑΡΑ')].replace(old,CID[l])
    s=re.sub(r'body#collection-\w+ \.bgp \.hb::after\{[^}]*\}','',s)
    if l=='el':
        p='html body#collection-%s:not(#zz1):not(#zz2):not(#zz3) .header .header-menu .header-menu-nav-wrapper .header-menu-nav-item:has(>a[href="/%s"])'
        s+=p%(CID[l],'ai-productions')+'{display:none!important}'+p%(CID[l],'el-ai-productions')+'{display:block!important}\n'
    return s
EXTRA='''/* LIVE: το κάδρο μένει γεμάτο όταν μαζεύεται η μπάρα του Safari */
#page .pr :is(h1,h2,h3){color:inherit}#page .pr{position:relative}#page .pr .pr-rl{position:relative}#page .pr :is(h1,h2,h3,p,dl,dt,dd,b,small,label,a){font-family:'Inter Tight',"Helvetica Neue",Helvetica,Arial,sans-serif}
#page .pr .pr-nk video{filter:contrast(.84) brightness(1.04) saturate(1.1)}
@media(hover:none) and (max-width:1023px){#page .pr :is(#pr-hero,#pr-sign,#pr-look,#pr-film) .pr-pin{height:100lvh}#page .pr #pr-look .pr-lcs{bottom:calc(44px + 100lvh - 100svh)}#page .pr #pr-film .pr-pin{padding-bottom:calc(100lvh - 100svh)}#page .pr #pr-hero .pr-hb{margin-bottom:calc(100lvh - 100svh)}}
@media(hover:none) and (max-width:767px){#page .pr #pr-hero .pr-ko{padding-bottom:calc(var(--kb) + 100lvh - 100svh)}}
'''
for l in('en','el'):
    h=body;o='el' if l=='en' else 'en'
    h=re.sub(rf'<span class="{o}"[^>]*>.*?</span>','',h,flags=re.S);h=re.sub(rf'<span class="{l}"[^>]*>(.*?)</span>',r'\1',h,flags=re.S)
    h=re.sub(r'(class|id|for|name)="([^"]*)"',lambda m:m[1]+'="'+' '.join('pr-'+c for c in m[2].split())+'"',h)
    h=h.replace('class=""','');h=re.sub(r'href="#',r'href="#pr-',h);h=re.sub(r'url\(#',r'url(#pr-',h)
    h=re.sub(r'<video\b.*?</video>',video,h,flags=re.S)
    def img(m):
        n=m[1];big=Image.open(R+'/m/'+n+'.webp').width;v=sorted((int(k.split('@')[1][:-5]),u) for k,u in MAP.items() if k.startswith(n+'@') and k.endswith('.webp'))
        if n=='show':return f'src="{MAP["show@1200.webp"]}"'
        if not v:return f'src="{MAP[n+".webp"]}"'
        z=SZ[n.split('-')[0]];z=z if isinstance(z,str) else z[n in('house-box','house-scarf')]
        a=sorted([(big,MAP[n+'.webp'])]+v);return f'src="{MAP[n+".webp"]}" srcset="'+', '.join(f'{u} {w}w' for w,u in a)+f'" sizes="{z}"'
    h=re.sub(r'src="m/([\w-]+)\.webp"',img,h);h=re.sub(r'"m/([\w./-]+)"',lambda m:'"'+MAP[m[1]]+'"',h)
    h=re.sub(r'<img [^>]*>',lambda m:m[0].replace(' loading="eager"','').replace('<img ','<img loading="lazy" decoding="async" ',1),h)
#,lazy,h)
    p='' if l=='en' else 'el-'
    h=h.replace('https://www.studiobiograph.com/work',f'/{p}work').replace('https://www.studiobiograph.com/the-crete-collection',f'/{p}the-crete-collection').replace(' target="_blank" rel="noopener"','')
    if l=='el':h=re.sub(r'(alt|aria-label)="([^"]*)"',lambda m:f'{m[1]}="{ALT.get(m[2],m[2])}"',h)
    c=re.sub(r'url\(m/([\w.-]+)\)',lambda m:f'url({MAP[m[1]]})',emit(T,l))
    out=f'<div class="bgp pr" lang="{l}">\n<style>{menu(l)}</style>\n{NP}\n<style>/* PROSOPON · CASE STUDY (27 DEC 2026): όλο το CSS της σελίδας, μόνο μέσα στο .pr */\n{c}{EXTRA}</style>\n<a class="lgx" href="/{"el-" if l=="en" else ""}prosopon">{"Ελληνικά" if l=="en" else "English"}</a>{h}\n</div>'
    open(f'/tmp/w/page-{l}.txt','w').write(out);print(l,len(out),'left:',re.findall(r'"m/[^"]*|class="pr-e[nl]"',out)[:3],len(re.findall('<video',out)),len(re.findall('bio-pl b?i?o?',out)))
