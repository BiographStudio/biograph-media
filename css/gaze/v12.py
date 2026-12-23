# v12 (23 Δεκ): πάνω στα v11. python3 v12.py
import re,math
D=__file__.rsplit('/',1)[0]+'/live/'
def one(h,a,b,n=1):
    assert h.count(a)==n,(h.count(a),a[:90]);return h.replace(a,b)
VA=[float(x) for x in '0.0000,0.0002,0.0007,0.0016,0.0031,0.0052,0.0080,0.0115,0.0160,0.0217,0.0286,0.0371,0.0474,0.0599,0.0750,0.0930,0.1144,0.1398,0.1695,0.2041,0.2438,0.2890,0.3395,0.3953,0.4556,0.5195,0.5859,0.6529,0.7188,0.7814,0.8387,0.8888,0.9302,0.9621,0.9839,0.9962,1.0000'.split(',')]
VK=[float(x) for x in '0.0000,0.0001,0.0002,0.0006,0.0011,0.0018,0.0028,0.0042,0.0059,0.0082,0.0111,0.0148,0.0196,0.0257,0.0335,0.0434,0.0560,0.0718,0.0917,0.1165,0.1469,0.1837,0.2276,0.2792,0.3383,0.4045,0.4768,0.5534,0.6319,0.7094,0.7826,0.8484,0.9040,0.9474,0.9777,0.9948,1.0000'.split(',')]
S=[1+23*f for f in VA];pc=lambda i:f'{i/36*100:.2f}%'
a4=next(i for i,s in enumerate(S) if s>4.6);b0=max(i for i,s in enumerate(S) if s<2)
kS=''.join(f'{pc(i)}{{--gs:{S[i]:.4f};--gk:{.0107+1.0393*VK[i]:.4f}}}' for i in range(37))
CSS='''
/* V12 (23 DEC 2026): Η ΒΟΥΤΙΑ ΣΤΟ ΜΑΤΙ ΤΟΥ VAN GOGH ΠΑΙΖΕΙ ΠΑΝΤΑ ΑΠΟ ΤΗΝ ΑΡΧΗ, ΓΡΑΜΜΗ ΦΟΡΤΩΣΗΣ ΣΤΟΥΣ ΠΙΝΑΚΕΣ */
/* δύο εικόνες που πλησιάζουν μαζί γύρω από την ίριδα: ολόκληρος ο πίνακας και μετά η κοντινή λήψη. Καμία δεν μεγαλώνει υπερβολικά, ώστε να αντέχει το iPhone */
.gzf .dw{position:absolute;inset:0;transition:opacity .3s linear}
/* χωρίς transition στο display: το Safari ακύρωνε τη βουτιά. Το .dvw μένει: animation σε άμεσο παιδί του display none→block χάνεται στο Safari. Η σκηνή ανάβει λίγο πριν φανεί και σβήνει λίγο αφού κρυφτεί, μέσω των στάσεων */
.gzf .dv{position:absolute;inset:0;overflow:hidden;--dx:calc(var(--cp)*var(--vx,63));--dy:calc(var(--cp)*var(--vy,-196))}
.gzf .dvw{position:absolute;inset:0}
.gzf .dvx{position:absolute;left:50%;top:50%;width:var(--dx);height:calc(var(--dy)*-1 - var(--x)/2);transform:translate(calc(var(--gm)*-100%),calc(var(--gm)*100%));animation:gzX 1.65s cubic-bezier(.5,0,.2,1) both,gzJ 2.2s linear both,gzR 1.06s cubic-bezier(.3,.3,.2,1) 1.23s both;will-change:transform}
.gzf .dvx img{position:absolute;max-width:none;object-fit:fill;will-change:transform,opacity}
.gzf .dvx .dA{width:calc(var(--cp)*1080);height:calc(var(--cp)*1920);left:calc(var(--cp)*-540);top:calc(var(--cp)*-960);transform-origin:calc(var(--cp)*603) calc(var(--cp)*764);transform:scale(min(var(--gs),4.7));opacity:clamp(0,(4.7 - var(--gs))*100,1)}
.gzf .dvx .dB{width:calc(var(--cp)*1080);height:calc(var(--cp)*1920);left:calc(var(--cp)*-509);top:calc(var(--cp)*-1184);transform-origin:calc(var(--cp)*572) calc(var(--cp)*988);transform:scale(calc(var(--gs)/4));opacity:clamp(0,(var(--gs) - 2)/1.6,1)}
.gzf .dv .k,.gzf .dv .br{left:var(--dx);top:var(--dy)}
.gzf .dv .k{transition:none;transform:scale(var(--gk));opacity:clamp(0,(var(--gs) - 1.03)*8,1)}
.gzf .dv .i{transition:none;transform:rotate(calc((1 - var(--gi))*-26deg)) scale(calc(.5 + var(--gi)*.5));opacity:clamp(0,var(--gi)*1.6,1)}
.gzf .dv .t>div{transition:none;animation:gzD .7s cubic-bezier(.22,.7,.2,1) 1.6s both,gzF .45s ease 1.65s both}
@property --gm{syntax:"<number>";inherits:true;initial-value:0}
@property --gs{syntax:"<number>";inherits:true;initial-value:1}
@property --gk{syntax:"<number>";inherits:true;initial-value:.0107}
@property --gi{syntax:"<number>";inherits:true;initial-value:0}
@keyframes gzX{from{--gm:0}to{--gm:1}}
@keyframes gzJ{'''+kS+'''}
@keyframes gzR{from{--gi:0}to{--gi:1}}
.gzf .pre{position:absolute;inset:0;overflow:hidden}.gzf .pre img{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover}
/* λεπτή λευκή γραμμή πάνω από τον τίτλο του πίνακα: γεμίζει όσο μένει ο πίνακας, μετά ανοίγει το κείμενο */
.gzf .aw .lab .ld{display:block;position:relative;width:132px;height:1px;margin:0 auto 16px;background:rgba(255,255,255,.3);overflow:hidden}
.gzf .aw .lab .ld:after{content:"";position:absolute;inset:0;background:#fff;transform-origin:0 50%;animation:gzP 3.55s linear .1s both}
.gzf .dr .aw .lab .ld:after{animation-duration:6.35s}
@keyframes gzP{from{transform:scaleX(0)}to{transform:scaleX(1)}}
/* logos: 8, με τη σειρά των έργων */
.gzf .lg img{animation:gzL8 14.4s linear infinite}
@keyframes gzL8{0%{opacity:0;animation-timing-function:ease-in-out}3.75%{opacity:1}9.75%{opacity:1;animation-timing-function:ease-in-out}13.2%,100%{opacity:0}}
@media(min-width:768px){.gzf .dv{--vx:98;--vy:-65}
.gzf .dvx .dA{width:calc(var(--cp)*2400);height:calc(var(--cp)*1350);left:calc(var(--cp)*-1200);top:calc(var(--cp)*-675);transform-origin:calc(var(--cp)*1298) calc(var(--cp)*610)}
.gzf .dvx .dB{width:calc(var(--cp)*2400);height:calc(var(--cp)*1350);left:calc(var(--cp)*-1154);top:calc(var(--cp)*-788);transform-origin:calc(var(--cp)*1252) calc(var(--cp)*723)}
.gzf .aw .lab .ld{width:180px;margin-bottom:18px}}
'''
K='1ac06eba597fd92a34a771f876707b746311dfb7'
def logos(h,U):
    i=h.index('<div class="ls">')+16;j=h.index('</div>',i);L=re.findall(r'<img[^>]*>',h[i:j]);assert len(L)==6
    NU=re.sub(r'@[0-9a-f]{40}','@'+K,U);new=lambda f,a,w:f'<img src="{NU}{f}.svg" alt="{a}" style="width:{w}%;animation-delay:0s">'
    L=[new('crete-collection','The Crete Collection',106)]+L+[new('maria-seaside-rooms','Maria Seaside Rooms',84)]
    L=[re.sub(r'animation-delay:[\d.]+s',f'animation-delay:{1.8*q:.1f}s',x) for q,x in enumerate(L)]
    return h[:i]+''.join(L)+h[j:]
def page(l):
    h=open(D+f'v11-page-{l}.txt').read();N=11;at=lambda n:f'{(n-.6)/(N-1)*100:.3f}%'
    U=re.search(r'https://cdn[^"]*?/gaze/',h)[0]
    # 1 κάθε στάση 80svh αντί 40: ένα σύρσιμο του δάχτυλου δεν προσπερνά ποτέ στάση
    h=one(h,'height:calc(400svh + 100lvh);--T:400svh','height:calc(800svh + 100lvh);--T:800svh')
    for n in range(10,0,-1): h=one(h,f'<i class="s" style="top:{40*n}svh">',f'<i class="s" style="top:{80*n}svh" >')
    h=h.replace('svh" >','svh">')
    pic=lambda f,c:f'<picture><source media="(min-width:768px)" srcset="{U}d/436532-{f}.webp"><img class="{c}" src="{U}m/436532-{f}.webp" alt="" decoding="sync"></picture>'
    # 2 η πρώτη σκηνή κρατά μόνο τον πίνακα. Οι εικόνες της βουτιάς ετοιμάζονται πίσω του
    i=h.index('<picture><source media="(min-width:768px)" srcset="'+U+'d/436532-e.webp">');j=h.index('</picture>',i)+10;h=h[:i]+h[j:]
    h=one(h,'<div class="vz" style="--z:var(--v1)"><div class="va">','<div class="pre">'+pic('e','')+pic('i','')+'</div><div class="vz" style="--z:0"><div class="va">')
    a=h.index('<div class="vz" style="--z:var(--v1)"><div class="ko"');b=h.index('<header class="h"',a);old=h[a:b]
    ir=re.search(r'<picture class="br">.*?</picture>',old)[0];tx=old[old.index('<div class="t"'):]
    tx=re.sub(r'<div class="t" style="[^"]*"><div style="[^"]*">','<div class="t"><div>',tx);assert '--v' not in tx
    h=h[:a]+'<div class="dw" style="opacity:var(--w8)"><div class="dv" style="display:var(--w7)"><div class="dvw"><div class="dvx">'+pic('p','dA')+pic('e','dB')+'<i class="k"></i>'+ir+'</div></div>'+tx+'</div></div>'+h[b:]
    # 3 γραμμή φόρτωσης
    p=h.split('<div class="aw');h='<div class="aw'.join([p[0]]+[one(x,'"><b>','"><span class="ld" aria-hidden="true"></span><b>') for x in p[1:]]);assert h.count('class="ld"')==6
    a=h.index('@keyframes gzV{');b=h.index('\n',a);k=h[a:b]
    k=one(k,'@keyframes gzV{0.000%{','@keyframes gzV{0.000%{--w7:none;--w8:0;');k=one(k,'}'+at(1)+'{','}1.200%{--w7:block;}'+at(1)+'{--w8:1;');k=one(k,'}'+at(2)+'{','}'+at(2)+'{--w8:0;');k=one(k,'}'+at(3)+'{','}16.800%{--w7:none;}'+at(3)+'{');k=one(k,'}100%{','}100%{--w7:none;--w8:0;')
    h=h[:a]+k+h[b:];h=logos(h,U)
    # το ίδιο σφάλμα του Safari και στα μηνύματα: το display αλλάζει σε εξωτερικό στοιχείο, όχι στον άμεσο γονιό των animations
    i=h.index('<div class="t ru" style="');j=h.index('<div class="t lg" style="',i);z=h.index('</div></div></div><div class="sc " style="z-index:60',j)+12
    wrap=lambda x,c:re.sub(r'^<div class="t (..)" style="([^"]*)">',r'<div class="tg" style="\2"><div class="t \1">',x)+'</div>'
    h=h[:i]+wrap(h[i:j],'ru')+wrap(h[j:z],'lg')+h[z:]
    i=h.index('<div class="bgc" style="display:var(--w6)">')+43;j=h.index('</div></div><div class="tg"',i);h=h[:i]+'<div>'+h[i:j]+'</div>'+h[j:]
    h=one(h,'.gzf .bgc>div{','.gzf .bgc>div>div:not(.io){');h=one(h,'.gzf .ru,.gzf .lg{transition','.gzf .tg{position:absolute;inset:0;transition')
    e=h.index('</style>',a);return h[:e]+CSS+h[e:]
CTA='''
/* V12 (23 DEC 2026): CTA με αέρα από τα κείμενα, πλαίσιο από φως όπως τα icons, ανοίγει τελευταίο. Όλα με τη σειρά: τίτλος, icons ένα ένα με τη λέξη τους, CTA */
.gzo .six .cta{margin-top:clamp(20px,4.2svh,44px);border-color:transparent;background:none;-webkit-backdrop-filter:none;backdrop-filter:none;color:#F7F6F3!important}
.gzo .six .cta span{opacity:var(--z);transition:opacity .6s ease 3.55s}.gzo .six .cta span+span{opacity:0;transition:opacity .35s}
.gzo .six .cta:before{content:"";position:absolute;inset:-1px;border-radius:3px;pointer-events:none;border:1.3px solid #fff6e6;box-shadow:0 0 5px rgba(255,232,196,.75),0 0 14px rgba(255,214,150,.42),0 0 30px rgba(255,200,120,.2),inset 0 0 5px rgba(255,232,196,.5),inset 0 0 14px rgba(255,214,150,.2);opacity:var(--z);transition:opacity .7s ease 4s}
.gzo .six .cta .fr{position:absolute;inset:-1px;width:calc(100% + 2px);height:calc(100% + 2px);overflow:visible;pointer-events:none}
.gzo .six .cta .fr rect{x:.65px;y:.65px;width:calc(100% - 1.3px);height:calc(100% - 1.3px);rx:3px;fill:none;stroke:#fff6e6;stroke-width:1.3;stroke-dasharray:1 1.1;stroke-dashoffset:calc(1.04 - var(--z)*1.04);transition:stroke-dashoffset 1s cubic-bezier(.45,.05,.3,1) 3.15s}
@media(hover:hover){.gzo .six .cta:hover{background:#fff6e6;color:#0B0B0B!important}.gzo .six .cta:hover span{opacity:0;transition-delay:0s}.gzo .six .cta:hover span+span{opacity:1}}
'''
def cap(l):
    h=open(D+f'v11-cap-{l}.txt').read()
    h=one(h,'animation-range:contain 0px contain 80svh,cover 62svh cover 63svh','animation-range:contain 0px contain 160svh,cover 62svh cover 63svh')
    h=one(h,'height:calc(80svh + 100lvh)','height:calc(160svh + 100lvh)');h=one(h,'<i class="s" style="top:80svh">','<i class="s" style="top:160svh">');h=one(h,'<i class="s" style="top:40svh">','<i class="s" style="top:80svh">')
    a=h.index('<div class="six"');s=h[a:]
    # σειρά: κάθε icon 0,38s μετά το προηγούμενο και όλα έχουν τελειώσει στα 3,1s, η λέξη ανάβει με το icon της
    L=s.split('<li>');o=[L[0]]
    for q,x in enumerate(L[1:]):
        st=.35+q*.38;end=float(re.search(r'<img[^>]*transition-delay:([\d.]+)s',x)[1]);f0=float(re.search(r'transition-delay:([\d.]+)s',x)[1]);r=min(1,1.05/(end-f0))
        def path(m): return f'transition-duration:{max(.18,float(m[1])*r):.2f}s;transition-delay:{st+(float(m[2])-f0)*r:.2f}s'
        x=re.sub(r'transition-duration:([\d.]+)s;transition-delay:([\d.]+)s',path,x)
        x=re.sub(r'(<img[^>]*transition-delay:)[\d.]+s',lambda m:f'{m[1]}{st+(end-f0)*r:.2f}s',x)
        x=one(x,'<b>',f'<b style="transition-delay:{st+.55:.2f}s">');o.append(x)
    s='<li>'.join(o);s=one(s,'</span></a>','</span><svg class="fr" aria-hidden="true"><rect pathLength="1"/></svg></a>')
    h=h[:a]+s;e=h.rindex('</style>');return h[:e]+CTA+h[e:]
if __name__=='__main__':
    for l in('en','el'):
        for n,f in(('page',page),('cap',cap)): x=f(l);open(D+f'v12-{n}-{l}.txt','w').write(x);print(n,l,len(x))
