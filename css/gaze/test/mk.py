import re,sys
h=open('../c2.html').read()
a=h.index('<div class="bgp bgp-cap">')
# τα style blocks της σελίδας πριν από το bgp-cap ανήκουν στο ίδιο code block
s0=h.rfind('<style',0,a); s1=h.rfind('<style',0,s0)
print(repr(h[s0:s0+80]),repr(h[a-200:a][:200]),h[s0:a].count('scroll-snap'),file=sys.stderr)
i=h.index('<div id="how" class="gzw">');sty=h.rfind('<style',0,i);e=h.index('</section></div>',i)+len('</section></div>')
print('chunk',sty,i,'inside bgp',a<sty,file=sys.stderr)
v9=open('../biograph-media/css/gaze/live/cap-en.txt').read()
blk=h[s0:sty]+v9+h[e:h.index('</div>',e)]
OLD='animation-range:entry 82% exit 18%,entry 82% exit 18%'
assert blk.count(OLD)==1
def w(n,b):open(n,'w').write('<!doctype html><html lang=en><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>body{margin:0;background:#000}*{box-sizing:border-box}</style></head><body><div id=page>'+b+'</div></div></div></div><footer style="height:420px;background:#0b0b0b"></footer></body></html>')
w('old.html',blk)
new=blk.replace(OLD,'animation-range:contain -18svh contain 288svh,contain -18svh contain 80svh')
w('free.html',new)
EX='''
/* ΕΞΟΔΟΣ ΧΩΡΙΣ ΣΚΑΛΩΜΑ (23 DEC 2026): το snap ισχύει μόνο ανάμεσα στις στάσεις. Μετά την τελευταία και πριν την πρώτη το scroll είναι ελεύθερο */
html body #page .bgp-cap .anA:before,html body #page .bgp-cap .anA:after,html body #page #how .gzo:before,html body #page #how .gzo:after{content:"";position:absolute;left:0;width:1px;height:100svh;pointer-events:none;scroll-snap-align:start;top:-100svh}
html body #page .bgp-cap .anA:after{top:388svh}
html body #page #how .gzo:after{top:180svh}
'''
NEW='animation-range:contain -8svh contain 286svh,contain -8svh contain 78svh'
R0='@media (max-width:767px){@supports (animation-timeline:view()){\nhtml body #page .bgp-cap .anA .stk{'
print('anchors',blk.count(R0),blk.count('.anA:before'),blk.count('.anA:after'),blk.count('.gzo:before'),file=sys.stderr)
b2=blk.replace(OLD,NEW);i=b2.index(NEW)+len(NEW)+1
w('fix.html',b2[:i]+EX+b2[i:])
DK='''
/* ΥΠΟΛΟΓΙΣΤΗΣ: ΕΞΟΔΟΣ ΧΩΡΙΣ ΣΚΑΛΩΜΑ (23 DEC 2026) */
@keyframes cxP{0%,100%{scroll-snap-type:y proximity}}
@media (min-width:768px){@supports (animation-timeline:view()){
html:has(#page .bgp-cap){scroll-snap-type:none;timeline-scope:--zA,--zB;animation:cxP 1ms linear,cxP 1ms linear;animation-timeline:--zA,--zB;animation-range:contain 0px contain calc(100% - 12px),contain 0px contain 308px}
html body #page .bgp-cap .anA{view-timeline:--an block,--zA block}
/* ίδιο βήμα με το Websites first: 160px ανά στάση, ώστε ένα κλικ της ρόδας να πηγαίνει στην επόμενη */
html body #page #how .gzo{height:calc(320px + 100lvh)!important}
html body #page #how .gzo .s:nth-of-type(2){top:160px!important}
html body #page #how .gzo .s:nth-of-type(3){top:320px!important}
html body #page #how .gzo .st{animation-range:contain 0px contain 320px,cover 62svh cover 63svh}
}}
'''
k=b2[:i]+EX+b2[i:]
j=k.index('</style>',k.index(EX))
FIX=k[:j]+DK+k[j:]
w('fix.html',FIX)
pg=open('../biograph-media/css/gaze/live/page-en.txt').read()
w('page.html',pg)
