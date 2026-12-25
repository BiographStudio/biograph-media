# 3 τρόποι για τα στοιχεία επικοινωνίας (πρωτότυπα, όχι live)
import re,gen_live as g,urllib.parse
q=lambda s:urllib.parse.quote(s,safe='')
N='+30 693 6678106';E='info@studiobiograph.com'
L={'el':dict(m='Μήνυμα',c='Κλήση',e='Email',b=['ΣΤΕΙΛΕ ΜΗΝΥΜΑ','ΚΑΛΕΣΕ ΜΑΣ','ΓΡΑΨΕ ΜΑΣ'],a='Τρόπος επικοινωνίας'),'en':dict(m='Message',c='Call',e='Email',b=['Send a message','Call us','Write to us'],a='How to get in touch')}
def links(l):
    t=g.T[l];return [f'https://wa.me/306936678106?text={q(t["m"])}','tel:+306936678106',f'mailto:{E}?subject={q(t["sub"])}&amp;body={q(t["m"])}']
D=lambda i:f'transition-delay:{3.3+i*.16:.2f}s'
W='target="_blank" rel="noopener"'
def A(l):
    t,h=L[l],links(l);v=['WhatsApp',N,E]
    return '<nav class="ln">'+''.join(f'<a href="{h[i]}" {W if i==0 else ""} style="--d:{3.1+i*.18:.2f}s"><span class="r" style="{D(i+1)}"><b>{[t["m"],t["c"],t["e"]][i]}</b><em data-t="{v[i]}">{v[i]}</em></span></a>' for i in range(3))+'</nav>'
def B(l):
    t,h=L[l],links(l);n=['WhatsApp',t['c'],'Email'];v=[N,N,E]
    return f'<div class="sw"><div class="sg r" style="{D(0)}" role="radiogroup" aria-label="{t["a"]}">'+''.join(f'<input type="radio" name="w" id="w{i}"{" checked" if i==0 else ""}><label for="w{i}" data-t="{n[i]}">{n[i]}</label>' for i in range(3))+f'<u></u></div><div class="vl r" style="{D(1)}">'+''.join(f'<span class="x{i}">{v[i]}</span>' for i in range(3))+f'</div><div class="go r" style="{D(2)}">'+''.join(f'<a class="x{i}" href="{h[i]}" {W if i==0 else ""}>{t["b"][i]}</a>' for i in range(3))+'</div></div>'
IC=['<path d="M21 11.6a8.6 8.6 0 0 1-12.5 7.7L3.6 20.6l1.4-4.7A8.6 8.6 0 1 1 21 11.6Z"/><path d="M8.4 11.7h.01M12.4 11.7h.01M16.4 11.7h.01" stroke-width="1.7"/>','<path d="M6.2 3.6 9 4.1l1.3 4-2 1.7a13 13 0 0 0 5.9 5.9l1.7-2 4 1.3.5 2.8c0 1.4-1.2 2.6-2.6 2.5C10.300 19.700 4.300 13.700 3.700 6.200 3.600 4.800 4.800 3.600 6.200 3.600Z"/>','<path d="M3.500 5.800h17v12.400h-17z"/><path d="m3.800 6.200 8.200 7 8.200-7"/>']
def C(l):
    t,h=L[l],links(l);n=['WhatsApp',t['c'],'Email'];v=[t['m'],N,E]
    return '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><linearGradient id="ig" gradientUnits="userSpaceOnUse" x1="3" y1="3" x2="21" y2="21"><stop stop-color="#c9fbee"/><stop offset=".5" stop-color="#4fe0cf"/><stop offset="1" stop-color="#2290ff"/></linearGradient></svg><nav class="tl">'+''.join(f'<div class="r" style="{D(i)}"><a href="{h[i]}" {W if i==0 else ""}><svg viewBox="0 0 24 24" fill="none" stroke="url(#ig)" stroke-width="1.1" stroke-linecap="round" stroke-linejoin="round">{IC[i]}</svg><b data-t="{n[i]}">{n[i]}</b><em>{v[i]}</em></a></div>' for i in range(3))+'</nav>'
CSS='''html,body{margin:0;background:#0b0b0b;height:100%}*{box-sizing:border-box}
.hd{position:absolute;z-index:5;left:64px;right:64px;top:0;height:44px;display:flex;align-items:center;justify-content:space-between}.hd img{display:block;height:16px}.hd i{width:22.5px;height:6px;border:solid #fff;border-width:1px 0}
@media(max-width:767px){.hd{left:20px;right:20px;height:48px}.hd img{height:13px}}
.fp em,.fp b{font-style:normal;font-weight:inherit}
/* 1 ΟΙ ΓΡΑΜΜΕΣ */
.ln{--ph:min(100svh - max(96px,14svh) - 9svh,820px);--w:calc(87.5vw - var(--ph)*.644 - 64px + 6px);margin-top:36px}
.ln a{position:relative;display:block;height:58px}
.ln a::before{content:"";position:absolute;left:0;top:0;height:1px;width:var(--w);background:linear-gradient(to left,transparent,var(--c) 5%,var(--c) 40%,rgba(236,235,231,.22));transform:scaleX(0);transform-origin:100% 0;transition:transform 1.7s cubic-bezier(.5,0,.1,1) var(--d)}
.ln a:nth-child(1){--c:#4fe0cf}.ln a:nth-child(2){--c:#2fb0ee}.ln a:nth-child(3){--c:#3f7bff}
:is(.fp:has(.q:active),.fp:has(#fpr:checked)) .ln a::before{transform:none}
.ln span{display:grid;grid-template-columns:128px 1fr;align-items:center;height:100%}
.ln b{font-size:15px;font-weight:300;color:#8c8b87}.ln em{display:grid;justify-self:start;font-size:22px;font-weight:300;letter-spacing:-.01em;color:#f7f6f3}
.ln em::after,.sg label::after,.tl b::after{content:attr(data-t);height:0;overflow:hidden;visibility:hidden;font-weight:600}
@media(hover:hover){.ln a:hover em{font-weight:600}}
/* 2 Ο ΔΙΑΚΟΠΤΗΣ */
.sw{margin-top:36px;max-width:440px}
.sg{position:relative;display:grid;grid-template-columns:repeat(3,1fr);height:46px;border-radius:3px;background:rgba(236,235,231,.09)}
.sg input{position:absolute;opacity:0;width:1px;height:1px;margin:0}
.sg label{position:relative;z-index:1;display:grid;place-content:center;justify-items:center;font-size:15px;font-weight:300;color:#cfcdc7;cursor:pointer;transition:color .35s;-webkit-tap-highlight-color:transparent}
.sg input:checked+label{color:#0b0b0b;font-weight:600}
.sg u{position:absolute;left:3px;top:3px;bottom:3px;width:calc((100% - 6px)/3);border-radius:2px;background:#ecebe7;transition:transform .5s cubic-bezier(.3,.8,.2,1)}
.sg:has(#w1:checked) u{transform:translateX(100%)}.sg:has(#w2:checked) u{transform:translateX(200%)}
.sg:has(:focus-visible){outline:1px solid #ecebe7;outline-offset:3px}
.vl,.go{display:grid}.vl>*,.go>*{grid-area:1/1;opacity:0;visibility:hidden;transform:translateY(8px);transition:opacity .4s,transform .5s cubic-bezier(.2,.7,.2,1),visibility 0s .4s,background .35s}
.vl{margin-top:26px;font-size:clamp(24px,2.1vw,32px);font-weight:300;line-height:1.2;letter-spacing:-.02em}
.go{margin-top:24px}.go a{display:flex;align-items:center;justify-content:center;height:46px;border:1px solid rgba(236,235,231,.34);border-radius:3px;background:rgba(236,235,231,.06);font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#ecebe7}
.sw:has(#w0:checked) .x0,.sw:has(#w1:checked) .x1,.sw:has(#w2:checked) .x2{opacity:1;visibility:visible;transform:none;transition-delay:.12s,.12s,0s,0s}
@media(hover:hover){.go a:hover{background:#ecebe7;color:#0b0b0b;font-weight:600}}
/* 3 ΤΑ ΠΛΑΚΙΔΙΑ */
.tl{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-top:36px}
.tl a{display:grid;align-content:space-between;height:136px;padding:16px;border-radius:10px;background:#19191b;transition:background .35s}
.tl svg{width:30px;height:30px;margin:-2px 0 0 -3px}.tl b{display:grid;margin-top:auto;font-size:19px;font-weight:400;letter-spacing:-.01em}.tl a{grid-template-rows:1fr auto auto}.tl em{margin-top:3px;font-size:13px;font-weight:300;color:#a3a29d;white-space:nowrap}
@media(hover:hover){.tl a:hover{background:#26262a}.tl a:hover b{font-weight:600}}
@media(max-width:1240px) and (min-width:768px){.tl em{font-size:11px;letter-spacing:-.01em}.tl a{padding:12px}.tl{gap:8px}.ln em{font-size:19px}.ln span{grid-template-columns:92px 1fr}}
@media(max-width:767px),(orientation:portrait){
.ln{--w:100%;margin-top:22px}.ln a{height:50px}.ln a::before{transform-origin:50% 0;background:linear-gradient(90deg,transparent,var(--c) 30%,var(--c) 70%,transparent)}.ln span{grid-template-columns:1fr auto}.ln em{font-size:19px;justify-self:end;justify-items:end}
.sw{margin-top:24px;max-width:none}.vl{margin-top:20px;font-size:26px}.go{margin-top:18px}
.tl{margin-top:26px;gap:8px}.tl a{height:104px;padding:13px}.tl em{display:none}.tl b{font-size:16px}
.fp .tx{bottom:26px}
}
@media(max-width:767px) and (max-height:759px){.fp .q{--qt:translateX(50%) scale(.5)!important;top:72px!important}.v3 .fp .q{--qt:translateX(50%) scale(.58)!important}}
@media(max-width:767px) and (min-height:760px){.fp .q{--qt:translateX(50%) scale(.62)!important}}
'''
def doc(k,l):
    p=g.page(l);p=p.replace('html body#collection-'+g.CID[l],'x-x')
    i=p.index('<div class="b3">');j=p.index('</div></div></div></div></div>',i)
    p=p[:i]+[A,B,C][k-1](l)+p[j+6:]
    st=p.index('<style>');en=p.index('</style>')
    return f'''<!DOCTYPE html><html lang="{l}"><head><meta charset="utf-8"><title>Contact, {k}</title><meta name="claude:search" content="A dark full screen contact page prototype with a thumbprint that wakes in sea colours when touched and then shows ways to get in touch."><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;600&display=swap">{p[st:en]}{CSS}</style></head><body class="v{k}"><header class="hd"><img src="wm-w.svg" alt="Studio Biograph"><i></i></header>{p[en+8:]}<script>if(location.hash=='#on')setTimeout(()=>document.getElementById('fpr').checked=true,900)</script></body></html>'''
R=[('Οι γραμμές του','Τρεις από τις γραμμές του αποτυπώματος ξετυλίγονται και γίνονται οι τρόποι να μας βρεις. Καθόλου κουμπιά: πατάς το ίδιο το στοιχείο. Κάθε πληροφορία φαίνεται μία φορά.'),('Ο διακόπτης','Διαλέγεις πρώτα πώς θέλεις να μιλήσουμε. Βλέπεις μόνο το στοιχείο που χρειάζεσαι και ένα κουμπί. Πάτησε τις τρεις επιλογές για να το δεις να αλλάζει.'),('Τα πλακίδια','Όπως στην κάρτα μιας επαφής στο iPhone: εικονίδιο, όνομα και στοιχείο σε ένα κομμάτι. Στο κινητό μένουν μόνο εικονίδιο και όνομα.')]
if __name__=='__main__':
    for k in(1,2,3):
        for l in('el','en'):open(f'site3/{k}-{l}.html','w').write(doc(k,l))
    s=''.join(f'<section id="tropos-{k}"><div class="t"><h2>{k}. {a}</h2><p>{b}</p><nav><a href="{k}-el.html">Δοκίμασέ το</a><a href="{k}-en.html">Αγγλικά</a></nav></div><iframe src="{k}-el.html#on" title="{a}" loading="lazy"></iframe></section>' for k,(a,b) in enumerate(R,1))
    open('site3/index.html','w').write(f'''<!DOCTYPE html><html lang="el"><head><meta charset="utf-8"><title>Contact, 3 τρόποι επικοινωνίας</title><meta name="claude:search" content="Three ways to show contact details on a studio contact page, each running live in a large frame: lines that unroll from a thumbprint, a segmented switch, and three tiles. Greek and English prototypes."><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;600&display=swap"><style>
*{{box-sizing:border-box;margin:0}}body{{background:#ecebe7;color:#0b0b0b;font:300 18px/1.5 "Inter Tight",system-ui,sans-serif;padding-bottom:64px}}
h1{{padding:72px 64px 0;font-size:clamp(38px,5.4vw,84px);font-weight:300;line-height:1.02;letter-spacing:-.035em;text-wrap:balance}}
section{{padding:88px 64px 0}}.t{{display:grid;grid-template-columns:1fr minmax(0,520px);gap:16px 40px;margin-bottom:28px}}h2{{font-size:clamp(30px,3.2vw,48px);font-weight:300;line-height:1.05;letter-spacing:-.03em}}p{{color:#5c5b57;text-wrap:pretty}}
.t nav{{grid-column:2;display:flex;gap:28px}}.t a{{color:#0b0b0b;text-decoration:none;font-weight:400;padding:10px 0}}.t a:hover{{font-weight:600}}
iframe{{display:block;width:100%;height:min(86vh,860px);min-height:640px;border:0;border-radius:3px;background:#0b0b0b}}
@media(max-width:767px){{h1{{padding:44px 20px 0}}section{{padding:64px 0 0}}.t{{display:block;padding:0 20px}}.t p{{margin-top:12px;font-size:17px}}.t nav{{margin-top:8px}}iframe{{height:86svh;border-radius:0}}}}
</style></head><body><h1>Πώς θα μας βρίσκουν</h1>{s}</body></html>''')
