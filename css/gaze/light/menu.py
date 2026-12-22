import re
c=open('/root/w/custom357.css').read()
EL=[]
for s,b in re.findall(r'([^{}]+)\{([^{}]*)\}',c):
    if 'content:"Έργα"' in b: EL+=re.findall(r'collection-([0-9a-f]{24})',s)
EL=sorted(set(EL))+['6b2a7b82d99b3176bd1d06ee']
I='html body:not(#zz1):not(#zz2) .header .header-menu .header-menu-nav-wrapper .header-menu-nav-item'
A='.header-menu-nav-item'
isel='html body:not(#zz1):not(#zz2):is('+','.join('.collection-'+x for x in EL)+') .header .header-menu .header-menu-nav-wrapper '+A
def css():
    n=f'{I}:nth-child(25),{I}:nth-child(26)'
    a=f'{I}:nth-child(25) a,{I}:nth-child(26) a'
    return f'''
/* ΜΕΝΟΥ: AI PRODUCTIONS ΚΑΤΩ ΑΠΟ ΤΟ CAPABILITIES (22 DEC 2026) */
{I}:nth-last-child(2) {{ margin-bottom: 40px !important; }}
{n} {{ display: block !important; position: absolute !important; z-index: 6; left: 0; right: auto; bottom: 2px; top: auto; width: auto !important; margin: 0 !important; padding: 0 !important; grid-row-start: 3 !important; grid-row-end: 4 !important; grid-column-start: 1 !important; grid-column-end: 6 !important; }}
{I}:nth-child(26) {{ display: none !important; }}
{isel}:nth-child(25) {{ display: none !important; }}
{isel}:nth-child(26) {{ display: block !important; }}
{a} {{ display: block !important; padding: 8px 14px 8px 42px !important; font-size: 21px !important; line-height: 24px !important; font-weight: 300; letter-spacing: -.01em; color: #ecebe7 !important; white-space: nowrap; }}
{I}:nth-child(25) a:hover,{I}:nth-child(26) a:hover {{ font-weight: 600; }}
.header--menu-open {A}:nth-child(25),.header--menu-open {A}:nth-child(26) {{ transition-delay: .25s !important; }}
@media screen and (min-width: 768px) {{
{I}:nth-last-child(2) {{ margin-bottom: 46px !important; }}
{a} {{ padding-left: 50px !important; font-size: 26px !important; line-height: 30px !important; }}
}}
'''
if __name__=='__main__':
    print(len(EL),EL);open('/root/w/menu.css','w').write(css())
    it=lambda u:f'<div class="container header-menu-nav-item header-menu-nav-item--external"> <a href="{u}">AI Productions</a> </div>'
    import sys
    for f in sys.argv[1:]:
        h=open(f'/root/w/{f}.html').read();j=h.index('header-menu-nav-list');q=[m.start() for m in re.finditer(r'<div class="container header-menu-nav-item',h[j:])]
        assert len(q)==33,len(q);k=j+q[24]
        h=h[:k]+it('/ai-productions')+it('/el-ai-productions')+h[k:]
        h=h.replace('</body>','<style>'+css()+'</style></body>')
        d,_,b=f.rpartition('/');open(f'/root/w/gz/mt-{b}.html','w').write(h)
