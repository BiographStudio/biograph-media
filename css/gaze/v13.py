# v13 (23 Δεκ): φινάλε «Η ίριδα ανατέλλει», ίδιος πίνακας την ίδια στιγμή σε ίριδα, σήμα και wordmark. python3 v13.py <commit των gaze/k/f-*.webp>
import re,sys
from v12 import one,D
K=sys.argv[1]
# σειρά με καθαρή αντίθεση χρώματος, και η γωνία που φέρνει το πιο έντονο τόξο κάθε ίριδας πάνω (από fill.py)
P=[(436532,200,32),(45434,1,75),(435809,144,219),(8987,198,292),(435844,183,167),(435868,87,120)]   # πίνακας, κινητό, desktop
T,F,H,B=5.0,2.0,5.0,2.2;C=H*len(P);p=lambda s:f'{s/C*100:.3f}%'   # F μετάβαση, H κάθε χρώμα, B αναμονή πριν αλλάξει το πρώτο
CSS=f'''
/* V13 (23 DEC 2026): ΦΙΝΑΛΕ «Η ΙΡΙΔΑ ΑΝΑΤΕΛΛΕΙ». ΙΡΙΔΑ, ΣΗΜΑ ΚΑΙ WORDMARK ΑΛΛΑΖΟΥΝ ΜΑΖΙ, ΜΕ ΧΡΩΜΑΤΑ ΑΠΟ ΤΟΥΣ ΠΙΝΑΚΕΣ */
/* τρεις στοίβες με τους ίδιους έξι πίνακες, ίδια keyframes και ίδιους χρόνους. Το επόμενο χρώμα ανάβει πάνω από το προηγούμενο, άρα ποτέ δεν σκοτεινιάζει ανάμεσα */
.gzf .fin{{--mw:min(246px,59.8vw);--q:max(330vw,190svh);--cy:calc(56svh + var(--q)*.1855)}}
.gzf .fin .lk{{top:21svh}}
.gzf .cy,.gzf .cy>div,.gzf .cy i{{position:absolute;inset:0}}
.gzf .cy{{transition:display .5s allow-discrete}}
.gzf .cy img{{position:absolute;inset:0;width:100%;height:100%;max-width:none;object-fit:cover;margin:0;aspect-ratio:auto;filter:none;opacity:0;visibility:hidden;animation:gzfC {C:g}s linear infinite;will-change:opacity}}
{''.join(f".gzf .cy i:nth-child({n+1}) img{{animation-delay:{B+H*n:g}s}}" for n in range(1,len(P)))}
.gzf .cy i:first-child img{{opacity:1;visibility:visible;animation-name:gzfA;animation-delay:{B:g}s}}
@keyframes gzfC{{0%{{opacity:0;visibility:visible;animation-timing-function:ease-in-out}}{p(F)}{{opacity:1;visibility:visible}}{p(H)}{{opacity:1;visibility:visible}}{p(H+F)}{{opacity:1;visibility:visible}}{p(H+F+.05)},100%{{opacity:0;visibility:hidden}}}}
@keyframes gzfA{{0%,{p(H+F)}{{opacity:1;visibility:visible}}{p(H+F+.05)},{p(C-1)}{{opacity:0;visibility:hidden}}{p(C-.95)},100%{{opacity:1;visibility:visible}}}}
@keyframes gzfZ{{0%{{opacity:0;visibility:visible;animation-timing-function:ease-in-out}}{p(F)},{p(H)}{{opacity:1;visibility:visible;animation-timing-function:ease-in-out}}{p(H+F)},100%{{opacity:0;visibility:hidden}}}}
.gzf .cy i:last-child img{{animation-name:gzfZ}}
/* ίριδα: ανεβαίνει, γυρίζει αργά, σβήνει στο μαύρο με ντεγκραντέ από πάνω (όχι mask, ελαφρύτερο στο iPhone) */
.gzf .ir{{position:absolute;left:50%;top:var(--cy);width:var(--q);height:var(--q);margin:calc(var(--q)/-2) 0 0 calc(var(--q)/-2);opacity:var(--z);transform:translateY(calc((1 - var(--z))*30svh));transition:opacity 1.4s ease 2.5s,transform 2.2s cubic-bezier(.16,.7,.2,1) 2.4s}}
.gzf .ir .cy>div{{animation:gzfQ 26s ease-in-out infinite alternate;will-change:transform}}
.gzf .ir:after{{content:"";position:absolute;inset:-22%;background:radial-gradient(circle calc(var(--q)*.5),transparent 40%,rgba(0,0,0,.28) 45%,rgba(0,0,0,.75) 52%,#000 59%)}}
.gzf .ir i{{transform:rotate(var(--a))}}
@keyframes gzfQ{{from{{transform:rotate(-20deg)}}to{{transform:rotate(20deg)}}}}
/* σήμα και wordmark: το ίδιο τόξο της ίριδας, κυλά αργά */
.gzf .mp,.gzf .wo{{background:none}}
.gzf .mp .cy>div{{left:-60%;right:-60%;animation:gzfN 26s ease-in-out infinite alternate}}
.gzf .wo .cy>div{{left:-12%;right:-12%;animation:gzfO 26s ease-in-out infinite alternate}}
@keyframes gzfN{{from{{transform:translateX(20%)}}to{{transform:translateX(-20%)}}}}
@keyframes gzfO{{from{{transform:translateX(8%)}}to{{transform:translateX(-8%)}}}}
/* κείμενο μέσα στην κόρη, το CTA τελευταίο με πλαίσιο από φως */
.gzf .fin .fx{{top:calc(56svh + 64px);transition-delay:3.7s;pointer-events:none}}
.gzf .fin .fx h2{{font-size:31px;max-width:240px;margin:0 auto 40px}}
.gzf .fin .cta{{pointer-events:auto;border-color:transparent;background:none;-webkit-backdrop-filter:none;backdrop-filter:none;color:#F7F6F3!important}}
.gzf .fin .cta span{{opacity:var(--z);transition:opacity .7s ease 4.8s}}.gzf .fin .cta span+span{{opacity:0;transition:opacity .35s}}
.gzf .fin .cta:before{{content:"";position:absolute;inset:-1px;border-radius:3px;pointer-events:none;border:1.3px solid #fff6e6;box-shadow:0 0 5px rgba(255,232,196,.75),0 0 14px rgba(255,214,150,.42),0 0 30px rgba(255,200,120,.2),inset 0 0 5px rgba(255,232,196,.5),inset 0 0 14px rgba(255,214,150,.2);opacity:var(--z);transition:opacity .8s ease 5.4s}}
.gzf .fin .fr{{position:absolute;inset:-1px;width:calc(100% + 2px);height:calc(100% + 2px);overflow:visible;pointer-events:none}}
.gzf .fin .fr rect{{x:.65px;y:.65px;width:calc(100% - 1.3px);height:calc(100% - 1.3px);rx:3px;fill:none;stroke:#fff6e6;stroke-width:1.3;stroke-dasharray:1 1.1;stroke-dashoffset:calc(1.04 - var(--z)*1.04);transition:stroke-dashoffset 1.3s cubic-bezier(.45,.05,.3,1) 4.3s}}
@media(hover:hover){{.gzf .fin .cta:hover{{background:#fff6e6;color:#0B0B0B!important}}.gzf .fin .cta:hover span{{opacity:0;transition-delay:0s}}.gzf .fin .cta:hover span+span{{opacity:1}}}}
@media(min-width:768px){{.gzf .fin{{--q:200svh;--mw:min(264px,35.2svh);--cy:calc(58svh + var(--q)*.1855)}}.gzf .fin .lk{{top:18svh}}.gzf .ir i{{transform:rotate(var(--b))}}.gzf .fin .fx{{top:66svh}}.gzf .fin .fx h2{{font-size:34px;max-width:270px;margin-bottom:32px}}}}
'''
def page(l):
    h=open(D+f'v12-page-{l}.txt').read();U=re.search(r'https://cdn[^"]*?/gaze/',h)[0];NU=re.sub(r'@[0-9a-f]{40}','@'+K,U)
    st=lambda f:'<div class="cy" style="display:var(--v117)"><div>'+''.join(f(i,a,b) for i,a,b in P)+'</div></div>'
    iris=st(lambda i,a,b:f'<i style="--a:{a}deg;--b:{b}deg"><picture><source media="(min-width:768px)" srcset="{U}d/{i}-i.webp"><img src="{U}m/{i}-i.webp" alt="" decoding="sync"></picture></i>')
    fill=st(lambda i,a,b:f'<i><img src="{NU}k/f-{i}.webp" alt="" decoding="sync"></i>')
    # ο Kandinsky ανέβηκε αργότερα από τους άλλους: η διεύθυνσή του υπάρχει ήδη στη σελίδα
    KU=re.search(r'https://cdn[^"]*?/gaze/(?=m/8987-i)',h)[0];iris=iris.replace(U+'m/8987',KU+'m/8987').replace(U+'d/8987',KU+'d/8987')
    h=one(h,'<div class="fo"><div class="slw">','<div class="fo"><div class="ir">'+iris+'</div><div class="slw">')
    for a,b in (('<div class="mp">','</div>'),('aria-label="BIOGRAPH">','</span>')):
        assert h.count(a)==1;i=h.index(a)+len(a);j=h.index(b,i);h=h[:i]+(fill if b=='</div>' else fill.replace('<div','<span').replace('</div>','</span>').replace('class="cy" style="display:var(--v117)"','class="cy" style="display:var(--v117)"'))+h[j:]
    i=h.index('<div class="fx">');j=h.index('</a>',i);h=h[:j]+'<svg class="fr" aria-hidden="true"><rect pathLength="1"/></svg>'+h[j:]
    # οι ίριδες της μαύρης τρύπας σβήνουν όταν κλείσουν τα βλέφαρα, για τη μνήμη του iPhone
    h=one(h,'94.000%{','94.000%{--w6:none;');h=one(h,'100%{--w7:none;--w8:0;','100%{--w7:none;--w8:0;');a=h.index('@keyframes gzV{');b=h.index('\n',a);k=h[a:b];z=k.index('}100%{');k=k[:z]+one(k[z:],'--w6:block','--w6:none');h=h[:a]+k+h[b:]
    css=CSS.replace('.cy>div','.cy>*')
    e=h.index('</style>',a);return h[:e]+css+h[e:]
for l in('en','el'): x=page(l);n=re.findall(r'@keyframes (\w+)',x);d={k for k in n if n.count(k)>1};assert d<={'gzL','gzT'},d;open(D+f'v13-page-{l}.txt','w').write(x);print(l,len(x))
