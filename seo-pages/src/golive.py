# Σελίδες SEO → code blocks για το site. python3 golive.py  (διαβάζει live/ids.json, live/media.json)
import re,os,json
R=os.path.dirname(os.path.abspath(__file__));os.chdir(R);os.makedirs('live',exist_ok=True)
src=open('build.py').read();exec(src[:src.index("open('index.html','w')")])
J=lambda p,d:json.load(open(p)) if os.path.exists(p) else d
IDS=J('live/ids.json',{});MED=J('live/media.json',{})   # id σελίδας → collection id · όνομα → {w:url}
CSS_=re.sub(r'/\*.*?\*/','',CSS,flags=re.S)
CSS_=CSS_.replace('calc(100svh - 52px)','100svh')
S='seo-'
def parse(s):
    out=[];i=0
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
DROP=re.compile(r'(\.rv\b|\.goog|\.hd (span|i)|\.cap\b)')
def sel(x):
    if x in(':root','body'):return '#page .seo'
    if DROP.search(x) or x.startswith('html'):return None
    return '#page .seo '+re.sub(r'\.([A-Za-z_][\w-]*)',r'.'+S+r'\1',x)
def emit(t):
    o=''
    for h,b in t:
        if h.startswith('@keyframes'):o+='@keyframes '+S+h.split()[1]+'{'+b+'}\n'
        elif h.startswith('@'):o+=h+'{'+emit(b)+'}\n'
        else:
            s=[y for y in map(sel,split(h)) if y]
            if s:o+=','.join(s)+'{'+re.sub(r'(animation:)x ',r'\1'+S+'x ',b)+'}\n'
    return o
T=parse(CSS_)
SLUG={i:re.search(r'› ([\w-]+)</span>',h)[1] for i,_,h,_ in P if i!='syndesmos'}
META={i:(re.search(r'</span><b>(.*?)</b>',h)[1],re.search(r'</b><p>(.*?)</p>',h)[1]) for i,_,h,_ in P if i!='syndesmos'}
PAIR={'viles':'villas','villas':'viles','athina':'athens','athens':'athina'}
def big(n):return MED[n]['u'][str(max(map(int,MED[n]['u'])))] if n in MED else 'https://x.test/'+n
def srcset(n):
    u=MED[n]['u'];return ', '.join(f'{u[w]} {w}w' for w in sorted(u,key=int))
def used(t,cl):
    # κρατά μόνο κανόνες που αφορούν τη σελίδα
    o=[]
    for h,b in t:
        if h.startswith('@keyframes'):
            if 'xf' in cl:o.append((h,b))
        elif h.startswith('@'):
            c=used(b,cl)
            if c:o.append((h,c))
        else:
            s=[x for x in split(h) if all(c in cl for c in re.findall(r'\.([A-Za-z_][\w-]*)',re.sub(r':has\([^)]*\)','',x)))]
            if s:o.append((','.join(s),b))
    return o
def sizes(tag,ctx):
    if ctx in('phones',):return '(max-width:1000px) 66vw, 20vw'
    if ctx in('mkp','frm'):return '(max-width:1000px) 33vw, 19vw' if ctx=='mkp' else '(max-width:760px) 92vw, 36vw'
    if ctx=='half':return '(max-width:760px) 100vw, 50vw'
    return '100vw'
def menucss(l,cid):
    f={'en':'prosopon','el':'el-prosopon'}[l];old={'en':'6b304af8d4029010d2580678','el':'6b304b1eb7cd44757c9e04fe'}[l]
    h=open(f'/tmp/w/live/{f}.html').read();s=h[h.index('/* ΜΕΝΟΥ ΤΗΣ ΣΕΛΙΔΑΣ'):];s=s[:s.index('</style>')].replace(old,cid)
    s=re.sub(r'@supports \(animation-timeline:view\(\)\) and \(timeline-scope:--a\)\{.*?\}\}','',s,count=1)
    return s
FIX='''#page .seo :is(h1,h2,h3,p,dl,dt,dd,b,span,a,li,summary,i){font-family:"Inter Tight","Helvetica Neue",Helvetica,Arial,sans-serif}
#page .seo{position:relative;text-align:left}#page .seo :is(p,ul,ol,dl,dd,figure){padding:0}
'''
OUT={}
for i,t,h,l in P:
    if i=='syndesmos':continue
    cid=IDS.get(i,'CID'+i)
    h=re.sub(r'<aside class="goog">.*?</aside>','',h,flags=re.S)
    h=re.sub(r'<div class="hd ?(\w*)">.*?</div>',r'<div class="hd \1" aria-hidden="true"></div>',h)
    cl=set(c for x in re.findall(r'class="([^"]*)"',h) for c in x.split())
    # σύνδεσμοι
    h=re.sub(r'href="#(\w+)"',lambda m:f'href="/{SLUG[m[1]]}"',h)
    h=h.replace('href="https://www.studiobiograph.com/','href="/');h=re.sub(r' target="?_blank"?','',h)
    # εικόνες
    first=[0]
    def img(m):
        a=m[0];n=re.search(r'src="m/([^"]+)"',a)[1];pre=h[:m.start()]
        ctx='phones' if pre.rfind('class="phones')>pre.rfind('</section>') else 'mkp' if 'class="mkp"' in pre and '</section>' not in pre else 'frm' if pre.rfind('class="frm"')>pre.rfind('</section>') else 'half' if re.search(r'class="(two|h2i|hr|fph[^"]*|tr3)"[^§]*$',pre[pre.rfind('<section'):] ) else ''
        lz='loading="lazy"' in a;a=a.replace(' loading="lazy"','')
        if not lz:first[0]+=1
        u=big(n);w,hh=MED[n]['s'] if n in MED else (0,0)
        ss=f' srcset="{srcset(n)}" sizes="{sizes(a,ctx)}"' if n in MED and len(MED[n]['u'])>1 else ''
        a=a.replace(f'src="m/{n}"',f'src="{u}"{ss}'+(f' width="{w}" height="{hh}"' if w else ''))
        return a.replace('<img ','<img '+('loading="lazy" ' if lz else ('fetchpriority="high" ' if first[0]==1 else '')),1)
    h=re.sub(r'<img [^>]*>',img,h)
    h=re.sub(r'(srcset)="m/([^"]+)"',lambda m:f'srcset="{big(m[2])}"',h)
    h=re.sub(r'class="([^"]*)"',lambda m:'class="'+' '.join(S+c for c in m[1].split())+'"',h)
    css=emit(used(T,cl));css=re.sub(r'url\(m/([\w.-]+)\)',lambda m:f'url({big(m[1])})',css)
    o=PAIR.get(i);alt='/'+SLUG[o] if o else ('/capabilities' if l=='el' else '/el-capabilities')
    css=css.replace('height:auto','height:auto')
    html=f'<div class="bgp seo" lang="{l}">\n<style>{menucss(l,cid)}</style>\n<style>/* ΣΕΛΙΔΑ SEO (31 DEC 2026): όλο το CSS μόνο μέσα στο .seo */\n#page .seo img{{height:auto}}#page .seo :is(h1,h2,h3){{color:inherit}}\n{css}{FIX}</style>\n<a class="lgx" href="{alt}">{"Ελληνικά" if l=="en" else "English"}</a>{h}\n</div>'
    assert '"m/' not in html and '(m/' not in html,i
    open(f'live/{SLUG[i]}.txt','w').write(html)
    OUT[i]={'slug':SLUG[i],'lang':l,'title':META[i][0].replace(' | Studio Biograph',''),'desc':META[i][1],'cid':IDS.get(i)};print(i,l,SLUG[i],len(html),len(META[i][0]),len(META[i][1]))
json.dump(OUT,open('live/pages.json','w'),ensure_ascii=False,indent=1)
