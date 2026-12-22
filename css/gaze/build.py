import re,sys
from gz import *
U=sys.argv[1] if len(sys.argv)>1 else '/gz/m/'
flg=open('../flg.svg').read()
enc=lambda s:'url("data:image/svg+xml,'+s.replace('%','%25').replace('#','%23').replace('<','%3C').replace('>','%3E').replace('"',"'").replace('\n','')+'")'
i=flg.index("<g transform='translate(750");j=flg.index("<path fill='#000' transform='translate(170");k=flg.index("viewBox='")
defs=flg[flg.index('<defs>'):i]
# το σήμα και το wordmark βγαίνουν αυτούσια από το επίσημο logo
mk=f"<svg xmlns='http://www.w3.org/2000/svg' preserveAspectRatio='none' viewBox='625.2 322.77 249.72 371.23'>{defs}{flg[i:j]}</svg>"
wd=f"<svg xmlns='http://www.w3.org/2000/svg' preserveAspectRatio='none' viewBox='194.25 758.8 1103.75 148.4'>{flg[j:]}"
import json
EY=json.load(open('eye.json'))
CSS=open('film.css').read()+f'.gzf{{--mk:{enc(mk)};--wd:{enc(wd)};--exd:calc(var(--c)*{EY[0]});--eyd:calc(var(--c)*{EY[1]})}}\n'
def page(l):
    h,k=film(l,U,'/contact' if l=='en' else '/el-contact')
    return '<style>'+CSS+k+'</style>\n'+h
SVGE='<svg width="0" height="0" style="position:absolute" aria-hidden="true"><clipPath id="gzE" clipPathUnits="objectBoundingBox"><path d="M0 .53C.2 .12 .36 0 .53 0 .72 0 .86 .16 1 .5 .84 .88 .68 1 .49 1 .3 1 .15 .86 0 .53z"/></clipPath></svg>'
def cap(l,pg=None):
    h,k=teaser(l,U,pg or ('/ai-productions' if l=='en' else '/el-ai-productions'))
    c=open('film.css').read();c=c[:c.index('/* φινάλε')]+c[c.index('.gzf .cta,'):];c=c.replace('html:has(.gzf){scroll-snap-type:y mandatory!important;background:#000!important}\n','')
    return '<style>'+c+open('teaser.css').read()+k+'</style>\n'+SVGE+h
if __name__=='__main__':
    for l in('en','el'):
        b=page(l);open(f'film-{l}.html','w').write(b)
        open(f't-{l}.html','w').write('<!doctype html><html lang="'+l+'"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link href="https://fonts.googleapis.com/css2?family=Inter+Tight:ital,wght@0,300;0,400;0,500;0,600;1,300&display=swap" rel="stylesheet"><style>body{margin:0}</style></head><body>'+b+'</body></html>')
        w=lambda x:'<!doctype html><html lang="'+l+'"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><link href="https://fonts.googleapis.com/css2?family=Inter+Tight:ital,wght@0,300;0,400;0,500;0,600;1,300&display=swap" rel="stylesheet"><style>body{margin:0}</style></head><body>'+x+'</body></html>'
        open(f'cap-{l}.html','w').write(cap(l));open(f'c-{l}.html','w').write(w(cap(l)));print(l,len(b),len(cap(l)))
