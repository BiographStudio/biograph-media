# Capabilities κινητό v2: ο διαχωρισμός των layers και το The whole path παίζουν μόνα τους με μία κατάσταση (--o, --w, --k)
import re,sys
src=open('build.py').read()
CSS=open('cap.css').read().replace('100svh + 1800px','100svh + 1350px')
KEYS=['action','type','grid','image','colour','code']
P='html body #page .bgp-cap '
H=1350.
q=lambda px:f'{px/H*100:.3f}%'
E='cubic-bezier(.45,.05,.15,1)'
st=[(0,0,0,0),(36,1,0,0),(230,1,0,1),(360,1,0,2),(490,1,0,3),(620,1,0,4),(750,1,0,5),(890,0,1,5)]
k=['@keyframes cxV{'+''.join(f'{q(a)}{{--o:{o};--w:{w};--k:{n}}}' for a,o,w,n in st)+'100%{--o:0;--w:1;--k:5}}']
r=[]
R=lambda s,b:r.append(','.join(P+x for x in s.split(','))+'{'+b+'}')
R('.anA .stk','--e:var(--o);--lo:var(--o);animation:cxV 1ms step-end both;animation-timeline:--an;animation-range:contain 0 contain 100%')
R('.anA .stk3',f'animation:none;transform:translate3d(calc(var(--o)*var(--ox)),calc(var(--o)*var(--oy)),0) rotateX(calc(var(--o)*54deg)) rotateZ(calc(var(--o)*-36deg)) scale(calc(1 - var(--o)*(1 - var(--os))));transition:transform calc(1.15s + var(--o)*.45s) {E}')
for i in range(6):
    J=5-i;d=f'min(1,max(var(--k) - {J},{J} - var(--k)))'
    # 3px ανάμεσα στα επίπεδα και στο κλείσιμο: ποτέ στο ίδιο βάθος, αλλιώς το Safari κόβει την οθόνη διαγώνια
    R(f'.anA .L[style*="--i:{i}"]',f'animation:none;transform:translateZ(calc({i}*(3px + var(--o)*89px)));opacity:calc(1 - var(--o)*.78*{d});transition:transform calc(1.15s + var(--o)*.45s) {E} calc(var(--o)*{i*.04:.2f}s),opacity .85s cubic-bezier(.7,0,.3,1)')
    R(f'.anA .rd .rx[data-k={KEYS[J]}],.anA .dt[data-k={KEYS[J]}]:after',f'animation:none;opacity:calc(1 - {d});transition:opacity .45s ease')
R('.anA .rd',f'opacity:var(--o);transition:opacity .3s ease calc(var(--o)*.75s)')
R('.anA .dt',f'opacity:var(--o);transition:opacity .4s ease calc(var(--o)*1.1s)')
R('.anA .L:before,.anA .ex','animation:none;opacity:var(--o);transition:opacity .7s ease')
# οι κουκκίδες γέρνουν σε άλλη γωνία και το επίπεδό τους έκοβε διαγώνια τα κλειστά layers: κλειστό = scale 0, δεν υπάρχουν
R('.anA .dt:after','transform:rotateZ(36deg) rotateX(-56deg) scale(var(--o))')
R('.anA .L:before','transform:translateZ(-.6px)')
R('.anA .sh3','transform:translateZ(-1.2px)')
R('.anA .sh3','animation:none;opacity:calc(1 - var(--o));transition:opacity .7s ease')
R('.anA .L [style*="--lw"],.anA .L .bt.gl.lg','animation:none;transition:color .7s ease,border-color .7s ease,background-color .7s ease')
R('.anA .capx .c1','animation:none;opacity:calc(1 - max(var(--o),var(--w)));transition:opacity .4s ease')
R('.anA .capx .c2','animation:none;opacity:var(--w);transition:opacity .5s ease calc(var(--w)*.45s)')
R('.anA .capx .c2>*','opacity:calc(1 - var(--w));transition:opacity .4s ease calc(var(--w)*1.55s)')
R('.anA .capx .c3','animation:none;opacity:var(--w);transition:opacity .5s ease calc(var(--w)*1.9s)')
R('.anA .bar3','animation:none;opacity:calc(1 - var(--o));transition:opacity .4s ease')
R('.anA .bar3.b2 i:first-child:after','animation:none;transform:scaleX(max(var(--o),var(--w)));transition:transform .4s ease')
R('.anA .bar3.b2 i:nth-child(2):after',f'animation:none;transform:scaleX(var(--w));transition:transform 1.6s {E} calc(var(--w)*.7s)')
G=26
sl=lambda n,body,op='':R(f'.anA .sl.s{n}',f'animation:none;{op}transform:translateX({body});transition:transform 1.3s {E} calc(var(--w)*{.95+(n-1)*.07:.2f}s)')
sl(1,f'calc(var(--w)*(-100% - {G}px))')
sl(2,f'calc((1 - var(--w))*(180% + {G}px))','opacity:1;')
sl(3,f'calc(100% + {G}px + (1 - var(--w))*(180% + {G}px))','opacity:1;')
# what we do, ίδιο με πριν
k.append('@keyframes cxR{0%{opacity:.28}100%{opacity:1}}')
r.append(f'{P}.wx .wxr,{P}.wx .wxr.on{{animation:cxR linear both;animation-duration:1ms;animation-timeline:view(block);animation-range:cover 35% cover 42%}}')
for x in ('.wxn','.ds','.no'): r.append(f'{P}.wx .wxr {x}{{animation:none}}')
css=CSS+'\n'+'\n'.join(k)+'\n@media (max-width:767px){@supports (animation-timeline:view()){\n'+'\n'.join(r)+'\n}}\n'
MARK='/* CAPABILITIES ΚΙΝΗΤΟ (22 DEC 2026) */'
HV='https://cdn.jsdelivr.net/gh/BiographStudio/biograph-media@__SHA2__/cap-22dec-b/'
def patch(h):
    a=h.index(MARK);b=h.index('</style>',a);h=h[:a]+MARK+css+h[b:]
    for f in('cap-hands-m-hevc.mp4','cap-hands-m.mp4','cap-hands-m.jpg'):
        h,n=re.subn(r'https://cdn\.jsdelivr\.net/gh/BiographStudio/biograph-media@\w+/cap-22dec/'+re.escape(f),HV+f,h);assert n==1,(f,n)
    return h
if __name__=='__main__':
    for p in('capabilities','el-capabilities'):
        open('n2-'+p+'.html','w').write(patch(open('new-'+p+'.html').read()))
    open('cap2.css','w').write(css);print(len(css))
