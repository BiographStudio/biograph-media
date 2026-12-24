# Λευκή αρχική 0.05: βλέφαρο, 0.05 έτοιμο, τελεία που αναπηδά ως το κουμπί. EN + ΕΛ, μόνο CSS στις κινήσεις.
import re,os,json,html
D=os.path.dirname(os.path.abspath(__file__))
ON,OFF=.046,.016
T_D,T_M='clamp(44px,min(5.6vw,11svh),116px)','min(12.4vw,8svh)'   # μέγεθος φράσης desktop / κινητό
N='min(43vw,50svh)'                                                 # μέγεθος αριθμού
S0=1.0                                                              # αρχή, αφού τελειώσει η οθόνη φόρτωσης
T1=S0+1.95                                                             # τότε κλείνει το βλέφαρο
OPEN=T1+.98                                                         # έχει ανοίξει, το 0.05 είναι ήδη εκεί
SAY=OPEN+.8                                                         # 0,8 δευτερόλεπτα μετά αρχίζει να γράφει
L={'en':dict(i='Hi, I’m a website.',n='0.05',u='seconds.',
 p=[('That’s how long you took to judge me.',1.5),('Your customers do the same to yours.',1.6),('Luckily, I was designed by Studio Biograph.',1.7)],f='Yours could|be next.',dot=((3.952,.30),(1.49,.84)),a='Independent creative studio, Athens',c='VIEW WORK',h='/work',nav=('ΕΛ','Δες το τέλος','Ξανά')),
 'el':dict(i='Γεια, είμαι ένα website.',n='0,05',u='δευτερόλεπτα.',
 p=[('Τόσο σου πήρε να με κρίνεις.',1.5),('Το ίδιο κάνουν οι πελάτες σου με το δικό σου.',1.7),('Ευτυχώς, εμένα με σχεδίασε το Studio Biograph.',1.8)],f='Σειρά του|δικού σου.',dot=((4.035,.30),(2.005,.84)),a='Ανεξάρτητο δημιουργικό studio, Αθήνα',c='ΔΕΣ ΤΑ ΕΡΓΑ',h='/el-work',nav=('EN','Δες το τέλος','Ξανά'))}
SERV='Web Design &amp; Development, UX/UI, Creative Direction, Branding'
BASE='''*{box-sizing:border-box;margin:0;padding:0}html,body{height:100%;overflow:hidden;background:#fff}
body{color:#0B0B0B;font:300 15px/1.45 "Inter Tight",sans-serif;-webkit-font-smoothing:antialiased}a{color:inherit;text-decoration:none}
main{position:relative;height:100vh;height:100svh;overflow:hidden}
header{position:absolute;z-index:5;left:64px;right:64px;top:0;height:64px;display:flex;align-items:center;justify-content:space-between}
header img{height:17px;display:block;filter:invert(1)}header i{display:block;width:23px;height:10px;border:solid #0B0B0B;border-width:1px 0}
.n{position:absolute;left:0;right:0;top:34svh;text-align:center;font-weight:400;font-size:'''+N+''';line-height:.74;letter-spacing:-.055em;font-variant-numeric:tabular-nums;translate:0 -50%}
.n>span{display:inline-block}.n b{font-weight:400;display:inline-grid}.n b span{grid-area:1/1;opacity:0}
@keyframes v{from,to{opacity:1}}@keyframes h{to{opacity:0}}@keyframes in{from{opacity:0}}@keyframes bl{0%,50%{opacity:1}50.01%,to{opacity:0}}
.t{position:absolute;left:64px;right:64px;top:46%;translate:0 -50%;text-align:center;font-weight:400;font-size:'''+T_D+''';line-height:1.1;letter-spacing:-.035em;text-wrap:balance}
.t.u{top:60svh;translate:none}
.w{display:inline-block;white-space:pre}.w i{font-style:normal;display:inline-block;position:relative;opacity:0}
.w i:after{content:"";position:absolute;right:-.05em;top:.12em;width:max(2px,.045em);height:1em;background:#0B0B0B;opacity:0}
.m{display:none}
.b{position:absolute;z-index:3;left:0;right:0;bottom:48px;display:flex;flex-direction:column;align-items:center;gap:28px}.s{display:grid;width:max-content;text-align:center;color:#0B0B0B}.s b{font-weight:300;color:#777570}.s span{width:0;min-width:100%;white-space:normal}
.cta{position:relative;display:inline-flex;align-items:center;justify-content:center;height:46px;width:127px;border-radius:3px;font-size:12px;font-weight:400;letter-spacing:.12em;white-space:nowrap;border:1px solid rgba(11,11,11,.3)}
.cta em{position:absolute;inset:-1px;border-radius:3px;display:flex;align-items:center;justify-content:center;font-style:normal;font-weight:600;background:#0B0B0B;color:#fff}.cta:hover em{clip-path:none!important}
.dot{position:absolute;z-index:4;width:.12em;height:.12em;margin:-.06em 0 0 -.06em;border-radius:50%;background:#0B0B0B}
.dx,.dy,.fd{display:inline-block}.fd{transform-origin:.118em .85em}
.dev{position:absolute;z-index:6;left:0;right:0;top:64px;text-align:center;font-size:14px;color:#8f8d88;display:flex;justify-content:center;flex-wrap:wrap}.dev a{padding:11px 9px}.dev a.on{color:#0B0B0B;font-weight:600}
@media(max-aspect-ratio:4/5){header{left:20px;right:20px;height:48px}header img{height:14px}.n{top:46%}
.t{left:20px;right:20px;font-size:'''+T_M+''';line-height:1.08}.t.u{top:calc(46% + 26vw)}.m{display:block}
.b{bottom:32px;gap:24px}.dev{top:48px}}
'''
class Page:
    def __init__(s): s.k=[];s.css='';s.kf=''
    def typ(s,txt,t,hold,cls='',dot=False,out=None):
        """γράψιμο γράμμα γράμμα. out: συνάρτηση (i,τέλος)->χρόνος εξόδου κάθε γράμματος, αλλιώς σβήσιμο από το τέλος"""
        plain=txt.replace('|',' ');n=len(plain);end=t+n*ON;off=end+hold;o='';k=0
        for wi,w in enumerate(re.split(r'[ |]',txt)):
            o+='<span class="w">'
            for ch in w:
                a=t+k*ON;z=out(k,off) if out else (off if dot and k==n-1 else 9e4 if dot else off+(n-1-k)*OFF)
                last=k==n-1
                cur=f'bl 1.06s linear {a:.3f}s {(off-a)/1.06:.2f}' if last else f'v {ON}s linear {a:.3f}s'+('' if dot or out else f',v {OFF}s linear {z-OFF:.3f}s')
                s.css+=f'.k{len(s.k)}:after{{animation:{cur}}}';s.k.append(1)
                o+=f'<i class="k{len(s.k)-1}" style="animation:v {z-a:.3f}s linear {a:.3f}s">{ch}</i>';k+=1
            k+=1;o+='</span>'
            sep=txt[len('x'.join(re.split(r'[ |]',txt)[:wi+1])):][:1]
            o+=' '+('<br class="m">' if sep=='|' else '')
        return f'<div class="t {cls}" aria-label="{plain}"><span aria-hidden="true">{o}</span></div>',off+(0 if dot or out else n*OFF)
def bounce(F0=.5,H=(.3,.09,.026)):
    """ίδια βαρύτητα παντού: κάθε αναπήδηση κρατά το 30% του ύψους της προηγούμενης. Επιστρέφει διάρκεια και στιγμές."""
    t=[.16,.16+F0]
    for h in H: a=F0*h**.5;t+=[t[-1]+a,t[-1]+2*a]
    return t[-1],t,H
def build(l,mode=1):
    x=L[l];p=Page();b=''
    # 1. χαιρετισμός, βλέφαρο, ο αριθμός είναι ήδη εκεί
    intro=len(x['i']);TX=T1;b0=len(p.k)
    # R = η στιγμή που ο αριθμός είναι ολόκληρος. Το «seconds.» αρχίζει 0,8s μετά
    R=TX+{1:1.75,2:1.15,3:1.55,4:.68}[mode]
    keep=TX+(.55 if mode==1 else 1.6 if mode in(2,3) else .12)
    h,_=p.typ(x['i'],S0,T1-S0-intro*ON,out=lambda i,off:keep)
    num=x['n'];nst='';nw=num
    if mode==1:
        # τα γράμματα σβήνουν ένα ένα, η τελεία μένει μόνη, γλιστρά στο κέντρο και γίνεται η υποδιαστολή
        X1={'en':(3.23,.302,3.23,.302),'el':(4.568,.302,2.444,.842)}[l];pt=num[1]
        n=[0]
        def f(m):
            n[0]+=1
            return m[0] if n[0]==intro-x['i'].count(' ') else m[0][:-1]+f',h .3s ease {TX+n[0]*.012:.3f}s forwards"'
        h=re.sub(r'style="animation:v [^"]*"',f,h)
        d0=TX+.54;dd=.8;dl=d0+dd
        nw=f'<span class="g0">{num[0]}</span><span class="gp">{pt}</span><span class="g5">{num[2:]}</span>'
        p.css+=f'''.n>span{{letter-spacing:-.055em}}.mv{{position:absolute;z-index:4;font-size:{N};width:.127em;height:.127em;margin:-.0635em 0 0 -.0605em;border-radius:50%;background:#0B0B0B;left:calc(50% - .242em);top:calc(34svh + .308em);opacity:0;animation:v {dd+(.02 if l=='en' else .2):.3f}s linear {d0:.3f}s,md {dd}s cubic-bezier(.62,0,.12,1) {d0:.3f}s both}}
.g0{{animation:g0 .7s cubic-bezier(.2,.7,.2,1) {dl-.28:.3f}s both}}.g5{{animation:g5 .7s cubic-bezier(.2,.7,.2,1) {dl-.28:.3f}s both}}.gp{{animation:in .01s linear {dl:.3f}s both}}
@media(max-aspect-ratio:4/5){{.mv{{top:calc(46% + .308em);animation-name:v,mm}}}}'''
        p.kf+=f'@keyframes md{{from{{transform:translate(calc({X1[0]}*{T_D} + .242em),calc(12svh + {X1[1]}*{T_D} - .308em)) scale(.215)}}}}@keyframes mm{{from{{transform:translate(calc({X1[2]}*{T_M} + .242em),calc({X1[3]}*{T_M} - .308em)) scale(.288)}}}}@keyframes g0{{from{{opacity:0;transform:translateX(.09em)}}}}@keyframes g5{{from{{opacity:0;transform:translateX(-.09em)}}}}'
        if l=='el': # η τελεία βγάζει ουρά: γίνεται κόμμα
            p.css+=f'.gp{{transform-origin:50% 76%;animation:gp .3s cubic-bezier(.2,.7,.2,1) {dl-.02:.3f}s both}}.mv{{animation-duration:{dd+.1:.3f}s,{dd}s}}'
            p.kf+='@keyframes gp{0%{clip-path:inset(0 -1em 26% -1em);opacity:0}30%{opacity:1;clip-path:inset(0 -1em 24% -1em)}to{opacity:1;clip-path:inset(0 -1em -10% -1em)}}'
        b+='<span class="mv"></span>'
    elif mode==2:
        # ο φακός αλλάζει εστίαση
        p.css+=f'.in1{{animation:bo .85s cubic-bezier(.45,0,.7,.6) {TX}s both}}'
        p.kf+='@keyframes bo{to{filter:blur(.32em);opacity:0;transform:scale(1.05)}}@keyframes bi{from{filter:blur(.13em);opacity:0;transform:scale(.965)}}'
        nst=f'animation:bi 1.15s cubic-bezier(.2,.55,.2,1) {TX+.4:.3f}s both'
    elif mode==3:
        # λωρίδα φωτός: σβήνει την πρόταση στο πέρασμά της και πίσω της μένει ο αριθμός
        g=lambda a,c:f'-webkit-mask:linear-gradient(100deg,{a} 40%,{c} 60%) no-repeat;mask:linear-gradient(100deg,{a} 40%,{c} 60%) no-repeat;-webkit-mask-size:500% 100%;mask-size:500% 100%'
        p.css+=f'.in1{{{g("transparent","#000")};animation:sw 1.5s cubic-bezier(.45,.05,.4,.95) {TX}s both}}.n.n{{left:0;right:0;padding:.3em 0;{g("#000","transparent")};animation:sw 1.5s cubic-bezier(.45,.05,.4,.95) {TX+.42:.3f}s both}}.in1.in1{{left:0;right:0;padding:.3em 20px}}'
        p.kf+='@keyframes sw{from{-webkit-mask-position:78% 0;mask-position:78% 0}to{-webkit-mask-position:22% 0;mask-position:22% 0}}'
    else:
        # μισό δευτερόλεπτο λευκό, και ο αριθμός είναι εκεί
        nst=f'animation:in .01s linear {R:.2f}s both'
    b+=h.replace('class="t ','class="t in1',1)
    SAY=R+(.8 if mode!=3 else .85)
    h,ne=p.typ(x['u'],SAY,1.2,'u')
    b+=f'<div class="nh" style="animation:h .01s linear {ne:.3f}s forwards"><div class="n" style="{nst}" aria-hidden="true">{nw}</div></div>'+h
    # 2. η φωνή
    t=ne+.3
    for s,hd in x['p']:
        h,e=p.typ(s,t,hd);b+=h;t=e+.3
    tl=t;h,e=p.typ(x['f'],t,1.2,dot=True)
    # η τελευταία φράση μένει ολόκληρη και ο κέρσορας αναβοσβήνει για πάντα δίπλα της
    k=len(p.k)-1;p.css+=f'.t .k{k}{{animation-duration:9e4s!important}}.t .k{k}:after{{animation-iteration-count:infinite}}'
    i=h.rindex('>.</i>');b+=h[:i]+'><span class="dx"><span class="dy"><span class="fd">.</span></span></span></i>'+h[i+len('>.</i>'):]
    # 3. η ίδια η τελεία της φράσης ξεκολλά στο μέγεθος που έχει, πέφτει πάνω στο κουμπί, αναπηδά όλο και πιο χαμηλά και το γεμίζει
    tf=e;F,q,H=bounce();pc=lambda v:f'{v/F*100:.2f}%'
    lin='animation-timing-function:linear';dn='animation-timing-function:cubic-bezier(.333,0,.667,.333)';up='animation-timing-function:cubic-bezier(.333,.667,.667,1)'
    R=.064
    for m,T,(X,Y),c in (('',T_D,x['dot'][0],'94px'),('m',T_M,x['dot'][1],'78px')):   # c = πάνω πλευρά του κουμπιού από κάτω
        fl=f'(54svh - {c} - {Y}*{T} - {R}*{T})';tr=lambda v:f'transform:translate3d(0,calc({v}),0)'
        tx=lambda px:f'transform:translate3d(calc({px}px - {X}*{T}),0,0)'
        p.kf+=f'@keyframes fx{m}{{0%,{pc(q[0])}{{transform:none;animation-timing-function:cubic-bezier(.42,.02,.75,.72)}}{pc(q[1])}{{{tx(34)};{lin}}}{pc(q[3])}{{{tx(14)};{lin}}}{pc(q[5])}{{{tx(4)};{lin}}}to{{{tx(0)}}}}}'
        y=f'0%,{pc(q[0])}{{transform:none;{dn}}}{pc(q[1])}{{{tr(fl)};{up}}}'
        for i,h_ in enumerate(H):
            y+=f'{pc(q[2+2*i])}{{{tr(f"{1-h_:.3f}*{fl}")};{dn}}}'+(f'{pc(q[3+2*i])}{{{tr(fl)};{up}}}' if i<len(H)-1 else f'to{{{tr(fl)}}}')
        p.kf+=f'@keyframes fy{m}{{{y}}}'
        if m: p.css+=f'@media(max-aspect-ratio:4/5){{.dx.dx{{animation-name:fxm}}.dy.dy{{animation-name:fym}}}}'
    # συμπίεση στην πρόσκρουση, τέντωμα στην ταχύτητα, όλο και λιγότερο
    S=lambda a,b=None:f'transform:scale({a}{"" if b is None else ","+str(b)})'
    sq=f'0%{{{S(1)}}}{pc(q[0])}{{{S(.94,1.08)}}}{pc(q[1]-.05)}{{{S(.92,1.12)}}}{pc(q[1])}{{{S(1.28,.74)}}}{pc(q[1]+.06)}{{{S(.93,1.1)}}}{pc(q[2])}{{{S(1)}}}'
    sq+=f'{pc(q[3]-.05)}{{{S(.96,1.05)}}}{pc(q[3])}{{{S(1.14,.86)}}}{pc(q[3]+.06)}{{{S(.96,1.05)}}}{pc(q[4])}{{{S(1)}}}{pc(q[5])}{{{S(1.06,.94)}}}{pc(q[6])},to{{{S(1)}}}'
    p.kf+=f'@keyframes sq{{{sq}}}'
    if '0,05' in str(x): p.css+='@media(min-aspect-ratio:4/5){.t.t.u{top:63.5svh}}'   # το κόμμα κατεβαίνει, θέλει αέρα
    p.css+=f'.dx{{animation:fx {F:.3f}s {tf:.3f}s both}}.dy{{animation:fy {F:.3f}s {tf:.3f}s both}}.fd{{animation:h .01s linear {tf+F+.13:.3f}s forwards,sq {F:.3f}s ease-in-out {tf:.3f}s both,ab .13s linear {tf+F:.3f}s both}}'
    p.kf+='@keyframes ab{from{scale:1 1;translate:0 0}to{scale:1.4 .4;translate:0 .16em}}'   # το κουμπί ρουφά τη σταγόνα
    # το κουμπί υποχωρεί σε κάθε πρόσκρουση, αναλογικά
    G=F+.6;ks=['0%{transform:none}'];g=lambda v:f'{v/G*100:.2f}%'
    for t0,d in ((q[1],5),(q[3],2.6),(q[5],1.3)): ks+=[f'{g(t0)}{{transform:none}}',f'{g(t0+.055)}{{transform:translateY({d}px)}}',f'{g(t0+.15)}{{transform:translateY({-d*.22:.2f}px)}}']
    ks+=[f'{g(F)}{{transform:none}}',f'{g(F+.1)}{{transform:translateY(4px)}}',f'{g(F+.28)}{{transform:translateY(-1.5px)}}','to{transform:none}']
    p.kf+='@keyframes pr{'+''.join(ks)+'}'
    p.css+=f'.cta em{{animation:ci .6s cubic-bezier(.3,.5,.2,1) {tf+F:.3f}s both}}.cta{{animation:pr {G:.3f}s ease-in-out {tf:.3f}s}}'
    p.kf+='@keyframes ci{from{clip-path:circle(0 at 50% 0)}to{clip-path:circle(92px at 50% 0)}}@keyframes rise{from{opacity:0;transform:translateY(10px)}}'
    ts=tf+F+.7                                   # τα κείμενα βγαίνουν τελευταία
    body=f'''{b}<header><img src="wm-w.svg" alt="BIOGRAPH"><i></i></header><div class="b"><p class="s"><b style="animation:rise .8s cubic-bezier(.2,.7,.2,1) {ts:.2f}s both">{x['a']}</b><span style="animation:rise .8s cubic-bezier(.2,.7,.2,1) {ts+.18:.2f}s both">{SERV}</span></p><a class="cta" href="https://www.studiobiograph.com{x['h']}">{x['c']}<em aria-hidden="true">{x['c']}</em></a></div>'''
    return p.css+p.kf,body,round(tl,2),round(ts+1,1),round(tf,3),x['nav']
V={k:build(k) for k in L}
ALL={k:[build(k,m) for m in (1,2,3,4)] for k in L}
def live(l):
    """ένα code block: όλα κάτω από #h05, keyframes με πρόθεμα h05-, μαζί με τα λευκά της σελίδας"""
    import importlib.util as iu
    css,body=V[l][0],V[l][1]
    body=re.sub(r'<header>.*?</header>','',body,flags=re.S).replace('https://www.studiobiograph.com','').replace('<p class="s">','<div class="s">').replace('</p>','</div>')
    body=re.sub(r'<div class="(t ?u?)" aria-label="([^"]*)">',r'<div class="\1"><span class="sr">\2</span>',body)
    base=BASE[BASE.index('.n{position'):];base=re.sub(r'\.dev[^{}]*\{[^}]*\}','',base);base=re.sub(r'header[^{}]*\{[^}]*\}','',base)
    names=set(re.findall(r'@keyframes (\w+)',base+css))
    def an(t): return re.sub(r'(animation(?:-name)?:)([^;}"]*)',lambda m:m[1]+re.sub(r'(^|,)('+'|'.join(sorted(names,key=len,reverse=True))+r')(?=[ ,]|$)',r'\1h05-\2',m[2]),t)
    def scope(t):
        o='';i=0
        while i<len(t):
            j=t.find('{',i)
            if j<0: break
            sel=t[i:j].strip();d=1;k=j+1
            while d: d+={'{':1,'}':-1}.get(t[k],0);k+=1
            inner=t[j+1:k-1]
            if sel.startswith('@keyframes'): o+='@keyframes h05-'+sel.split()[1]+'{'+inner+'}'
            elif sel.startswith('@'): o+=sel+'{'+scope(inner)+'}'
            else: o+=','.join('#h05 '+q.strip() for q in sel.split(','))+'{'+an(inner)+'}'
            i=k
        return o
    old=open(D+'/../r4/live-'+l+'.html').read();chrome=old[old.index('<style>')+7:old.index('#h05 .ln{')]
    return '<meta name="theme-color" content="#FFFFFF"><style>'+chrome+scope(re.sub(r'/\*.*?\*/','',base+css,flags=re.S))+'</style><div id="h05">'+an(body)+'</div>'
if __name__=='__main__':
    NM={'en':['Τελεία','Εστίαση','Φως','Παύση'],'el':['Τελεία','Εστίαση','Φως','Παύση']}
    data={k:[(v[0],v[1]) for v in ALL[k]] for k in ALL}
    open(D+'/index.html','w').write('''<!DOCTYPE html><html lang="el"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>0.05, 4 είσοδοι</title><meta name="claude:search" content="Four elegant transitions from a typed greeting to a giant 0.05 on a white studio homepage: full stop, focus, light, pause.">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;600&display=swap" rel="stylesheet"><style>'''+BASE+'''.nav{position:absolute;z-index:9;left:0;right:0;top:64px;display:flex;justify-content:center;gap:4px;flex-wrap:wrap}.nav button{appearance:none;background:none;border:0;font:400 14px/1 "Inter Tight",sans-serif;color:#8f8d88;padding:15px 9px;cursor:pointer}.nav button.on{color:#0B0B0B;font-weight:600}.nav.two{top:auto;bottom:0;z-index:9}@media(max-aspect-ratio:4/5){.nav{top:48px}.nav.two{top:88px;bottom:auto}}@media(min-aspect-ratio:4/5){.nav.two{top:98px;bottom:auto}.nav{justify-content:flex-start;left:55px;flex-direction:column;align-items:flex-start;right:auto}.nav.two{top:270px}}</style><style id="st"></style></head><body><main></main><nav class="nav one"><button data-m="0">1 Τελεία</button><button data-m="1">2 Εστίαση</button><button data-m="2">3 Φως</button><button data-m="3">4 Παύση</button></nav><nav class="nav two"><button data-a="r">Ξανά</button><button data-a="l">ΕΛ</button></nav>
<script>
// Μόνο για τη σύγκριση: επιλογή εισόδου, γλώσσα, ξανά
const V='''+json.dumps(data,ensure_ascii=False).replace("</","<\\/")+''';let m=0,l='en';
function play(){const v=V[l][m];document.getElementById('st').textContent=v[0];document.querySelector('main').innerHTML=v[1];document.querySelectorAll('.one button').forEach((b,i)=>b.classList.toggle('on',i==m));document.querySelector('[data-a=l]').textContent=l=='en'?'ΕΛ':'EN'}
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.m)m=+b.dataset.m;if(b.dataset.a=='l')l=l=='en'?'el':'en';play()});
document.fonts.ready.then(play);
</script></body></html>''')
    print('ok')
