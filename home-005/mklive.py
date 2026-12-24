import gen10 as g
for l in g.L:
    o=g.live(l);open(f'{g.D}/live-{l}.html','w').write(o);print(l,len(o),'πτώση',g.V[l][4],'τέλος',g.V[l][3])
