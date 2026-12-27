import sys
def G(k,s,c='currentColor',st=None):
    sw=st or 9
    r=50-sw/2
    base=f'<circle cx="50" cy="50" r="{r}" fill="none" stroke="{c}" stroke-width="{sw}"/>'
    f={'o':'','f':f'<circle cx="50" cy="50" r="50" fill="{c}"/>','h':f'<path d="M50 0a50 50 0 0 1 0 100z" fill="{c}"/>'}[k]
    return f'<svg viewBox="0 0 100 100" style="width:{s};height:{s};flex:none;display:block">{base}{f}</svg>'
sys.path.insert(0,'/tmp/lg');import veil
_n=[0]
def WM(px,c='currentColor'):   # Το πέπλο· px όπως πριν (μέγεθος γραμμάτων), πιο ήπιο θόλωμα στα μικρά
    _n[0]+=1;w=px*5.62;q=.62 if px<60 else 1
    return f'<div class="wm" style="width:{w:.0f}px;color:{c}">'+veil.svg('veil',idp=f'w{_n[0]}',q=q).replace('<svg ','<svg style="display:block;width:100%;overflow:visible" ')+'</div>'
def HD(c='#0b0b0b',on=''):
    return f'<header style="color:{c}">{WM(34,c)}<span class="bg"><i></i><i></i></span></header>'
css='''@font-face{font-family:Jost;src:url(Jost-latin.woff2);font-weight:300 600}
*{box-sizing:border-box;margin:0}body{font:400 22px/1.4 Jost;color:#0b0b0b;background:#fff}
.s{width:1920px;height:1080px;position:relative;overflow:hidden;background:#fff}
.wm{flex:none}
header{position:absolute;z-index:9;left:56px;right:56px;top:44px;display:flex;justify-content:space-between;align-items:center}
.bg{width:44px;display:grid;gap:11px}.bg i{height:2px;background:currentColor}
.f{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.a{position:absolute}.cap{font-size:20px;letter-spacing:.01em}h1{font-weight:500;letter-spacing:-.02em;line-height:.9}
.row{display:flex;align-items:center;gap:16px}.bt{display:inline-flex;align-items:center;justify-content:center;height:72px;padding:0 44px;font-size:21px;background:#0b0b0b;color:#fff}'''
S=[]
# 1 home: διάφανο πάνω στο φιλμ
NAV=lambda c,on=0:f'<div class="a" style="left:0;right:0;top:44px;display:flex;justify-content:center;gap:56px;font-size:28px;line-height:34px;color:{c}">'+''.join(f'<span style="{"font-weight:600" if i==on else "opacity:.8"}">{t}</span>' for i,t in enumerate(['Collection','Chapters','Eyewear','Tailoring']))+'</div>'
S.append(f'''<div class="s" style="background:transparent;color:#fff"><div class="a" style="inset:0;background:linear-gradient(180deg,rgba(0,0,0,.2),transparent 20%,transparent 56%,rgba(10,6,3,.5) 96%)"></div>{HD('#fff')}{NAV('#fff',-1)}
<div class="a" style="left:56px;bottom:30px">{WM(321.7,"#fff")}</div></div>''')
# 2 index accordion
looks=[('l1','50% 20%'),('l11','38% 30%'),('l3','55% 15%'),('l13','50% 34%'),('l2','50% 30%'),('l6','45% 45%'),('l5','56% 40%')]
cols='';x=56;W=1808;g=12;nw=150;big=W-6*(nw+g)
for i,(p,pos) in enumerate(looks):
    w=big if i==3 else nw
    cols+=f'<img src="{p}.jpg" class="a" style="left:{x}px;top:250px;width:{w}px;height:690px;object-fit:cover;object-position:{pos}"><span class="a" style="left:{x}px;top:962px;font-size:26px;{"font-weight:600" if i==3 else "color:#8a867d"}">{i+1}</span>';x+=w+g
bx=56+3*(nw+g)
S.append(f'''<div class="s">{HD()}<h1 class="a" style="left:52px;top:136px;font-size:84px">Seven looks</h1><div class="a cap" style="right:56px;top:176px;font-size:24px;display:flex;gap:40px"><b style="font-weight:600">All</b><span style="color:#8a867d">Tailoring</span><span style="color:#8a867d">Eveningwear</span><span style="color:#8a867d">Outerwear</span></div>{cols}
<div class="a" style="left:{bx+48}px;top:962px;font-size:26px;width:{big-72}px;padding-right:0;display:flex;justify-content:space-between"><span>Feathered coat, every scale cut by hand</span><span>View the look</span></div></div>''')
# 3 look page
sizes=''.join(f'<span style="width:84px;height:84px;display:grid;place-items:center;{"background:#fff;color:#0b0b0b;font-weight:600" if z=="38" else "box-shadow:inset 0 0 0 1px rgba(255,255,255,.3)"}">{z}</span>' for z in['34','36','38','40','42'])
S.append(f'''<div class="s" style="background:#0a0607;color:#f4f3f0"><img src="l2.jpg" class="a" style="left:0;top:-90px;width:1020px;height:1275px;object-fit:cover"><div class="a" style="left:820px;top:0;width:220px;height:100%;background:linear-gradient(90deg,transparent,#0a0607)"></div>{HD('#f4f3f0')}
<div class="a" style="left:1120px;top:226px;width:744px"><div style="font-size:26px;color:#a9a6a0">Look 5</div><h1 style="font-size:148px;margin:14px 0 34px -8px">Armour</h1><p style="font-size:27px;line-height:1.5;width:620px;color:#d9d7d2">Pleated metal lamé, folded by hand over a moulded bodice. Light enough to walk in, loud enough to be heard.</p>
<div style="display:flex;margin:56px 0 24px;font-size:25px;gap:12px">{sizes}</div><div style="font-size:23px;color:#a9a6a0">Size 38. The model wears 36.</div>
<div style="display:flex;gap:16px;margin-top:52px"><span class="bt" style="background:#c40a12;height:80px;font-size:24px">Reserve a tailor</span><span class="bt" style="background:none;box-shadow:inset 0 0 0 1px rgba(255,255,255,.35);height:80px;font-size:24px">See it move</span></div></div>
<div class="a" style="left:1120px;right:56px;bottom:56px;display:flex;justify-content:space-between;font-size:24px;color:#a9a6a0"><span>Material</span><span>Care</span><span>Made to order in six weeks</span></div></div>''')
# 4 editorial
S.append(f'''<div class="s" style="background:#fff"><div class="a" style="left:36px;top:186px;font-size:470px;font-weight:500;letter-spacing:-.045em;line-height:.76;white-space:nowrap">The<br>mask</div>
<img src="red.png" class="a" style="left:850px;top:-60px;width:1070px;height:1605px;object-fit:cover">{HD()}{NAV('#0b0b0b',1)}
<div class="a" style="left:56px;bottom:56px;display:flex;align-items:center;gap:44px"><span class="bt" style="height:92px;width:320px;font-size:30px">Watch the film</span><span style="font-size:28px;line-height:1.3;width:420px">Cover the face and the rest begins to speak.</span></div><div class="a row" style="right:56px;bottom:72px;gap:20px;color:#fff">{G('o','40px')}{G('f','62px')}{G('h','40px')}</div></div>''')
# 5 mask: τέσσερις λωρίδες, η ανοιχτή είναι διάφανη πάνω στο φιλμ
nm=lambda t,y,h,fs,op=1:f'<div class="a" style="left:56px;top:{y}px;height:{h}px;display:flex;align-items:center;font-size:{fs}px;font-weight:500;letter-spacing:-.04em;line-height:1;opacity:{op}">{t}</div>'
def bd(k,y,h,pos,t):return f'<div class="a" style="left:0;top:{y}px;width:1920px;height:{h}px;overflow:hidden;background:#000"><img src="bk-{k}.png" style="position:absolute;width:1920px;top:{pos}px;left:0"><i style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(0,0,0,.55),transparent 45%)"></i></div>'+nm(t,y,h,76,.92)
S.append(f'''<div class="s" style="background:transparent;color:#fff"><div class="a" style="left:0;top:0;width:1920px;height:128px;background:#000"></div>{HD('#fff')}<div class="a" style="left:0;right:0;top:44px;text-align:center;font-size:30px;line-height:34px">Choose the mask</div>
{bd('breath',128,116,-334,'Breath')}<div class="a" style="left:0;top:244px;width:1920px;height:604px;background:linear-gradient(90deg,rgba(5,6,8,.74),rgba(5,6,8,.5) 28%,transparent 52%)"></div>{nm('Chrome',244,604,204)}
<div class="a" style="right:56px;top:700px"><span class="bt" style="background:#fff;color:#0b0b0b;height:92px;width:280px;font-size:30px">Wear it</span></div>
{bd('veil',848,116,-364,'Veil')}{bd('glass',964,116,-184,'Glass')}</div>''')
# 6 fitting
def fld(l,v,x=''):return f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:27px 0;box-shadow:0 1px 0 rgba(11,11,11,.18);font-size:30px"><span style="color:#8a867d;font-size:24px">{l}</span><span>{v}</span></div>'
days=''.join(f'<span style="width:88px;height:112px;display:grid;place-content:center;text-align:center;font-size:32px;line-height:1.15;{"background:#0b0b0b;color:#fff" if d==14 else "" }{"color:#c4c1ba" if d in(11,16) else ""}"><small style="font-size:18px;opacity:.7">{n}</small>{d}</span>' for n,d in zip(['Mon','Tue','Wed','Thu','Fri','Sat'],range(11,17)))
S.append(f'''<div class="s"><img src="l4.jpg" class="a" style="left:0;top:0;width:900px;height:1080px;object-fit:cover;object-position:50% 78%"><div class="a" style="left:0;top:0;width:900px;height:260px;background:linear-gradient(rgba(0,0,0,.55),transparent)"></div><header style="color:#fff">{WM(34,"#fff")}<span class="bg" style="color:#0b0b0b"><i></i><i></i></span></header><div class="a" style="left:56px;top:40px;color:#0b0b0b"></div>
<div class="a" style="left:1000px;top:164px;width:864px"><h1 style="font-size:112px;margin-left:-6px">Private<br>tailoring</h1><div style="margin-top:40px">{fld('Look','Armour, size 38')}{fld('City','Athens')}</div><div style="display:flex;justify-content:space-between;margin:34px 0 30px">{days}</div>{fld('Time','18:30')}<div style="display:flex;justify-content:space-between;align-items:center;margin-top:44px"><span class="bt" style="height:80px;font-size:24px">Confirm your hour</span><span style="font-size:24px;color:#8a867d;width:360px;text-align:right">One hour, one tailor, nobody else in the room.</span></div></div></div>''')
# 7 eyewear: το όνομα ανοίγει γύρω από το πρόσωπο, οι αποχρώσεις με μία λέξη
VS=[([(0,'#6f6a72'),(.5,'#2a272d'),(1,'#8d8790')],'Smoke'),([(0,'#7d63e6'),(.45,'#35207c'),(1,'#c9b8ff')],'Violet'),([(0,'#ff5148'),(.5,'#9c0610'),(1,'#ff9a90')],'Red'),([(0,'#ffffff'),(.4,'#7f8a92'),(.62,'#f4f7f9'),(1,'#a9b2b8')],'Mirror')]
S.append(f'''<div class="s" style="background:transparent;color:#fff"><div class="a" style="inset:0;background:linear-gradient(180deg,rgba(0,0,0,.42),rgba(0,0,0,.12) 40%,transparent 52%,rgba(0,0,0,.55) 74%,rgba(0,0,0,.88))"></div>{HD('#fff')}
<div class="a" style="left:0;width:640px;top:190px;text-align:right;font-size:400px;font-weight:500;letter-spacing:-.05em;line-height:.8">Shi</div><div class="a" style="left:1240px;top:190px;font-size:400px;font-weight:500;letter-spacing:-.05em;line-height:.8">eld</div>
<div class="a" style="left:56px;bottom:56px;width:380px;font-size:30px;line-height:1.3">One lens.<br>One curve. No frame.</div>
<div class="a" style="left:0;right:0;bottom:56px;height:92px;display:flex;justify-content:center;align-items:center;gap:52px;font-size:30px;line-height:1">{''.join(f'<span style="{"font-weight:600" if i==3 else "opacity:.72"}">{t}</span>' for i,(c,t) in enumerate(VS))}</div>
<div class="a" style="right:56px;bottom:56px"><span class="bt" style="background:#fff;color:#0b0b0b;height:92px;width:280px;font-size:30px">Try it on</span></div></div>''')
# 8 το σόου ζωντανά: το φιλμ ανάμεσα στα νούμερα
S.append(f'''<div class="s" style="background:transparent;color:#fff"><div class="a" style="left:0;top:0;width:656px;height:1080px;background:#c40a12"></div><div class="a" style="left:1264px;top:0;width:656px;height:1080px;background:#c40a12"></div>{HD('#fff')}
<div class="a" style="left:0;width:656px;top:320px;font-size:510px;font-weight:500;letter-spacing:-.05em;line-height:.8;text-align:center">18</div><div class="a" style="left:1264px;width:656px;top:320px;font-size:510px;font-weight:500;letter-spacing:-.05em;line-height:.8;text-align:center">20</div>
<div class="a" style="left:56px;bottom:56px;width:520px;font-size:30px;line-height:1.35"><b style="font-weight:600;display:block">The walk</b>From the roof, as the sun goes down. Seven looks, eleven minutes.</div>
<div class="a" style="right:56px;bottom:56px;display:grid;justify-items:end;gap:26px;font-size:30px"><span>Everyone sits in the front row.</span><span class="bt" style="background:#fff;color:#0b0b0b;height:84px;font-size:25px;width:300px">Save a seat</span></div></div>''')
#OPT τρεις ιδέες για το 18:20
def o8(L,R,hl,hr,bl,br,tl,tr,ex=''):return f'''<div class="s" style="background:transparent;color:{hl}">{ex}<header style="color:{hr}"><span style="color:{hl}">{WM(34,hl)}</span><span class="bg"><i></i><i></i></span></header>
<div class="a" style="left:0;width:656px;top:320px;font-size:510px;font-weight:500;letter-spacing:-.05em;line-height:.8;text-align:center;color:{L}">18</div><div class="a" style="left:1264px;width:656px;top:320px;font-size:510px;font-weight:500;letter-spacing:-.05em;line-height:.8;text-align:center;color:{R}">20</div>
<div class="a" style="left:56px;bottom:56px;width:520px;font-size:30px;line-height:1.35;color:{tl}"><b style="font-weight:600;display:block">The walk</b>From the roof, as the sun goes down. Seven looks, eleven minutes.</div>
<div class="a" style="right:56px;bottom:56px;display:grid;justify-items:end;gap:26px;font-size:30px;color:{tr}"><span>Everyone sits in the front row.</span><span class="bt" style="background:{br};color:{bl};height:84px;font-size:25px;width:300px">Save a seat</span></div></div>'''
S.append(o8('#17030c','#ff9a2e','#17030c','#fff','#17030c','#ff9a2e','#17030c','#fff'))
sh='<div class="a" style="inset:0;background:linear-gradient(transparent 62%,rgba(6,7,10,.86) 92%),linear-gradient(rgba(6,7,10,.7),transparent 16%);-webkit-mask:linear-gradient(90deg,#000 656px,transparent 656px 1264px,#000 1264px)"></div>'
S.append(o8('#ff2413','#ff2413','#fff','#fff','#fff','#ff2413','#fff','#fff',sh))
S.append(o8('#fff','#fff','#fff','#fff','#12062e','#fff','#fff','#fff',sh.replace('.86','.6').replace('.7)','.3)').replace('6,7,10','18,4,48')))
open('/tmp/scr/s.html','w').write(f'<!doctype html><meta charset=utf-8><style>{css}</style>'+''.join(S))
