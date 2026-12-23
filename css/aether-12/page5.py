s=open('/root/ae/page4.py').read()
s=s.replace("aether-12/v4/","aether-12/v5/")
D=open('/root/ae/cnt.txt').read()
a=s.index("A=[(");b=s.index("def mid")
s=s[:a]+'''A=[('1','Η γραμμή','Σύσταση','Μία λεπτή γραμμή, η ίδια που ενώνει τα δύο γράμματα του æ. Ένα φως την περνά αργά, από την ιδέα στην εφαρμογή. Τίποτα άλλο.'),
('2','Το άνοιγμα','','Το κενό του e, μόνο περίγραμμα, σαν άνοιγμα σε τοίχο. Μέσα του ανεβαίνει και σβήνει ένα απαλό φως.')]
D=open('/root/ae/cnt.txt').read()
EL={'1':'<i class="ln"><i></i></i>',
'2':f'<svg viewBox="-1 -1 102 HH" width="102"><defs><clipPath id="cp"><path d="{D}"/></clipPath><linearGradient id="gl" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fbf0e4" stop-opacity=".95"/><stop offset=".55" stop-color="#f0a47c" stop-opacity=".5"/><stop offset="1" stop-color="#f0a47c" stop-opacity="0"/></linearGradient></defs><g clip-path="url(#cp)"><rect class="gw" x="0" y="0" width="100" height="HI" fill="url(#gl)"/></g><path d="{D}" fill="none" stroke="#fbf0e4" stroke-width="1" vector-effect="non-scaling-stroke"/></svg>',
'3':'<i class="br"><i class="t"></i><i class="k"></i></i>'}
'''+s[b:]
import re
hh=max(float(t.split()[1]) for t in re.split('[ML]',D.strip('Z')) if t)
s=s.replace('HH',f'{hh+2:.1f}').replace('HI',f'{hh:.1f}')
s=s.replace('''<img src="{k}a.jpg" alt=""><img class="n" src="{k}b.jpg" alt="">''','''{EL[k]}''')
a=s.index("/* το στοιχείο");b=s.index("</style></head>")
s=s[:a]+'''/* το στοιχείο: καθαρή γραμμή, κίνηση μόνο transform/opacity, loop χωρίς scroll */
.bgp-ae .lx-mid.has{align-items:center;gap:clamp(64px,7vw,112px);padding:96px var(--m)}
.lx-el{flex:none;display:flex;justify-content:center}.lx-el i{display:block}
.ln{position:relative;width:1px;height:176px;overflow:hidden;background:rgba(251,240,228,.34)}
.ln>i{position:absolute;left:0;top:0;width:1px;height:45%;background:linear-gradient(transparent,#fff 80%,transparent);animation:ln 5s cubic-bezier(.45,0,.35,1) infinite}
@keyframes ln{0%{transform:translateY(-100%)}75%,100%{transform:translateY(230%)}}
.lx-el svg{display:block;width:112px;height:auto;overflow:visible}.gw{animation:gw 8s ease-in-out infinite alternate}@keyframes gw{0%,8%{transform:translateY(38%);opacity:.55}92%,100%{transform:none;opacity:1}}
.gw{transform-box:fill-box}
.br{display:flex!important;gap:21px;height:176px}.br i{height:100%;background:#fbf0e4}.br .t{width:3px}.br .k{width:9px}
.br i{animation:br 8s ease-in-out infinite}.br .k{animation-delay:-4s}@keyframes br{0%,100%{opacity:1}50%{opacity:.42}}
@media(max-width:767px){:root{--m:20px}body{font-size:15px}.in{padding:67px 20px 32px}.in h2,.ttl{font-size:30px}.in h2,.head .ttl{margin-bottom:11.2px}
.bgp-ae .lx-mid.has{padding:43px 0;gap:40px}.bgp-ae .lx-mid.has .lx-cap{flex:none;padding:0 20px}.ln{height:128px}.br{height:112px}.lx-el svg{width:96px}}
'''+s[b:]
s=s.replace('Τρεις επιλογές','Δύο επιλογές').replace('Το αίθριο, Ο ορίζοντας, Τα μεγέθη','Η γραμμή, Το άνοιγμα')
exec(s)
