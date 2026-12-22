import re,sys
CSS=open('cap.css').read()
KEYS=['action','type','grid','image','colour','code']
def pct(x): return f'{x:.2f}%'
# timeline (percent of pin distance)
O0,O1=7,30      # opening
S=[30+i*7.5 for i in range(7)]  # six layers 30..75
C0,C1=76,92     # closing + slide
k=[]
tl='animation-timeline:--an;animation-range:contain 0 contain 100%;animation-duration:1ms;animation-timing-function:linear;animation-fill-mode:both'
P='html body #page .bgp-cap '
ease='cubic-bezier(.45,.05,.55,.95)'
closed='translate3d(0,0,0) rotateX(0deg) rotateZ(0deg) scale(1)'
opened='translate3d(var(--ox),var(--oy),0) rotateX(54deg) rotateZ(-36deg) scale(var(--os))'
k.append(f'@keyframes cxS{{0%,{O0}%{{transform:{closed};animation-timing-function:{ease}}}{O1}%,{C0}%{{transform:{opened};animation-timing-function:{ease}}}{C1-4}%,100%{{transform:{closed}}}}}')
rules=[f'{P}.anA .stk3{{animation-name:cxS;{tl}}}']
for i in range(1,6):
    k.append(f'@keyframes cxL{i}{{0%,{O0}%{{transform:translateZ(0);animation-timing-function:{ease}}}{O1}%,{C0}%{{transform:translateZ({i*92}px);animation-timing-function:{ease}}}{C1-4}%,100%{{transform:translateZ(0)}}}}')
for i in range(6):
    key=KEYS[5-i]; j=KEYS.index(key); a,b=S[j],S[j+1]
    f=1.6
    k.append(f'@keyframes cxD{i}{{0%,{O1-3}%{{opacity:1}}'+(f'{O1}%{{opacity:1}}' if j==0 else f'{O1}%,{pct(a-f/2)}{{opacity:.22}}{pct(a+f/2)}{{opacity:1}}')+f'{pct(b-f/2)}{{opacity:1}}'+(f'{pct(b+f/2)},{C0}%{{opacity:.22}}' if j<5 else f'{C0}%{{opacity:1}}')+f'{C0+4}%,100%{{opacity:1}}}}')
    nm=(f'cxL{i},' if i else '')+f'cxD{i}'
    rules.append(f'{P}.anA .L[style*="--i:{i}"]{{transform:none;animation-name:{nm};{tl}}}')
    # caption + dot
    k.append(f'@keyframes cxC_{key}{{0%,{pct(a-f/2 if j else O1-5)}{{opacity:0}}{pct(a+f/2 if j else O1-1)},{pct(b-f/2)}{{opacity:1}}{pct(b+f/2)},100%{{opacity:0}}}}')
    rules.append(f'{P}.anA .rd .rx[data-k={key}],{P}.anA .dt[data-k={key}]:after{{animation-name:cxC_{key};{tl}}}')
fade=lambda n,s:k.append(f'@keyframes {n}{{{s}}}')
fade('cxE',f'0%,{O0+2}%{{opacity:0}}{O0+10}%,{C0+2}%{{opacity:1}}{C1-6}%,100%{{opacity:0}}')
fade('cxSh',f'0%,{O0}%{{opacity:1}}{O0+8}%,{C0+6}%{{opacity:0}}{C1-4}%,100%{{opacity:1}}')
fade('cxW',f'0%,{O0+3}%{{color:#fff}}{O0+13}%,{C0+2}%{{color:#1b1613}}{C1-7}%,100%{{color:#fff}}')
fade('cxB',f'0%,{O0+3}%{{color:#fff;border-color:rgba(255,255,255,.62);background-color:rgba(255,255,255,.16)}}{O0+13}%,{C0+2}%{{color:#1b1613;border-color:#1b1613;background-color:rgba(27,22,19,.06)}}{C1-7}%,100%{{color:#fff;border-color:rgba(255,255,255,.62);background-color:rgba(255,255,255,.16)}}')
fade('cxC1',f'0%,{O0+6}%{{opacity:1}}{O0+13}%,100%{{opacity:0}}')
fade('cxC2',f'0%,{C0}%{{opacity:0}}{C0+2.5}%,{C1-6}%{{opacity:1}}{C1-3}%,100%{{opacity:0}}')
fade('cxC3',f'0%,{C1-3}%{{opacity:0}}{C1}%,100%{{opacity:1}}')
fade('cxP',f'0%,{O0+6}%{{opacity:1}}{O0+13}%,{C0}%{{opacity:0}}{C0+3}%,100%{{opacity:1}}')
fade('cxP1','0%{transform:scaleX(0)}'+f'{C0}%,100%{{transform:scaleX(1)}}')
fade('cxP2',f'0%,{C0}%{{transform:scaleX(0)}}100%{{transform:scaleX(1)}}')
# three phones: one calm slide, same size
G='26px'
sl='88%'
fade('cxS1',f'0%,{C1-5}%{{transform:none;animation-timing-function:{ease}}}99%,100%{{transform:translateX(calc(-100% - {G}))}}')
fade('cxS2',f'0%,{C1-6}%{{opacity:0;transform:translateX(calc(180% + {G}))}}{C1-5}%{{opacity:1;transform:translateX(calc(180% + {G}));animation-timing-function:{ease}}}99%,100%{{opacity:1;transform:none}}')
fade('cxS3',f'0%,{C1-6}%{{opacity:0;transform:translateX(calc(280% + {G} + {G}))}}{C1-5}%{{opacity:1;transform:translateX(calc(280% + {G} + {G}));animation-timing-function:{ease}}}99%,100%{{opacity:1;transform:translateX(calc(100% + {G}))}}')
R=lambda s,n:rules.append(','.join(P+x for x in s.split(','))+f'{{animation-name:{n};{tl}}}')
R('.anA .L:before,.anA .ex','cxE');R('.anA .sh3','cxSh')
R('.anA .L [style*="--lw"]','cxW');R('.anA .L .bt.gl.lg','cxB')
R('.anA .capx .c1','cxC1');R('.anA .capx .c2','cxC2');R('.anA .capx .c3','cxC3')
R('.anA .bar3','cxP');R('.anA .bar3.b2 i:first-child:after','cxP1');R('.anA .bar3.b2 i:nth-child(2):after','cxP2')
R('.anA .sl.s1','cxS1');R('.anA .sl.s2','cxS2');R('.anA .sl.s3','cxS3')
# what we do: cumulative
k.append('@keyframes cxR{0%{opacity:.28}100%{opacity:1}}')
rules.append(f'{P}.wx .wxr,{P}.wx .wxr.on{{animation:cxR linear both;animation-duration:1ms;animation-timeline:view(block);animation-range:cover 35% cover 42%}}')
for x in ('.wxn','.ds','.no'): rules.append(f'{P}.wx .wxr {x}{{animation:none}}')
css=CSS+'\n'+''.join(x+'\n' for x in k)+'@media (max-width:767px){@supports (animation-timeline:view()){\n'+'\n'.join(rules)+'\n}}\n'
MARK='/* CAPABILITIES ΚΙΝΗΤΟ (22 DEC 2026) */'
V='https://cdn.jsdelivr.net/gh/BiographStudio/biograph-media@__SHA__/cap-22dec/'
def patch(h,el):
    def rep(a,b,n=1):
        nonlocal h
        c=h.count(a)
        assert c==n,(a[:80],c); h=h.replace(a,b)
    rep('@supports (animation-timeline:view()){html:has(.bgp-cap){scroll-snap-type:y proximity}}','@media (min-width:768px){@supports (animation-timeline:view()){html:has(.bgp-cap){scroll-snap-type:y proximity}}}')
    rep('href="#contact"','href="%s"'%('/el-contact' if el else '/contact'))
    a=h.index('class="cta fzc" href="mailto:'); b=h.index('"',a+24); h=h[:a]+'class="cta fzc" href="%s'%('/el-contact' if el else '/contact')+h[b:]
    vids=re.findall(r'<video src="[^"]*(?:cap-liquid|cap-hands-rise5)\.mp4"[^>]*></video>',h);assert len(vids)==2,len(vids)
    at='autoplay muted loop playsinline webkit-playsinline preload="auto" disablepictureinpicture disableremoteplayback'
    h=h.replace(vids[0],f'<video {at}><source src="{V}cap-liquid.mp4" type="video/mp4"></video>')
    h=h.replace(vids[1],f'<video {at}><source media="(max-width:767px)" src="{V}cap-hands-m-hevc.mp4" type="video/mp4; codecs=&quot;hvc1.1.6.L150.B0&quot;"><source media="(max-width:767px)" src="{V}cap-hands-m.mp4" type="video/mp4"><source media="(min-width:768px)" src="{V}cap-hands-d.mp4" type="video/mp4"></video>')
    m=re.search(r'<section class="hands">\s*(<img[^>]*>)',h)
    h=h.replace(m[1],f'<picture><source media="(max-width:767px)" srcset="{V}cap-hands-m.jpg">{m[1]}</picture>')
    a=h.index('<section class="hero">'); h=h[:a]+'<style>'+MARK+css+'</style>\n'+h[a:]
    return h
if __name__=='__main__':
    sha=sys.argv[1] if len(sys.argv)>1 else '__SHA__'
    for p in('capabilities','el-capabilities'):
        s=open(p+'.html').read(); open('new-'+p+'.html','w').write(patch(s,p[:2]=='el').replace('__SHA__',sha))
    open('cap-22dec.css','w').write(css)
