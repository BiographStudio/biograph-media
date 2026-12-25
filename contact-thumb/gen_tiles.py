# Γύρος 2: 4 πλακίδια σε μία σειρά (WhatsApp, Κλήση, Email, Instagram), 3 εκδοχές. Πρωτότυπα, όχι live
import gen_live as g,gen_opts as o
IG='https://www.instagram.com/biographstudio/'
IC=[p.replace('<path ','<path pathLength="1" ') for p in o.IC[:3]]
IC[0]='<path pathLength="1" d="M21 11.6a8.6 8.6 0 0 1-12.5 7.7L3.6 20.6l1.4-4.700A8.600 8.600 0 1 1 21 11.600Z"/><path class="pt" d="M8.400 11.700h.01M12.400 11.700h.01M16.400 11.700h.01" stroke-width="1.700"/>'
IC.append('<rect pathLength="1" x="3.600" y="3.600" width="16.800" height="16.800" rx="4.800"/><circle pathLength="1" cx="12" cy="12" r="4"/><path class="pt" d="M16.800 7.200h.01" stroke-width="1.700"/>')
STOPS=['#c9fbee','#4fe0cf','#35c0ee','#2f93ff']
def items(l):
    h=o.links(l)+[IG];n=['WhatsApp',o.L[l]['c'],'Email','Instagram'];v=[o.L[l]['m'],o.N,o.E,'@biographstudio']
    return [(h[i],n[i],v[i],IC[i],'' if i in(1,2) else o.W) for i in range(4)]
def ico(p,s):return f'<svg class="ic" viewBox="0 0 24 24" fill="none" stroke="{s}" stroke-width="1.100" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{p}</svg>'
GR='<svg width="0" height="0" style="position:absolute" aria-hidden="true"><linearGradient id="ig" gradientUnits="userSpaceOnUse" x1="3" y1="3" x2="21" y2="21"><stop stop-color="#c9fbee"/><stop offset=".5" stop-color="#4fe0cf"/><stop offset="1" stop-color="#2290ff"/></linearGradient></svg>'
tx=lambda n,v:f'<b data-t="{n}">{n}</b><em>{v}</em>'
def V1(l):return '<nav class="x4 colr">'+''.join(f'<div class="r" style="{o.D(i)};--c:{STOPS[i]};--d:{3.5+i*.16:.2f}s"><a href="{h}" {w}>{ico(p,"currentColor")}{tx(n,v)}</a></div>' for i,(h,n,v,p,w) in enumerate(items(l)))+'</nav>'
def V2(l):return GR+f'<div class="r" style="{o.D(0)}"><nav class="x4 dock">'+''.join(f'<a href="{h}" {w}><s>{ico(p,"url(#ig)")}</s>{tx(n,v)}</a>' for h,n,v,p,w in items(l))+'</nav></div>'
def ring(i):
    a=['34 7 58 7','70 7 22 7','26 7 44 7 80 7']
    return f'<svg class="rg" viewBox="0 0 100 100" fill="none" stroke-width="1.500" stroke-linecap="round" aria-hidden="true"><linearGradient id="rg{i}" gradientUnits="userSpaceOnUse" x1="{-i*100}" y1="0" x2="{400-i*100}" y2="100"><stop stop-color="#d8fff1"/><stop offset=".34" stop-color="#4fe0cf"/><stop offset=".68" stop-color="#35bdf0"/><stop offset="1" stop-color="#2583ff"/></linearGradient>'+''.join(f'<rect class="k{k}" x="{1.5+k*7}" y="{1.5+k*7}" width="{97-k*14}" height="{97-k*14}" rx="{30-k*6}" stroke="url(#rg{i})" stroke-dasharray="{a[(k+i)%3]}" stroke-dashoffset="{(i*31+k*47)%90}"/>' for k in range(1))+'</svg>'
def V3(l):return '<nav class="x4 rin">'+''.join(f'<div class="r" style="{o.D(i)}"><a href="{h}" {w}><s>{ring(i)}{ico(p,"#f7f6f3")}</s>{tx(n,v)}</a></div>' for i,(h,n,v,p,w) in enumerate(items(l)))+'</nav>'
CSS='''
/* γύρος 3: χωρίς μοβ, ένα περίγραμμα */
/* 4 ΣΕ ΜΙΑ ΣΕΙΡΑ */
.x4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin-top:40px;width:min(calc(87.5vw - 64px - 40px - min(100svh - max(96px,14svh) - 9svh,820px)*.644),760px)}
.x4 a{-webkit-tap-highlight-color:transparent}.x4 s{text-decoration:none}
.x4 b{display:grid;font-size:18px;font-weight:400;letter-spacing:-.01em;color:#f7f6f3}.x4 b::after{content:attr(data-t);height:0;overflow:hidden;visibility:hidden;font-weight:600}
.x4 em{margin-top:4px;font-size:12.5px;font-weight:300;color:#a3a29d;white-space:nowrap}
.x4 .ic{display:block;overflow:visible}
@media(hover:hover){.x4 a:hover b{font-weight:600}}
/* 1 ΤΑ ΧΡΩΜΑΤΑ */
.colr a{position:relative;display:grid;grid-template-rows:1fr auto auto;height:148px;padding:16px;border-radius:12px;background:#17181a;color:var(--c);overflow:hidden}
.colr a::before{content:"";position:absolute;inset:0;background:var(--c);opacity:0;transition:opacity .45s}
.colr a>*{position:relative}.colr .ic{width:34px;height:34px;margin:-2px 0 0 -3px}
.colr .ic>:not(.pt){stroke-dasharray:1;stroke-dashoffset:1;transition:stroke-dashoffset 1.5s cubic-bezier(.5,0,.2,1) var(--d)}
.colr .pt{opacity:0;transition:opacity .5s calc(var(--d) + 1.1s)}
:is(.fp:has(.q:active),.fp:has(#fpr:checked)) .colr .ic>*{stroke-dashoffset:0;opacity:1}
.colr b,.colr em,.colr .ic{transition:color .35s}
.colr a:active::before{opacity:1}.colr a:active :is(b,em,.ic){color:#0b0b0b}
@media(hover:hover){.colr a:hover::before{opacity:1}.colr a:hover :is(b,em,.ic){color:#0b0b0b}}
/* 2 ΤΟ DOCK */
.dock{gap:6px;padding:16px 10px 16px;border-radius:24px;background:rgba(255,255,255,.07);box-shadow:inset 0 0 0 1px rgba(236,235,231,.09);justify-items:stretch}
.dock a{display:grid;justify-items:center;text-align:center;min-width:0}
.dock s{display:grid;place-items:center;width:76px;height:76px;margin-bottom:12px;border-radius:18px;background:#0b0b0b;transform-origin:50% 100%;transition:transform .38s cubic-bezier(.2,.8,.2,1)}
.dock .ic{width:38px;height:38px}
.dock b{justify-items:center;font-size:16px}
.dock a:active s{transform:scale(.94)}
@media(hover:hover){.dock a:hover s{transform:translateY(-4px) scale(1.28)}.dock a:hover+a s,.dock a:has(+a:hover) s{transform:scale(1.1)}}
/* 3 ΜΙΚΡΑ ΑΠΟΤΥΠΩΜΑΤΑ */
.rin{gap:14px}
.rin a{display:block}.rin s{position:relative;display:grid;place-items:center;width:min(100%,124px);aspect-ratio:1;margin-bottom:16px}
.rin .rg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}.rin .ic{position:relative;width:36%;height:36%}
.rin .k1{opacity:.75}.rin .k2{opacity:.45}
.rin .k0{animation:rA 7s ease-in-out infinite alternate}.rin .k1{animation:rB 8.5s ease-in-out infinite alternate}.rin .k2{animation:rA 6s ease-in-out infinite alternate-reverse}
@keyframes rA{to{stroke-dashoffset:-46px}}@keyframes rB{to{stroke-dashoffset:120px}}
.rin s{transition:transform .5s cubic-bezier(.2,.8,.2,1)}.rin a:active s{transform:scale(.94)}
@media(hover:hover){.rin a:hover s{transform:scale(1.06)}}
@media(max-width:1300px) and (min-width:768px){.x4 em{display:none}.colr a{height:128px;padding:13px}.x4 b{font-size:15px}.dock s{width:min(100%,64px);height:auto;aspect-ratio:1;border-radius:16px}.dock{padding:12px 8px}}
@media(max-width:767px),(orientation:portrait){
.x4{width:100%;margin-top:28px;gap:8px}.x4 em{display:none}.x4 b{font-size:13.5px;letter-spacing:-.015em}
.colr a{height:92px;padding:12px 0 11px;justify-items:center}.colr .ic{width:30px;height:30px;margin:2px 0 0}.colr b{justify-items:center}
.dock{gap:0;padding:12px 6px 12px;border-radius:22px}.dock s{width:58px;height:58px;border-radius:15px;margin-bottom:8px}.dock .ic{width:30px;height:30px}
.rin{gap:12px}.rin b{justify-items:center}.rin s{margin:0 auto 10px}.rin .rg{stroke-width:1.9}
}
@media(min-width:600px) and (orientation:portrait){.x4 b{font-size:17px}.colr a{height:124px;padding:18px 0 16px}.dock s{width:76px;height:76px}.dock .ic{width:38px;height:38px}}
@media(max-width:767px) and (max-height:759px){.v3 .fp .q{--qt:translateX(50%) scale(.66)!important}}
@media(max-width:767px) and (min-height:760px){.fp .q{--qt:translateX(50%) scale(.72)!important}}
'''
def doc(k,l):
    s=o.doc(3,l);i=s.index('<svg width="0" height="0" style="position:absolute"');j=s.index('</nav>',i)+6
    s=s[:i]+[V1,V2,V3][k-1](l)+s[j:];i=s.index('</style>');return s[:i]+CSS+s[i:]
R=[('Τα χρώματα','Το τελευταίο πλακίδιο έγινε γαλάζιο. Τα τέσσερα πηγαίνουν τώρα ομαλά από τον αφρό στο τιρκουάζ, στο γαλανό και στο μπλε.'),('Ένα περίγραμμα','Μία μόνο γραμμή γύρω από κάθε εικονίδιο, που κυλά αργά όπως στον αντίχειρα. Ίδια χρώματα, χωρίς μοβ.')]
if __name__=='__main__':
    n='ac'
    for k in(1,2):
        for l in('el','en'):open(f'site5/{n[k-1]}-{l}.html','w').write(doc((1,3)[k-1],l))
    s=''.join(f'<section id="{n[k-1]}"><div class="t"><h2>{k}. {a}</h2><p>{b}</p><nav><a href="{n[k-1]}-el.html">Δοκίμασέ το</a><a href="{n[k-1]}-en.html">Αγγλικά</a></nav></div><iframe src="{n[k-1]}-el.html#on" title="{a}" loading="lazy"></iframe></section>' for k,(a,b) in enumerate(R,1))
    x=open('site3/index.html').read();i=x.index('<h1>');x=x[:i]+'<h1>Χωρίς μοβ, σε δύο εκδοχές</h1>'+s+'</body></html>'
    x=x.replace('Three ways to show contact details on a studio contact page, each running live in a large frame: lines that unroll from a thumbprint, a segmented switch, and three tiles.','Two versions of a row of four contact tiles on a studio contact page, each running live in a large frame: sea coloured tiles, and icons with one moving outline.')
    open('site5/index.html','w').write(x)
