# Λευκή αρχική 0.05 για το live site: ένα code block ανά γλώσσα (HTML + CSS, χωρίς JavaScript)
import re,os,runpy
D=os.path.dirname(os.path.abspath(__file__))
g=runpy.run_path(D+'/gen.py');src=open(D+'/gen.py').read()
SH=.5   # καθυστέρηση ώστε να τελειώνει πρώτα η οθόνη φόρτωσης
ID={'en':'6af3084b4cc5884c62402351','el':'6b113dd87353b61c8640f2f1'}
S='html body:not(#h1):not(#h2):not(#h3):not(#h4):not(#h5)'
def page(L):
    h=open(f"{D}/{'white' if L=='en' else 'el-white'}.html").read()
    css=re.search(r'<style>(.*?)</style>',h,re.S)[1];m=re.search(r'<main>(.*)</main>',h,re.S)[1]
    m=re.sub(r'<header>.*?</header>|<nav class="dev">.*?</nav>','',m,flags=re.S).replace('https://www.studiobiograph.com','')
    # κάθε φράση ως κανονικό κείμενο για αναγνώστες οθόνης, τα γράμματα μόνο οπτικά
    m=re.sub(r'<p class="t ?(u?)" aria-label="([^"]*)">(.*?)</p>',r'<div class="t \1"><span class="sr">\2</span>\3</div>',m)
    m=m.replace(';--c:0','').replace('<p class="s">','<div class="s">').replace('</p>','</div>')
    # μετατόπιση χρόνου
    m=re.sub(r'animation-delay:([\d.]+)s',lambda x:f'animation-delay:{float(x[1])+SH:.3f}s',m)
    m=re.sub(r'(animation:(?:v|in) [\d.]+s (?:linear|ease) )([\d.]+)s',lambda x:f'{x[1]}{float(x[2])+SH:.3f}s',m)
    css=css[css.index('/* Η γραμμή'):]
    css=css.replace('.s,.dev{','.s{');css=re.sub(r'/\* Μόνο για τη δοκιμή.*?\n\.dev.*?\n','',css);css=re.sub(r'\.dev\{[^}]*\}|header[^{}]*\{[^}]*\}','',css)
    css=css.replace('html,body{background:#fff}body,.n{','.n{').replace('.s,.dev{','.s{').replace('p.t','.t').replace('p.u','.t.u')
    kf=[];css=re.sub(r'@keyframes (\w+)\{((?:[^{}]*\{[^}]*\})*)\}',lambda x:(kf.append(f'@keyframes h05-{x[1]}{{{x[2]}}}'),'')[1],css)
    an=lambda t:re.sub(r'(animation:|,)(v|bl|in|dn|up) (?=[\d.]+s|linear)',r'\1h05-\2 ',t)
    css=an(css);m=an(m)
    css=re.sub(r'(\.k\d+:after\{animation:)([^}]*)',lambda x:x[1]+re.sub(r'(h05-(?:v|bl) [\d.]+s linear )([\d.]+)s',lambda y:f'{y[1]}{float(y[2])+SH:.3f}s',x[2]),css)
    css=re.sub(r'(h05-(?:dn|up) [^)]*\) )([\d.]+)s',lambda x:f'{x[1]}{float(x[2])+SH:.3f}s',css)
    def scope(t):
        t=re.sub(r'/\*.*?\*/','',t,flags=re.S)
        return re.sub(r'([^{}]+)\{([^{}]*)\}',lambda x:','.join('#h05 '+s.strip() for s in x[1].split(','))+'{'+x[2]+'}',t)
    mq=re.search(r'@media\(max-aspect-ratio:4/5\)\{((?:[^{}]*\{[^}]*\})*)\s*\}',css)
    body=css[:mq.start()]+css[mq.end():]
    css=scope(body)+'@media(max-aspect-ratio:4/5){'+scope(mq[1])+'}'+''.join(kf)
    sec=f'{S} #page section.page-section'
    chrome=f'''
/* ΑΡΧΙΚΗ 0.05: ΟΛΗ Η ΣΕΛΙΔΑ ΛΕΥΚΗ, ΜΑΖΙ ΜΕ ΤΙΣ ΜΠΑΡΕΣ ΤΟΥ BROWSER (23 DEC) */
html:not(#h1):not(#h2):not(#h3):not(:has(body.header--menu-open)){{background-color:#fff!important}}
html:not(#h1):not(#h2)::before{{background:#fff!important}}
html:not(#h1):not(#h2)::after,{S}::before{{filter:invert(1)}}
{S}::after{{background:rgba(255,255,255,.8)!important;outline-color:rgba(255,255,255,.8)!important}}
{S}:not(.header--menu-open),{S}:not(.header--menu-open) #siteWrapper{{background:#fff!important}}
{S}:not(.header--menu-open) #header{{background:#fff!important;-webkit-background-clip:text!important;background-clip:text!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}}
{S}:not(.header--menu-open) #siteWrapper>.cookie-banner-mount-point:empty{{background:#fff!important}}
{sec}{{display:block!important;position:relative;height:100vh!important;height:100svh!important;background:#fff!important}}
{sec} .section-background{{background:#fff!important}}
{sec} .fe-block{{display:block!important;visibility:visible!important;position:absolute!important;inset:0!important;transform:none!important;width:auto!important;height:auto!important;margin:0!important;z-index:1!important}}
{sec} .fe-block::before{{content:none!important}}
{sec} .fe-block :is(.sqs-block,.sqs-block-content,.sqs-code-container){{position:absolute!important;inset:0!important;width:100%!important;height:100%!important;margin:0!important;padding:0!important}}
{S}.header--menu-open #page::before{{background:rgba(11,11,11,.93)!important}}
@media(hover:none) and (pointer:coarse){{{S}.header--menu-open #page{{filter:blur(30px) brightness(.08)!important}}}}
#h05{{position:absolute;inset:0;overflow:hidden;background:#fff;color:#0B0B0B;font:300 15px/1.45 "Inter Tight",sans-serif;text-align:left;-webkit-font-smoothing:antialiased}}
#h05 *{{box-sizing:border-box;margin:0;padding:0}}#h05 a{{text-decoration:none}}
#h05 .sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}}
'''
    if L=='el': m=m.replace('ΔΕΙΤΕ ΤΑ ΕΡΓΑ','ΔΕΣ ΤΑ ΕΡΓΑ')
    return f'<meta name="theme-color" content="#FFFFFF"><style>{chrome}{css}</style><div id="h05">{m}</div>'
if __name__=='__main__':
    for L in ID:
        o=page(L);open(f'{D}/live-{L}.html','w').write(o);print(L,len(o))
