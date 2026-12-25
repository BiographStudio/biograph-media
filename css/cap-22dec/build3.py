# Capabilities κινητό v3: ένα scroll = ένα βήμα. 9 στάσεις (κλειστό, 01–06, Designed as one, The whole path) με snap-stop, κάθε βήμα παίζει μόνο του
# --o ανοιχτά layers, --k ποιο layer, --d Designed as one, --w τα 3 κινητά
import re,sys
STEP=50  # svh ανά βήμα: κάτω από 60 ώστε το proximity να πιάνει πάντα την κοντινότερη στάση
CSS=open('cap.css').read().replace('100svh + 1800px',f'100svh + {8*STEP}svh').replace('.bgp-cap .snp,html body #page .bgp-cap .snpW{scroll-snap-align:none}','.bgp-cap .snpW{scroll-snap-align:none}')
KEYS=['action','type','grid','image','colour','code']
P='html body #page .bgp-cap '
q=lambda n:f'{(n-.62)/8*100:.3f}%' if n else '0%'
E='cubic-bezier(.45,.05,.15,1)'
st=[(0,0,0,0,0)]+[(n,1,0,n-1,0) for n in range(1,7)]+[(7,0,0,5,1),(8,0,1,5,1)]
# --a0..--a5 = καθαρότητα κάθε layer, --t0..--t5 = ποιο κείμενο φαίνεται. Έτοιμες τιμές, χωρίς πράξεις
DIM=.13
A=lambda o,n:''.join(f'--a{J}:{1 if not o or J==n else DIM};--t{J}:{int(J==n)};' for J in range(6))
k=['@keyframes cxV{'+''.join(f'{q(a)}{{--o:{o};--w:{w};--d:{d};{A(o,n)}}}' for a,o,w,n,d in st)+f'100%{{--o:0;--w:1;--d:1;{A(0,5)}}}'+'}']
r=[]
R=lambda s,b:r.append(','.join(P+x for x in s.split(','))+'{'+b+'}')
R('.anA .stk','--e:var(--o);--lo:var(--o);animation:cxV 1ms step-end both;animation-timeline:--an;animation-range:contain 0 contain 100%')
R('.anA .stk3',f'animation:none;transform:translate3d(calc(var(--o)*var(--ox)),calc(var(--o)*var(--oy)),0) rotateX(calc(var(--o)*54deg)) rotateZ(calc(var(--o)*-36deg)) scale(calc(1 - var(--o)*(1 - var(--os))));transition:transform calc(1.5s + var(--o)*.1s) {E}')
for i in range(6):
    J=5-i
    # 3px ανάμεσα στα επίπεδα και στο κλείσιμο: ποτέ στο ίδιο βάθος, αλλιώς το Safari κόβει την οθόνη διαγώνια
    R(f'.anA .L[style*="--i:{i}"]',f'animation:none;transform:translateZ(calc({i}*(3px + var(--o)*89px)));opacity:var(--a{J});transition:transform calc(1.5s + var(--o)*.1s) {E} calc(var(--o)*{i*.04:.2f}s),opacity .6s ease')
    R(f'.anA .rd .rx[data-k={KEYS[J]}],.anA .dt[data-k={KEYS[J]}]:after',f'animation:none;opacity:var(--t{J});transition:opacity .45s ease')
R('.anA .rd',f'opacity:var(--o);transition:opacity .3s ease calc(var(--o)*.75s)')
R('.anA .dt',f'opacity:var(--o);transition:opacity .4s ease calc(var(--o)*1.1s)')
R('.anA .L:before,.anA .ex','animation:none;opacity:var(--o);transition:opacity .7s ease')
# οι κουκκίδες γέρνουν σε άλλη γωνία και το επίπεδό τους έκοβε διαγώνια τα κλειστά layers: κλειστό = scale 0, δεν υπάρχουν
R('.anA .dt:after','transform:rotateZ(36deg) rotateX(-56deg) scale(var(--o))')
R('.anA .L:before','transform:translateZ(-.6px)')
R('.anA .sh3','transform:translateZ(-1.2px)')
R('.anA .sh3','animation:none;opacity:calc(1 - var(--o));transition:opacity .7s ease')
R('.anA .L [style*="--lw"],.anA .L .bt.gl.lg','animation:none;transition:color .7s ease,border-color .7s ease,background-color .7s ease')
r.append('html:has(.bgp-cap){scroll-snap-type:y proximity!important}')
for n in range(9): R(f'.anA>.snp:nth-of-type({n+1})',f'display:block!important;top:{n*STEP}svh!important')
R('.anA .capx .c1','animation:none;opacity:calc(1 - max(var(--o),var(--d)));transition:opacity .4s ease')
R('.anA .capx .c2','animation:none;opacity:calc(var(--d)*(1 - var(--w)));transition:opacity .5s ease calc(var(--d)*(1 - var(--w))*.75s)')
R('.anA .capx .c3','animation:none;opacity:var(--w);transition:opacity .6s ease calc(var(--w)*.7s)')
R('.anA .bar3','animation:none;opacity:calc(1 - var(--o));transition:opacity .4s ease calc((1 - var(--o))*.6s)')
R('.anA .bar3.b2 i:first-child:after','animation:none;transform:scaleX(max(var(--o),var(--d)));transition:transform .4s ease')
R('.anA .bar3.b2 i:nth-child(2):after',f'animation:none;transform:scaleX(var(--w));transition:transform 1.5s {E}')
# τα 3 κινητά ανοίγουν μαζί σαν τράπουλα πίσω από το πρώτο, δεν μπαίνουν από έξω
G=26;T=f'transform 1.5s {E}'
R('.anA .sl.s1',f'animation:none;z-index:3;transform:translateX(calc(var(--w)*(-100% - {G}px)));transition:{T}')
R('.anA .sl.s2','animation:none;z-index:2;transform:none;opacity:var(--w);transition:opacity .01s linear calc((1 - var(--w))*(1 - var(--o))*1.5s)')
R('.anA .sl.s3',f'animation:none;z-index:1;transform:translateX(calc(var(--w)*(100% + {G}px)));opacity:var(--w);transition:{T},opacity .01s linear calc((1 - var(--w))*(1 - var(--o))*1.5s)')
# what we do, ίδιο με πριν
k.append('@keyframes cxR{0%{opacity:.28}100%{opacity:1}}')
r.append(f'{P}.wx .wxr,{P}.wx .wxr.on{{animation:cxR linear both;animation-duration:1ms;animation-timeline:view(block);animation-range:cover 35% cover 42%}}')
for x in ('.wxn','.ds','.no'): r.append(f'{P}.wx .wxr {x}{{animation:none}}')
css=CSS+'\n'+'\n'.join(k)+'\n@media (max-width:767px){@supports (animation-timeline:view()){\n'+'\n'.join(r)+'\n}}\n'
MARK='/* CAPABILITIES ΚΙΝΗΤΟ (22 DEC 2026) */'
S9='<i class="snp" style="top:calc(1.00000 * (100% - 100svh))"></i>'
def patch(h):
    a=h.index(MARK);b=h.index('</style>',a);h=h[:a]+MARK+css+h[b:]
    assert h.count(S9)==1;h=h.replace(S9,S9+'<i class="snp" style="top:0;display:none"></i>')
    return h
if __name__=='__main__':
    for p in('capabilities','el-capabilities'):
        open('n3-'+p+'.html','w').write(patch(open('n2-'+p+'.html').read()))
    open('cap3.css','w').write(css);print(len(css))
