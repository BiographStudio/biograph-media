# Παράγει τα δύο sections του λογοτύπου (σχέδιο + κτίριο) για EN/ΕΛ. Κλάσεις lx-.
d=open('/root/ae/ae.d').read()
DUR=14
W,H=1692,1156;M=60
KF=[]
def kf(name,frm,to,a,b,ease='cubic-bezier(.45,0,.2,1)'):
    KF.append(f'@keyframes {name}{{0%,{a}%{{{frm};animation-timing-function:{ease}}}{b}%,100%{{{to}}}}}');return f'animation:{name} {DUR}s linear infinite'
use=lambda c='':f'<svg class="lx-g {c}" viewBox="-253596 -39510 28011 19121" aria-hidden="true"><use href="#lxae"/></svg>'
el=[]
# άξονες κανάβου
for i,(x,l) in enumerate([(0,'A'),(47.9,'B'),(100,'C')]):
    s=kf(f'lxv{i}','transform:scaleY(0)','transform:none',1+i*2,10+i*2);o=kf(f'lxvb{i}','opacity:0','opacity:1',0+i*2,3+i*2,'linear')
    el.append(f'<i class="lx-v" style="left:{x}%;{s}"></i><b class="lx-b" style="left:{x}%;top:var(--bt);{o}">{l}</b>')
for i,(y,l) in enumerate([(0,'1'),(43.8,'2'),(100,'3')]):
    s=kf(f'lxh{i}','transform:scaleX(0)','transform:none',5+i*2,15+i*2);o=kf(f'lxhb{i}','opacity:0','opacity:1',4+i*2,7+i*2,'linear')
    el.append(f'<i class="lx-h" style="top:{y}%;{s}"></i><b class="lx-b" style="top:{y}%;left:var(--bl);{o}">{l}</b>')
# χαράξεις: ελλείψεις των δύο κύκλων, κέντρα, άξονες κλίσης
con=kf('lxco','opacity:0','opacity:1',15,24,'linear')
el.append(f'<svg class="lx-c" viewBox="0 0 {W} {H}" style="{con}" aria-hidden="true"><g fill="none" vector-effect="non-scaling-stroke"><ellipse cx="404" cy="818" rx="404" ry="338"/><ellipse cx="1254" cy="578" rx="438" ry="578"/><ellipse class="s" cx="449" cy="818" rx="267" ry="272"/><path d="M190 1156L620 476M980 1156L1530 0M404 440V1196M1254 -40V1196"/><path class="k" d="M384 818h40M404 798v40M1234 578h40M1254 558v40"/></g></svg>')
# έδαφος: γραμμή βάσης με διαγράμμιση
gr=kf('lxgr','opacity:0','opacity:1',18,25,'linear')
el.append(f'<div class="lx-gd" style="{gr}"></div>')
# περίγραμμα με φως που χαράζει
a=kf('lxo1','transform:translate3d(-100%,0,0)','transform:none',24,42,'linear');b=kf('lxo2','transform:translate3d(100%,0,0)','transform:none',24,42,'linear')
KF.append('@keyframes lxed{0%,24%{transform:none;opacity:0}25%{opacity:1}41%{opacity:1}42%,100%{transform:translate3d(100%,0,0);opacity:0}}')
el.append(f'<div class="lx-w" style="{a}"><div style="{b}"><div>{use("ol")}</div></div></div><div class="lx-e" style="animation:lxed {DUR}s linear infinite"></div>')
# διαγράμμιση τομής και μετά γέμισμα
a=kf('lxs1','transform:translate3d(0,100%,0)','transform:none',41,52);b=kf('lxs2','transform:translate3d(0,-100%,0)','transform:none',41,52)
el.append(f'<div class="lx-w" style="{a}"><div style="{b}"><div>{use("ha")}</div></div></div>')
a=kf('lxf1','transform:translate3d(0,100%,0)','transform:none',55,68);b=kf('lxf2','transform:translate3d(0,-100%,0)','transform:none',55,68)
el.append(f'<div class="lx-w" style="{a}"><div style="{b}"><div>{use("so")}</div></div></div>')
# διαστάσεις σε μονάδες λεπτής γραμμής
dm=kf('lxdm','opacity:0','opacity:1',64,71,'linear')
el.append(f'<div class="lx-d" style="{dm}"><span class="x" style="left:0;width:47.9%"><em>13.5</em></span><span class="x" style="left:47.9%;width:52.1%"><em>14.7</em></span><span class="y"><em>19.3</em></span></div>')
MASTER='@keyframes lxall{0%{opacity:0}2%,95%{opacity:1}99.5%,100%{opacity:0}}'
css='''/* AETHER 12.0: THE LOGO, ΣΧΕΔΙΟ (LOOP) + ΚΤΙΡΙΟ (VIDEO LOOP), ΧΩΡΙΣ SCROLL */
.bgp-ae .lxd,.bgp-ae .lxk{height:auto;min-height:100svh;overflow:hidden;position:relative;display:flex;flex-direction:column;z-index:2}
.bgp-ae .lxd{background:radial-gradient(120% 90% at 50% 42%,#24385f 0,#172747 48%,#0d1730 100%);color:#f3ede2;--W:min(36vw,44svh);--bt:-15%;--bl:-14%;--ac:#e6b892;--ln:rgba(240,230,212,.34)}
.bgp-ae .lxd .head,.bgp-ae .lxk .head{position:relative;inset:auto;margin:0 auto;padding:var(--head-top) var(--m) 0;z-index:3;flex:none}
.bgp-ae .lxd .head .ttl,.bgp-ae .lxd .lx-cap b{color:#f3ede2}.bgp-ae .lxd .head .body,.bgp-ae .lxd .lx-cap span{color:rgba(243,237,226,.78)}
.bgp-ae .lx-grid{position:absolute;inset:0;--u:calc(var(--W)/28.2);background:linear-gradient(rgba(240,230,212,.085) 1px,transparent 1px) 50% 50%/calc(var(--u)*5) calc(var(--u)*5),linear-gradient(90deg,rgba(240,230,212,.085) 1px,transparent 1px) 50% 50%/calc(var(--u)*5) calc(var(--u)*5),linear-gradient(rgba(240,230,212,.032) 1px,transparent 1px) 50% 50%/var(--u) var(--u),linear-gradient(90deg,rgba(240,230,212,.032) 1px,transparent 1px) 50% 50%/var(--u) var(--u);-webkit-mask-image:radial-gradient(90% 80% at 50% 50%,#000 35%,transparent);mask-image:radial-gradient(90% 80% at 50% 50%,#000 35%,transparent)}
.bgp-ae .lx-st{flex:1;display:flex;align-items:center;justify-content:center;position:relative;padding:calc(var(--W)*.15 + 28px) 0 calc(var(--W)*.13 + 26px)}
.bgp-ae .lx-mk{position:relative;width:var(--W);aspect-ratio:1692/1156;animation:lxall DURs linear infinite;margin-left:0}
.bgp-ae .lx-v,.bgp-ae .lx-h{position:absolute;display:block;background:var(--ln)}
.bgp-ae .lx-v{top:var(--bt);height:calc(100% + var(--W)*.2);width:1px;transform-origin:50% 0}.bgp-ae .lx-h{left:var(--bl);width:calc(100% + var(--W)*.24);height:1px;transform-origin:0 50%}
.bgp-ae .lx-b{position:absolute;width:26px;height:26px;margin:-13px 0 0 -13px;border:1px solid var(--ac);border-radius:50%;background:#1a2b4d;color:var(--ac);font-size:12px;font-weight:400;line-height:24px;text-align:center}
.bgp-ae .lx-b[style*="--bt"]{margin-top:-26px}.bgp-ae .lx-b[style*="--bl"]{margin-left:-26px}
.bgp-ae .lx-c{position:absolute;inset:0;width:100%;height:100%;overflow:visible}.bgp-ae .lx-c *{vector-effect:non-scaling-stroke}.bgp-ae .lx-c ellipse{stroke:rgba(230,184,146,.62);stroke-width:1}.bgp-ae .lx-c .s,.bgp-ae .lx-c path{stroke:rgba(240,230,212,.3);stroke-width:1;stroke-dasharray:7 4 1 4}.bgp-ae .lx-c .k{stroke:var(--ac);stroke-dasharray:none}
.bgp-ae .lx-gd{position:absolute;left:var(--bl);width:calc(100% + var(--W)*.24);top:100%;height:9px;background:repeating-linear-gradient(135deg,rgba(240,230,212,.42) 0 1px,transparent 1px 6px);-webkit-mask-image:linear-gradient(90deg,transparent,#000 12% 88%,transparent);mask-image:linear-gradient(90deg,transparent,#000 12% 88%,transparent)}
.bgp-ae .lx-g{display:block;width:100%;height:100%;overflow:visible}.bgp-ae .lx-w{position:absolute;inset:-3px;overflow:hidden}.bgp-ae .lx-w>div{position:absolute;inset:0}.bgp-ae .lx-w>div>div{position:absolute;inset:3px}
.bgp-ae .lx-g.ol{fill:none;stroke:#f3ede2;stroke-width:1.5}.bgp-ae .lx-g.ha{fill:url(#lxha)}.bgp-ae .lx-g.so{fill:url(#lxso)}
.bgp-ae .lx-e{position:absolute;top:-10%;height:120%;left:0;width:100%}.bgp-ae .lx-e::before{content:"";position:absolute;left:-60px;top:0;bottom:0;width:60px;background:linear-gradient(90deg,transparent,rgba(230,184,146,.2))}.bgp-ae .lx-e::after{content:"";position:absolute;left:-1px;top:0;bottom:0;width:1.5px;background:linear-gradient(transparent,#ffe2c8 20% 80%,transparent)}
.bgp-ae .lx-d{position:absolute;inset:0;color:var(--ac);font-size:13px;font-weight:400}.bgp-ae .lx-d em{font-style:normal}
.bgp-ae .lx-d .x{position:absolute;top:calc(100% + var(--W)*.095);border-top:1px solid var(--ac);text-align:center;height:0}.bgp-ae .lx-d .x em{position:relative;top:8px;display:inline-block;line-height:1}
.bgp-ae .lx-d .y{position:absolute;left:calc(100% + var(--W)*.075);top:0;bottom:0;border-left:1px solid var(--ac);display:flex;align-items:center}.bgp-ae .lx-d .y em{padding-left:8px}
.bgp-ae .lx-d span::before,.bgp-ae .lx-d span::after{content:"";position:absolute;width:11px;height:1px;background:var(--ac);transform:rotate(-45deg)}.bgp-ae .lx-d .x::before{left:-5.5px;top:-1px}.bgp-ae .lx-d .x::after{right:-5.5px;top:-1px}.bgp-ae .lx-d .y::before{left:-6px;top:0}.bgp-ae .lx-d .y::after{left:-6px;bottom:0}
.bgp-ae .lx-cap{position:relative;z-index:3;flex:none;text-align:center;margin:0 auto;max-width:640px;padding:0 var(--m) var(--lxb,64px)}.bgp-ae .lx-cap b{display:block;font-size:30px;font-weight:300;letter-spacing:-.02em;line-height:1.15}.bgp-ae .lx-cap span{display:block;font-size:17px;font-weight:300;line-height:1.5;margin-top:12px;text-wrap:balance}
.bgp-ae .lxk{background:#e6e0d8;color:#0b0b0b;justify-content:space-between}.bgp-ae .lxk .lx-vd{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}.bgp-ae .lxk .lx-vd.m{display:none}
.bgp-ae .lxk .head .ttl,.bgp-ae .lxk .lx-cap b{color:#0b0b0b}.bgp-ae .lxk .head .body,.bgp-ae .lxk .lx-cap span{color:rgba(11,11,11,.72)}
@media (max-width:767px){.bgp-ae .lxd{--W:min(calc(100vw - 118px),40svh);--bl:-13%;--lxb:56px}.bgp-ae .lxk{--lxb:56px}.bgp-ae .lx-cap b{font-size:22px}.bgp-ae .lx-cap span{font-size:15px;margin-top:8px}.bgp-ae .lx-d{font-size:12px}.bgp-ae .lx-b{width:22px;height:22px;line-height:20px;margin:-11px 0 0 -11px}.bgp-ae .lx-b[style*="--bt"]{margin-top:-22px}.bgp-ae .lx-b[style*="--bl"]{margin-left:-22px}.bgp-ae .lxk .lx-vd.d{display:none}.bgp-ae .lxk .lx-vd.m{display:block}}
'''.replace('DURs',f'{DUR}s')+MASTER+''.join(KF)
defs=f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><path id="lxae" vector-effect="non-scaling-stroke" d="{d}"/><pattern id="lxha" width="520" height="520" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="110" height="520" fill="#e6b892"/></pattern><linearGradient id="lxso" x1="0" y1="0" x2=".25" y2="1"><stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#e9dcc8"/></linearGradient></defs></svg>'
TX={'en':(('The logo','A quiet serif wordmark, built around one ligature: æ.','Two letters, one shared stroke.','The stems are three times the hairline. One crossbar runs through both letters and holds them together.'),
('From mark to building','Seen from above, it is the logo. From the street, it is a place.','33 floors, one for every development.','The outline becomes the plan. Every curve turns into a wall, every counter into a courtyard.')),
'el':(('Το λογότυπο','Ένα διακριτικό serif λογότυπο, χτισμένο γύρω από ένα δίψηφο σύμπλεγμα: æ.','Δύο γράμματα, μία κοινή γραμμή.','Οι κορμοί έχουν τριπλάσιο πάχος από τη λεπτή γραμμή. Μία οριζόντια περνά και από τα δύο γράμματα και τα κρατά μαζί.'),
('Από το σήμα στο κτίριο','Από ψηλά είναι το λογότυπο. Από τον δρόμο είναι ένας τόπος.','33 όροφοι, ένας για κάθε έργο.','Το περίγραμμα γίνεται κάτοψη. Κάθε καμπύλη γίνεται τοίχος και κάθε κενό αίθριο.'))}
def sections(lang,base):
    a,b=TX[lang];h=lambda t:f'<div class="head"><h2 class="ttl">{t[0]}</h2><p class="body">{t[1]}</p></div>';c=lambda t:f'<div class="lx-cap"><b>{t[2]}</b><span>{t[3]}</span></div>'
    v=lambda k:f'<video class="lx-vd {k}" src="{base}ae-building-{k}.mp4" poster="{base}ae-building-{k}.jpg" autoplay muted loop playsinline webkit-playsinline preload="auto" disablepictureinpicture disableremoteplayback></video>'
    return f'<style>{css}</style>{defs}<section class="asc lxd" id="aLd"><div class="lx-grid"></div>{h(a)}<div class="lx-st"><div class="lx-mk" role="img" aria-label="Aether Development mark">{"".join(el)}</div></div>{c(a)}</section>\n<section class="asc lxk" id="aLk">{v("d")}{v("m")}{h(b)}{c(b)}</section>'
if __name__=='__main__':
    import json,sys;json.dump({l:sections(l,sys.argv[1]) for l in TX},open('/root/ae/patch/logo2.json','w'),ensure_ascii=False)
