# Το πέπλο: το τελικό λογότυπο του Prosopon. Δίνει γεωμετρία, SVG και PNG
src=open('/tmp/lg/mk.py').read();exec(src[:src.index("# 1 Η διαγώνιος")])
f,gs,cm=font('InterTight-latin.woff2',500);x=0;G=[];OC=[];u=f['head'].unitsPerEm;cap=f['OS/2'].sCapHeight
for ch in 'PROSOPON':
    n=cm[ord(ch)];p=SVGPathPen(gs,ntos=lambda v:f'{v:.0f}');gs[n].draw(TransformPen(p,(1,0,0,-1,x,cap)));G.append(p.getCommands())
    b=BoundsPen(gs);gs[n].draw(b)
    if ch=='O':OC.append((x+(b.bounds[0]+b.bounds[2])/2,b.bounds[2]-b.bounds[0],b.bounds[3]-b.bounds[1]))
    if ch=='P' and x==0:X0=b.bounds[0]
    X1=x+b.bounds[2];x+=gs[n].width-.045*u
BL=[0,.006,.016,.032,.055,.085,.12,.16]
W=X1-X0;PAD=.3*cap
def svg(kind,color='currentColor',idp='v',q=1,pad=0,skip=()):   # kind: veil, rev, sharp
    B={'veil':BL,'rev':BL[::-1],'sharp':[0]*8}[kind];o=''
    for i,g in enumerate(G):
        if i in skip:continue
        s=B[i]*cap*q
        if s:o+=f'<filter id="{idp}{i}" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="{s:.0f}"/></filter>'
        o+=f'<path d="{g}"'+(f' filter="url(#{idp}{i})"' if s else '')+'/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X0-pad:.0f} {-pad:.0f} {W+2*pad:.0f} {cap+2*pad:.0f}" fill="{color}">{o}</svg>'
def hole():   # λευκό φύλλο με άνοιγμα στο εξωτερικό σχήμα του μεσαίου Ο
    c=OC[1][0];o=G[4].split('Z')[0]+'Z'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{X0:.0f} 0 {W:.0f} {cap:.0f}" fill="#fff"><path fill-rule="evenodd" d="M{c-14000:.0f} -30000H{c+14000:.0f}V31500H{c-14000:.0f}Z{o}"/></svg>'
if __name__=='__main__':
    print('W/cap',W/cap,'O',[((c-X0)/W,w/W,h/W) for c,w,h in OC])
    open('/tmp/lg/prosopon-veil.svg','w').write(svg('veil','#0b0b0b',pad=PAD));open('/tmp/lg/prosopon-veil-white.svg','w').write(svg('veil','#fff',pad=PAD));open('/tmp/lg/wm3d.svg','w').write(svg('veil','#fff',pad=PAD,q=.8))
