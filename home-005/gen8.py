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
 p=[('That’s how long you took to judge me.',1.5),('Your customers do the same to yours.',1.6),('Luckily, I was designed by Studio Biograph.',1.7)],f='Yours could|be next.',dot=((3.9,.30),(1.49,.84)),a='Independent creative studio, Athens',c='VIEW WORK',h='/work',nav=('ΕΛ','Δες το τέλος','Ξανά')),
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
.dx,.dy{position:absolute;inset:0;pointer-events:none;z-index:4}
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
def build(l):
    x=L[l];p=Page();b=''
    # 1. χαιρετισμός, βλέφαρο, ο αριθμός είναι ήδη εκεί
    h,_=p.typ(x['i'],S0,T1-S0-len(x['i'])*ON,out=lambda i,off:T1+.33);b+=h
    b+='<div class="ld a"></div><div class="ld z"></div>'
    p.css+=f'''.ld{{position:absolute;z-index:8;left:-20%;right:-20%;height:86%;background:#0B0B0B;pointer-events:none;animation:cl .27s cubic-bezier(.5,0,.9,.6) {T1}s both,op .6s cubic-bezier(.3,.7,.2,1) {T1+.38}s forwards}}
.ld.a{{top:-22%;border-radius:0 0 50% 50%/0 0 42% 42%}}.ld.z{{bottom:-22%;border-radius:50% 50% 0 0/42% 42% 0 0;animation-name:cz,oz}}'''
    p.kf+='@keyframes cl{from{transform:translateY(-105%)}}@keyframes op{to{transform:translateY(-105%)}}@keyframes cz{from{transform:translateY(105%)}}@keyframes oz{to{transform:translateY(105%)}}'
    h,ne=p.typ(x['u'],SAY,1.2,'u')
    b+=f'<div class="n" style="animation:in .01s linear {T1+.33:.2f}s both,h .01s linear {ne:.3f}s forwards" aria-hidden="true">{x["n"]}</div>'+h
    # 2. η φωνή
    t=ne+.3
    for s,hd in x['p']:
        h,e=p.typ(s,t,hd);b+=h;t=e+.3
    tl=t;h,e=p.typ(x['f'],t,1.2,dot=True)
    # η τελευταία φράση μένει ολόκληρη και ο κέρσορας αναβοσβήνει για πάντα δίπλα της
    k=len(p.k)-1;p.css+=f'.t .k{k}{{animation-duration:9e4s!important}}.t .k{k}:after{{animation-iteration-count:infinite}}';b+=h
    # 3. μία δεύτερη τελεία ξεκολλά, πέφτει πάνω στο κουμπί, αναπηδά όλο και πιο χαμηλά και το γεμίζει
    tf=e;F,q,H=bounce();pc=lambda v:f'{v/F*100:.2f}%'
    lin='animation-timing-function:linear';dn='animation-timing-function:cubic-bezier(.333,0,.667,.333)';up='animation-timing-function:cubic-bezier(.333,.667,.667,1)'
    R=.156
    for m,T,(X,Y),c in (('',T_D,x['dot'][0],'94px'),('m',T_M,x['dot'][1],'78px')):   # c = πάνω πλευρά του κουμπιού από κάτω
        fl=f'(54svh - {c} - {Y}*{T} - {R}*{T})';tr=lambda v:f'transform:translate3d(0,calc({v}),0)'
        tx=lambda px:f'transform:translate3d(calc({px}px - {X}*{T}),0,0)'
        p.kf+=f'@keyframes fx{m}{{0%,{pc(q[0])}{{transform:none;animation-timing-function:cubic-bezier(.42,.02,.75,.72)}}{pc(q[1])}{{{tx(34)};{lin}}}{pc(q[3])}{{{tx(14)};{lin}}}{pc(q[5])}{{{tx(4)};{lin}}}to{{{tx(0)}}}}}'
        y=f'0%,{pc(q[0])}{{transform:none;{dn}}}{pc(q[1])}{{{tr(fl)};{up}}}'
        for i,h_ in enumerate(H):
            y+=f'{pc(q[2+2*i])}{{{tr(f"{1-h_:.3f}*{fl}")};{dn}}}'+(f'{pc(q[3+2*i])}{{{tr(fl)};{up}}}' if i<len(H)-1 else f'to{{{tr(fl)}}}')
        p.kf+=f'@keyframes fy{m}{{{y}}}'
        k=f'.fd{{font-size:{T};left:calc(50% + {X}em);top:calc(46% + {Y}em)}}'
        p.css+=k if not m else f'@media(max-aspect-ratio:4/5){{{k}.dx.dx{{animation-name:fxm}}.dy.dy{{animation-name:fym}}}}'
    # συμπίεση στην πρόσκρουση, τέντωμα στην ταχύτητα, όλο και λιγότερο
    S=lambda a,b=None:f'transform:scale({a}{"" if b is None else ","+str(b)})'
    sq=f'0%{{{S(1)}}}{pc(q[0])}{{{S(1.25,1.4)}}}{pc(q[1]-.05)}{{{S(2.4,2.85)}}}{pc(q[1])}{{{S(3.3,1.95)}}}{pc(q[1]+.06)}{{{S(2.4,2.85)}}}{pc(q[2])}{{{S(2.6)}}}'
    sq+=f'{pc(q[3]-.05)}{{{S(2.5,2.7)}}}{pc(q[3])}{{{S(2.95,2.25)}}}{pc(q[3]+.06)}{{{S(2.5,2.7)}}}{pc(q[4])}{{{S(2.6)}}}{pc(q[5])}{{{S(2.75,2.45)}}}{pc(q[6])},to{{{S(2.6)}}}'
    p.kf+=f'@keyframes sq{{{sq}}}'
    if '0,05' in str(x): p.css+='@media(min-aspect-ratio:4/5){.t.t.u{top:63.5svh}}'   # το κόμμα κατεβαίνει, θέλει αέρα
    p.css+=f'.dx{{animation:fx {F:.3f}s {tf:.3f}s both}}.dy{{animation:fy {F:.3f}s {tf:.3f}s both}}.fd{{opacity:0;animation:v {F+.13:.3f}s linear {tf:.3f}s,sq {F:.3f}s ease-in-out {tf:.3f}s both,ab .13s linear {tf+F:.3f}s both}}'
    p.kf+='@keyframes ab{from{scale:1 1;translate:0 0}to{scale:1.35 0;translate:0 .156em}}'   # το κουμπί ρουφά τη σταγόνα
    # το κουμπί υποχωρεί σε κάθε πρόσκρουση, αναλογικά
    G=F+.6;ks=['0%{transform:none}'];g=lambda v:f'{v/G*100:.2f}%'
    for t0,d in ((q[1],5),(q[3],2.6),(q[5],1.3)): ks+=[f'{g(t0)}{{transform:none}}',f'{g(t0+.055)}{{transform:translateY({d}px)}}',f'{g(t0+.15)}{{transform:translateY({-d*.22:.2f}px)}}']
    ks+=[f'{g(F)}{{transform:none}}',f'{g(F+.1)}{{transform:translateY(4px)}}',f'{g(F+.28)}{{transform:translateY(-1.5px)}}','to{transform:none}']
    p.kf+='@keyframes pr{'+''.join(ks)+'}'
    p.css+=f'.cta em{{animation:ci .6s cubic-bezier(.3,.5,.2,1) {tf+F:.3f}s both}}.cta{{animation:pr {G:.3f}s ease-in-out {tf:.3f}s}}'
    p.kf+='@keyframes ci{from{clip-path:circle(0 at 50% 0)}to{clip-path:circle(92px at 50% 0)}}@keyframes rise{from{opacity:0;transform:translateY(10px)}}'
    b+='<div class="dx"><div class="dy"><span class="dot fd"></span></div></div>'
    ts=tf+F+.7                                   # τα κείμενα βγαίνουν τελευταία
    body=f'''{b}<header><img src="wm-w.svg" alt="BIOGRAPH"><i></i></header><div class="b"><p class="s"><b style="animation:rise .8s cubic-bezier(.2,.7,.2,1) {ts:.2f}s both">{x['a']}</b><span style="animation:rise .8s cubic-bezier(.2,.7,.2,1) {ts+.18:.2f}s both">{SERV}</span></p><a class="cta" href="https://www.studiobiograph.com{x['h']}">{x['c']}<em aria-hidden="true">{x['c']}</em></a></div>'''
    return p.css+p.kf,body,round(tl,2),round(ts+1,1),round(tf,3),x['nav']
V={k:build(k) for k in L}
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
    for l in L:
        o=live(l);open(f'{D}/live-{l}.html','w').write(o);print('live',l,len(o),'keyframes',len(re.findall('@keyframes',o)))
    for k,v in V.items(): print(k,'η τελεία πέφτει',v[4],'τέλος',v[3])
    open(D+'/index.html','w').write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>0.05, τελικό</title><meta name="claude:search" content="Prototype of a white studio homepage: a typed greeting, a blink that reveals a giant 0.05, and a full stop that bounces into the button.">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;600&display=swap" rel="stylesheet"><style>{BASE}</style><style id="st"></style></head><body><main></main><nav class="dev"><a data-l="1"></a><a data-end="1"></a><a data-r="1"></a></nav>
<script>
// Μόνο για τη δοκιμή: γλώσσα, πήγαινε στο τέλος, ξανά
const V={json.dumps(V,ensure_ascii=False).replace("</","<\\/")};let cur='en';
function play(k,end){{cur=k;document.getElementById('st').textContent=V[k][0];document.querySelector('main').innerHTML=V[k][1];
document.querySelectorAll('.dev a').forEach((a,i)=>a.textContent=V[k][5][i]);
if(end)document.getAnimations({{subtree:true}}).forEach(a=>a.currentTime=V[k][2]*1000)}}
document.querySelector('.dev').addEventListener('click',e=>{{const a=e.target.closest('a');if(a)play(a.dataset.l?(cur==='en'?'el':'en'):cur,a.dataset.end)}});
play('en');
</script></body></html>''')
