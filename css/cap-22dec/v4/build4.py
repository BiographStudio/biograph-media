# Capabilities κινητό v4 · Websites first: κάθε layer κινείται μόνο του (χωρίς κοινό 3D χώρο, τίποτα δεν τέμνεται),
# οι χρόνοι είναι σταθεροί (ίδια κίνηση μπρος και πίσω) και το snap υπάρχει ΜΟΝΟ όσο το section γεμίζει την οθόνη
import re
KEYS=['action','type','grid','image','colour','code']
POS=[n*36 for n in range(9)]           # svh: κλειστό, 01–06, Designed as one, The whole path
TOT=POS[-1]
P='html body #page .bgp-cap '
E='cubic-bezier(.5,.05,.15,1)';D='.9s'
DIM=.1
CSS=open('/root/w/cap.css').read()
CSS=re.sub(r'\n[^\n]*\.snp,html body #page \.bgp-cap \.snpW\{scroll-snap-align:none\}','\n'+P+'.snpW{scroll-snap-align:none}',CSS)
CSS=re.sub(r'100svh \+ [\d]+(px|svh)',f'100svh + {TOT}svh',CSS)
# o ανοιχτό, d κλείνουν όλα μαζί, w τα 3 κινητά, αN καθαρότητα, tN κείμενο
ST=[(0,0,0,None)]+[(1,0,0,i) for i in range(6)]+[(0,1,0,None),(0,1,1,None)]
def at(n):
    return 0 if n==0 else (POS[n-1]+(POS[n]-POS[n-1])*.45)/TOT*100
def vars_(o,d,w,j): return f'--o:{o};--d:{d};--w:{w};--c1:{int(not o and not d)};--c2:{int(d and not w)};--c3:{w};'+''.join(f'--a{J}:{1 if not o or J==j else DIM};--t{J}:{int(J==j)};' for J in range(6))
k=['@keyframes cxV{'+''.join(f'{at(n):.3f}%{{{vars_(*s)}}}' for n,s in enumerate(ST))+f'100%{{{vars_(*ST[-1])}}}'+'}']
r=[]
R=lambda s,b:r.append(','.join(P+x for x in s.split(','))+'{'+b+'}')
R('.anA .stk',vars_(*ST[0])+'--e:var(--o);--lo:1;animation:cxV 1ms step-end both;animation-timeline:--an;animation-range:contain 0px contain '+str(TOT)+'svh')
R('.anA .sl .sc3','perspective:none')
R('.anA .stk3','animation:none;transform:none;transform-style:flat')
for i in range(6):
    J=5-i
    y=round(172-i*56)
    R(f'.anA .L[style*="--i:{i}"]',f'animation:none;transform-style:flat;z-index:{i+1};will-change:transform,opacity;transform:translateY(calc(var(--o)*{y}px)) rotateX(calc(var(--o)*54deg)) rotateZ(calc(var(--o)*-36deg)) scale(calc(1 - var(--o)*.27));opacity:var(--a{J});transition:transform {D} {E},opacity .32s ease')
    R(f'.anA .rd .rx[data-k={KEYS[J]}]',f'animation:none;opacity:var(--t{J});transition:opacity .1s linear')
    R(f'.anA .rd .rx[data-k={KEYS[J]}]>*',f'opacity:var(--t{J});transition:opacity .3s ease .12s')
    R(f'.anA .dt[data-k={KEYS[J]}]:after',f'animation:none;transform:rotateZ(36deg) scaleY(1.7);opacity:var(--t{J});transition:opacity .3s ease')
for i in range(6): R(f'.anA .L[style*="--i:{i}"]:before',f'background:rgba(255,255,255,calc(var(--t{5-i})*.55));border-color:rgba(27,22,19,.5)')
R('.anA .dt','transform-style:flat;opacity:1')
R('.anA .rd','opacity:1')
R('.anA .L:before','animation:none;transform:none;opacity:var(--o);transition:opacity .5s ease,background-color .3s ease')
R('.anA .ex','animation:none;opacity:var(--o);transition:opacity .5s ease')
R('.anA .sh3','animation:none;transform:none;opacity:calc(1 - var(--o));transition:opacity .5s ease')
R('.anA .L .g4 i','animation:none')
R('.anA .L [style*="--lw"],.anA .L .bt.gl.lg','animation:none;transition:color .6s ease,border-color .6s ease,background-color .6s ease')
for n,p in enumerate(POS): R(f'.anA>.snp:nth-of-type({n+1})',f'display:block!important;top:{p}svh!important;height:100svh')
for c in(1,2,3):
    R(f'.anA .capx .c{c}',f'animation:none;opacity:var(--c{c});transition:opacity .12s linear')
    R(f'.anA .capx .c{c}>*',f'opacity:var(--c{c});transition:opacity .45s ease .3s')
R('.anA .bar3','animation:none;opacity:calc(1 - var(--o));transition:opacity .3s ease')
R('.anA .bar3.b2 i:first-child:after','animation:none;transform:scaleX(var(--d));transition:transform .5s ease')
R('.anA .bar3.b2 i:nth-child(2):after',f'animation:none;transform:scaleX(var(--w));transition:transform {D} {E}')
# τα 3 κινητά: βγαίνουν πίσω από το πρώτο και γυρίζουν πίσω του με την ίδια κίνηση
G=26
R('.anA .sl.s1',f'animation:none;z-index:3;transform:translateX(calc(var(--w)*(-100% - {G}px)));transition:transform {D} {E}')
R('.anA .sl.s2','animation:none;z-index:2;transform:none;opacity:1')
R('.anA .sl.s3',f'animation:none;z-index:1;opacity:1;transform:translateX(calc(var(--w)*(100% + {G}px)));transition:transform {D} {E}')
# μένουν έξω από την οθόνη όσο τα layers είναι ανοιχτά: φεύγουν αμέσως, έρχονται αφού κλείσει το πρώτο
R('.anA .sl.s2 .flat,.anA .sl.s3 .flat','transform:translateX(calc((1 - var(--d))*2000%));transition:transform .95s steps(20,end);box-shadow:0 24px 50px -30px rgba(11,11,11,.35)')
# snap μόνο μέσα στο section
r.append('html:has(.bgp-cap){scroll-snap-type:none!important}')
k.append('@keyframes cxR{0%{opacity:.28}100%{opacity:1}}')
r.append(f'{P}.wx .wxr,{P}.wx .wxr.on{{animation:cxR linear both;animation-duration:1ms;animation-timeline:view(block);animation-range:cover 35% cover 42%}}')
for x in ('.wxn','.ds','.no'): r.append(f'{P}.wx .wxr {x}{{animation:none}}')
r[-5]=r[-5].replace('html:has(.bgp-cap){scroll-snap-type:none!important}','html:has(#page .bgp-cap){scroll-snap-type:none;timeline-scope:--zA,--zB;animation:cxZ 1ms linear,cxZ 1ms linear;animation-timeline:--zA,--zB;animation-range:entry 82% exit 18%,entry 82% exit 18%}')
k.append('@keyframes cxZ{0%,100%{scroll-snap-type:y mandatory}}')
R('.anA','view-timeline:--an block,--zA block')
R('#how .gzo','view-timeline:--gzo block,--zB block')
css=CSS+'\n'+'\n'.join(k)+'\n@media (max-width:767px){@supports (animation-timeline:view()){\n'+'\n'.join(r)+'\n}}\n'
MARK='/* CAPABILITIES ΚΙΝΗΤΟ (22 DEC 2026) */'
def patch(h):
    a=h.index(MARK);b=h.index('</style>',a);return h[:a]+MARK+'\n'+css+h[b:]
if __name__=='__main__':
    for l,p in(('en',''),('el','el-')): open(f'/root/w/gz/w4-{l}.html','w').write(patch(open(f'/root/w/lv-{p}capabilities.html').read()))
    open('/root/w/cap4.css','w').write(css);print(len(css), 'zA' in css)
