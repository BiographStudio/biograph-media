# v14 (23 Δεκ): το δεξί μάτι του Van Gogh γυρίζει, στους «Κανόνες της αίθουσας» ο κύκλος μένει ακίνητος. python3 v14.py <commit των gaze/k/eye-*.webp>
import re,sys
from v12 import one,D
K=sys.argv[1];H,F,B,N=5.,2.,4.6,5;C=H*N;p=lambda s:f'{s/C*100:.3f}%'   # κάθε χρώμα 5s όσο και κάθε κανόνας, μετάβαση 2s
CSS=f'''
/* V14 (23 DEC 2026): ΤΟ ΔΕΞΙ ΜΑΤΙ ΤΟΥ VAN GOGH ΓΥΡΙΖΕΙ. ΚΑΝΟΝΕΣ ΤΗΣ ΑΙΘΟΥΣΑΣ: ΑΚΙΝΗΤΟΣ ΚΥΚΛΟΣ, ΑΛΛΑΖΟΥΝ ΜΟΝΟ ΚΕΙΜΕΝΑ ΚΑΙ ΧΡΩΜΑ */
/* οι πινελιές της ίριδας γυρίζουν γύρω από την κόρη. Κόρη, λάμψη και βλέφαρο μένουν ακίνητα από πάνω */
.gzf .eye{{position:absolute;--es:calc(var(--cp)*60.4);width:var(--es);height:var(--es);left:calc(50% + var(--dx) - var(--es)/2);top:calc(50% + var(--dy) - var(--es)/2)}}
.gzf .eye .ew{{position:absolute;inset:0;overflow:hidden;-webkit-mask:radial-gradient(circle closest-side,#000 70.6%,transparent 81.9%);mask:radial-gradient(circle closest-side,#000 70.6%,transparent 81.9%)}}
.gzf .eye img{{position:absolute;max-width:none;margin:0}}
.gzf .eye .er1{{width:102.6%;height:102.6%;left:-8.21%;top:-10.18%;animation:gzeR 14s linear infinite;will-change:transform}}
.gzf .eye .es1{{inset:0;width:100%;height:100%}}
@keyframes gzeR{{to{{transform:rotate(360deg)}}}}
/* στη βουτιά συνεχίζει να γυρίζει και μεγαλώνει μαζί με τον πίνακα */
.gzf .dvx .eye{{--es:calc(var(--cp)*241.6);left:calc(var(--dx) - var(--es)/2);top:calc(var(--dy) - var(--es)/2);transform:scale(calc(var(--gs)/4));opacity:clamp(0,(12 - var(--gs))/3,1)}}
.gzf .dvx .eye img{{will-change:transform}}
/* ένας κύκλος για όλα τα μηνύματα, πάνω από το φόντο. Το φόντο έχει μία συνεχή περιστροφή και μόνο το χρώμα του αλλάζει: το νέο ανάβει πάνω στο παλιό, στην ίδια θέση */
.gzf .ho>.k{{transition:opacity .6s ease;box-shadow:0 0 calc(var(--c)*26) calc(var(--c)*4) #000}}
.gzf .ho .bgc .br{{animation:gzhR 150s linear infinite}}
@keyframes gzhR{{to{{transform:rotate(360deg)}}}}
.gzf .ho .bgc .i{{transition:none;opacity:0;visibility:hidden;animation:gzhC {C:g}s linear infinite}}
{''.join(f".gzf .ho .bgc .hb{n} .i{{animation-delay:{B+H*(n-1):g}s}}" for n in range(1,N))}
.gzf .ho .bgc .hb0 .i{{opacity:1;visibility:visible;animation-name:gzhA;animation-delay:{B-H+H:g}s}}
.gzf .ho .bgc .hb{N-1} .i{{animation-name:gzhZ}}
@keyframes gzhC{{0%{{opacity:0;visibility:visible;animation-timing-function:ease-in-out}}{p(F)},{p(H+F)}{{opacity:1;visibility:visible}}{p(H+F+.05)},100%{{opacity:0;visibility:hidden}}}}
@keyframes gzhA{{0%,{p(F)}{{opacity:1;visibility:visible}}{p(F+.05)},{p(C-H-.5)}{{opacity:0;visibility:hidden}}{p(C-H-.45)},100%{{opacity:1;visibility:visible}}}}
@keyframes gzhZ{{0%{{opacity:0;visibility:visible;animation-timing-function:ease-in-out}}{p(F)},{p(H)}{{opacity:1;visibility:visible;animation-timing-function:ease-in-out}}{p(H+F)},100%{{opacity:0;visibility:hidden}}}}
@media(min-width:768px){{.gzf .eye{{--es:calc(var(--cp)*95)}}.gzf .dvx .eye{{--es:calc(var(--cp)*380)}}}}
'''
def page(l):
    h=open(D+f'v13-page-{l}.txt').read();U=re.search(r'https://cdn[^"]*?/gaze/',h)[0];NU=re.sub(r'@[0-9a-f]{40}','@'+K,U)
    eye=f'<div class="eye" aria-hidden="true"><div class="ew"><img class="er1" src="{NU}k/eye-r.webp" alt="" decoding="sync"></div><img class="es1" src="{NU}k/eye-s.webp" alt="" decoding="sync"></div>'
    # hero: πάνω από τον πίνακα και το video του
    i=h.index('<div class="va">');j=h.index('</span>',i)+7;assert h[j:j+6]=='</div>';h=h[:j]+eye+h[j:]
    i=h.index('<div class="dvx">');j=h.index('<i class="k"></i>',i);h=h[:j]+eye+h[j:]
    # κύκλος πάνω από το φόντο
    k='<i class="k" style="opacity:var(--v108);transform:scale(1.05)"></i>';h=one(h,k,'')
    i=h.index('<div class="bgw"');m=re.search(r'<div class="tg"',h[i:]);j=i+m.start();b=h[i:j]
    im=re.findall(r'<div class="io" style="animation-delay:[^"]*"><picture class="br">(.*?)</picture></div>',b);assert len(im)==N
    im=[one(x,' style="opacity:1"','') for x in im]
    a=b.index('<div class="io"');z=b.rindex('</picture></div>')+16
    b=b[:a]+'<div class="br">'+''.join(f'<picture class="hb{n}">{x}</picture>' for n,x in enumerate(im))+'</div>'+b[z:]
    h=h[:i]+b+k.replace("1.05","1.035")+h[j:]
    h=one(h,'.gzf .bgc>div>div:not(.io){','.gzf .bgc>div>div{')
    e=h.index('</style>',h.index('/* V13'));h=h[:e]+CSS+h[e:]
    n=re.findall(r'@keyframes (\w+)',h);d={k for k in n if n.count(k)>1};assert d<={'gzL','gzT'},d
    return h
if __name__=='__main__':
    for l in('en','el'): x=page(l);open(D+f'v14-page-{l}.txt','w').write(x);print(l,len(x))
