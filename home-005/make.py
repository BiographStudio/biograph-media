# Φτιάχνει το gen10.py από το gen8.py (ό,τι είναι live) και αλλάζει ΜΟΝΟ την είσοδο: 4 τρόποι αντί για το βλέφαρο
s=open('../r8/gen8.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("def build(l):","def build(l,mode=1):")
i=s.index("    h,_=p.typ(x['i'],S0");j=s.index("    # 2. η φωνή")
s=s[:i]+'''    intro=len(x['i']);TX=T1;b0=len(p.k)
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
        p.css+=f\'\'\'.n>span{{letter-spacing:-.055em}}.mv{{position:absolute;z-index:4;font-size:{N};width:.127em;height:.127em;margin:-.0635em 0 0 -.0605em;border-radius:50%;background:#0B0B0B;left:calc(50% - .242em);top:calc(34svh + .308em);opacity:0;animation:v {dd+(.02 if l=='en' else .2):.3f}s linear {d0:.3f}s,md {dd}s cubic-bezier(.62,0,.12,1) {d0:.3f}s both}}
.g0{{animation:g0 .7s cubic-bezier(.2,.7,.2,1) {dl-.28:.3f}s both}}.g5{{animation:g5 .7s cubic-bezier(.2,.7,.2,1) {dl-.28:.3f}s both}}.gp{{animation:in .01s linear {dl:.3f}s both}}
@media(max-aspect-ratio:4/5){{.mv{{top:calc(46% + .308em);animation-name:v,mm}}}}\'\'\'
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
'''+s[j:]
r("V={k:build(k) for k in L}","V={k:build(k) for k in L}\nALL={k:[build(k,m) for m in (1,2,3,4)] for k in L}")
i=s.index("if __name__=='__main__':")
s=s[:i]+'''if __name__=='__main__':
    NM={'en':['Τελεία','Εστίαση','Φως','Παύση'],'el':['Τελεία','Εστίαση','Φως','Παύση']}
    data={k:[(v[0],v[1]) for v in ALL[k]] for k in ALL}
    open(D+'/index.html','w').write(\'\'\'<!DOCTYPE html><html lang="el"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>0.05, 4 είσοδοι</title><meta name="claude:search" content="Four elegant transitions from a typed greeting to a giant 0.05 on a white studio homepage: full stop, focus, light, pause.">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;600&display=swap" rel="stylesheet"><style>\'\'\'+BASE+\'\'\'.nav{position:absolute;z-index:9;left:0;right:0;top:64px;display:flex;justify-content:center;gap:4px;flex-wrap:wrap}.nav button{appearance:none;background:none;border:0;font:400 14px/1 "Inter Tight",sans-serif;color:#8f8d88;padding:15px 9px;cursor:pointer}.nav button.on{color:#0B0B0B;font-weight:600}.nav.two{top:auto;bottom:0;z-index:9}@media(max-aspect-ratio:4/5){.nav{top:48px}.nav.two{top:88px;bottom:auto}}@media(min-aspect-ratio:4/5){.nav.two{top:98px;bottom:auto}.nav{justify-content:flex-start;left:55px;flex-direction:column;align-items:flex-start;right:auto}.nav.two{top:270px}}</style><style id="st"></style></head><body><main></main><nav class="nav one"><button data-m="0">1 Τελεία</button><button data-m="1">2 Εστίαση</button><button data-m="2">3 Φως</button><button data-m="3">4 Παύση</button></nav><nav class="nav two"><button data-a="r">Ξανά</button><button data-a="l">ΕΛ</button></nav>
<script>
// Μόνο για τη σύγκριση: επιλογή εισόδου, γλώσσα, ξανά
const V=\'\'\'+json.dumps(data,ensure_ascii=False).replace("</","<\\\\/")+\'\'\';let m=0,l='en';
function play(){const v=V[l][m];document.getElementById('st').textContent=v[0];document.querySelector('main').innerHTML=v[1];document.querySelectorAll('.one button').forEach((b,i)=>b.classList.toggle('on',i==m));document.querySelector('[data-a=l]').textContent=l=='en'?'ΕΛ':'EN'}
document.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;if(b.dataset.m)m=+b.dataset.m;if(b.dataset.a=='l')l=l=='en'?'el':'en';play()});
document.fonts.ready.then(play);
</script></body></html>\'\'\')
    print('ok')
'''
open('gen10.py','w').write(s)
