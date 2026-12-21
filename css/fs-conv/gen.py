# Food & Style · «Every event starts with a question» · A2 Γαλακτερό glass, v2 (21 Δεκ)
# CSS-only (radios + :has + αντίγραφα keyframes), δουλεύει σε Squarespace Basic.
import os
OUT=os.path.dirname(os.path.abspath(__file__))
T,N,S=32,4,8
P='fq'
OCC=[
 dict(n='Weddings',q='We’re marrying in June, at a venue we love. Can you cook there?',
      a='Yes. At one of our partner venues or anywhere you choose, with our own chefs, waiters, maître and bar team.',
      b=('spoon','A tasting, to shape the menu around you'),
      t=[('menu','Seasonal menu'),('cake','Dessert table'),('coupe','Bar')],
      m=('img','wed','50% 50%','50% 50%')),
 dict(n='Baptisms',q='Half our guests are children, and a few eat gluten free.',
      a='Then the menu follows them: dishes made for children, vegetarian and gluten-free choices, and mocktails at the bar.',
      b=('menus','One menu for children, one for adults'),
      t=[('sprout','Vegetarian'),('wheat','Gluten free'),('mocktail','Mocktails')],
      m=('vid','bap','50% 40%','50% 50%')),
 dict(n='Corporate',q='We need coffee breaks and a cocktail reception at a trade show.',
      a='We take on the whole stand: finger food, cocktail stations, live cooking, the set-up and the service.',
      b=('stand','Full set-up, equipment and staff'),
      t=[('canape','Finger food'),('shaker','Cocktail stations'),('pan','Live cooking')],
      m=('img','corp','62% 50%','50% 50%')),
 dict(n='Private',q='Our party is on an island. Do you travel that far?',
      a='We cater events all over Greece, and plan the logistics with you from the very first call.',
      b=('route','Logistics planned with you'),
      t=[('candle','Private dinners'),('rings','Anniversaries'),('moon','Themed nights')],
      m=('vid','priv','45% 50%','50% 50%')),
]
# ---------- ICONS: viewBox 0 0 40 40, hairline 1.25 (non-scaling), round caps ----------
IC={
 # γευσιγνωσία: κουτάλι γευσιγνωσίας + σταγόνα
 'spoon':'<ellipse cx="14.5" cy="14" rx="5.2" ry="7.6" transform="rotate(-40 14.5 14)"/><path d="M11.4 16.6c1.6 1.4 3.8 1.6 5.6.6"/><path d="M19.2 19.4 30 30.2"/><ellipse cx="31.2" cy="31.4" rx="1.6" ry="2.4" transform="rotate(-45 31.2 31.4)"/><path d="M29 6.5c0 0 2.4 2.8 2.4 4.3a2.4 2.4 0 0 1-4.8 0c0-1.5 2.4-4.3 2.4-4.3z"/>',
 # εποχικό μενού: κάρτα μενού με κλαδάκι
 'menu':'<rect x="10" y="6" width="20" height="28" rx="1.2"/><path d="M20 27V14"/><path d="M20 18c-3.4 0-5-2.4-5-4.8 3.4 0 5 2.4 5 4.8z"/><path d="M20 22.5c3.4 0 5-2.4 5-4.8-3.4 0-5 2.4-5 4.8z"/><path d="M15 30.5h10"/>',
 # dessert table: τούρτα σε πιατέλα με πόδι
 'cake':'<path d="M8 24h24"/><path d="M20 24v7"/><path d="M14.5 33h11"/><path d="M12 24v-6.5h16V24"/><path d="M15 17.5v-5h10v5"/><path d="M20 12.5v-4"/><path d="M12 20.6c2.7 1.6 5.3-1.6 8 0s5.3 1.6 8 0"/>',
 # bar: coupe
 'coupe':'<path d="M9 11h22c0 5.6-4.9 9.4-11 9.4S9 16.6 9 11z"/><path d="M20 20.4V31"/><path d="M14.5 32.5h11"/><path d="M12.2 14.2c2.6.9 5 1.2 7.8 1.2"/><circle cx="25.5" cy="6.5" r="1.1"/>',
 # δύο μενού: ενηλίκων + μικρότερο παιδικό μπροστά
 'menus':'<rect x="8" y="6" width="17" height="25" rx="1.2"/><path d="M12 12h9M12 16h9M12 20h6"/><rect x="20" y="16" width="12" height="18" rx="1.2"/><circle cx="26" cy="22.5" r="2.4"/><path d="M23.2 29h5.6"/>',
 # χορτοφαγικό: βλαστάρι
 'sprout':'<path d="M20 33V19"/><path d="M20 21c0-5-3.4-8.6-9.4-8.6 0 5.2 3.6 8.6 9.4 8.6z"/><path d="M20 18c0-4.4 3-7.6 8.4-7.6 0 4.6-3.2 7.6-8.4 7.6z"/><path d="M13 33h14"/>',
 # gluten free: στάχυ με διαγώνια
 'wheat':'<path d="M20 34V9"/><path d="M20 13c-2.6-.4-4-2.4-4-5 2.6.4 4 2.4 4 5zM20 13c2.6-.4 4-2.4 4-5-2.6.4-4 2.4-4 5z"/><path d="M20 19.5c-2.6-.4-4-2.4-4-5 2.6.4 4 2.4 4 5zM20 19.5c2.6-.4 4-2.4 4-5-2.6.4-4 2.4-4 5z"/><path d="M20 26c-2.6-.4-4-2.4-4-5 2.6.4 4 2.4 4 5zM20 26c2.6-.4 4-2.4 4-5-2.6.4-4 2.4-4 5z"/><path d="M9 31 31 9"/>',
 # mocktails: ψηλό ποτήρι, καλαμάκι, φέτα λεμονιού
 'mocktail':'<path d="M13 12h14l-1.8 21.5h-10.4z"/><path d="M22.5 12 26 4.5h3"/><path d="M13.6 18.5h12.8"/><circle cx="12.6" cy="12" r="4.2"/><path d="M12.6 7.8v8.4M8.4 12h8.4"/>',
 # μπουφές/stand: τέντα πάνω από πάγκο
 'stand':'<path d="M7 13.5 10 7h20l3 6.5"/><path d="M7 13.5c0 1.8 1.2 2.8 2.6 2.8s2.6-1 2.6-2.8c0 1.8 1.2 2.8 2.6 2.8s2.6-1 2.6-2.8c0 1.8 1.2 2.8 2.6 2.8s2.6-1 2.6-2.8c0 1.8 1.2 2.8 2.6 2.8s2.6-1 2.6-2.8c0 1.8 1.2 2.8 2.6 2.8S33 15.3 33 13.5"/><path d="M9.5 16.3V33M30.5 16.3V33"/><path d="M7 24h26"/><path d="M14 24v-3.4h4.6V24M22 24v-2.4h4V24"/>',
 # finger food: καναπεδάκι σε στικ
 'canape':'<path d="M11 26.5h18l-1.6 4H12.6z"/><path d="M12.5 26.5c.6-3.4 3.8-5.6 7.5-5.6s6.9 2.2 7.5 5.6"/><circle cx="20" cy="17.4" r="2.4"/><path d="M20 15V7"/><circle cx="20" cy="5.6" r="1.3"/>',
 # cocktail station: shaker
 'shaker':'<path d="M13 15h14l-1.6 19h-10.8z"/><path d="M13.6 15c0-2 1.4-3.4 3.2-3.4h6.4c1.8 0 3.2 1.4 3.2 3.4"/><path d="M17 11.6c0-1.6 1.2-2.6 3-2.6s3 1 3 2.6"/><path d="M18.4 9V6.2h3.2V9"/><path d="M13.9 20.5h12.2"/>',
 # live cooking: τηγάνι με φλόγα από κάτω και ατμό
 'pan':'<path d="M8 21h18c0 4-3 6.6-9 6.6S8 25 8 21z"/><path d="M26 22.4h7"/><path d="M14.5 33.5c-1.2-1.2-1.2-2.8 0-4 0 1.2.8 1.8 1.4 1.8M20 33.5c-1.2-1.2-1.2-2.8 0-4 0 1.2.8 1.8 1.4 1.8"/><path d="M13 16c-1-1.4 1-2.6 0-4M17.5 16c-1-1.4 1-2.6 0-4M22 16c-1-1.4 1-2.6 0-4"/>',
 # logistics: διαδρομή προς νησί
 'route':'<circle cx="9" cy="27" r="1.6"/><path d="M11 25.4C16 20 22 24 24.6 16.6" stroke-dasharray="1.6 2.6"/><path d="M27 6.5a4.2 4.2 0 0 1 4.2 4.2c0 3-4.2 7.4-4.2 7.4s-4.2-4.4-4.2-7.4A4.2 4.2 0 0 1 27 6.5z"/><circle cx="27" cy="10.7" r="1.3"/><path d="M19 27.6c2.6-2.6 5.6-3.6 8-3.6s5.4 1 6 3.6"/><path d="M6 32c2 0 2-1.4 4-1.4s2 1.4 4 1.4 2-1.4 4-1.4 2 1.4 4 1.4 2-1.4 4-1.4 2 1.4 4 1.4 2-1.4 4-1.4"/>',
 # private dinner: κερί με φλόγα
 'candle':'<path d="M20 5c0 0 3.2 3.6 3.2 5.8a3.2 3.2 0 0 1-6.4 0C16.8 8.6 20 5 20 5z"/><path d="M20 14.2v2"/><path d="M17 16.2h6V30h-6z"/><path d="M12 30h16l-2 3.5H14z"/>',
 # anniversaries: δύο δαχτυλίδια
 'rings':'<circle cx="16" cy="23" r="8"/><circle cx="24.5" cy="20" r="8"/><path d="M22.6 9.2l1.9-2.4 1.9 2.4-1.9 2.4z"/>',
 # themed nights: φεγγάρι και αστέρι
 'moon':'<path d="M25 9a11 11 0 1 0 0 22a13 13 0 0 1 0-22z"/><path d="M30 10v5M27.5 12.5h5"/><circle cx="31.5" cy="21.5" r=".9"/>',
}
def icon(k,cls='ic'):
    return f'<svg class="{cls}" viewBox="0 0 40 40" aria-hidden="true"><g>{IC[k]}</g></svg>'

# ---------- KEYFRAMES (κύκλος 32s, 8s ανά περίσταση) ----------
E='cubic-bezier(.2,.7,.2,1)'
KF={
 # ΚΟΥΡΤΙΝΑ χωρίς ζουμ: το πλαίσιο ανεβαίνει από κάτω, η εικόνα μένει ακίνητη (αντίθετη μετατόπιση)
 'im':'0%{transform:translateY(100%);opacity:1;z-index:3;animation-timing-function:cubic-bezier(.7,0,.18,1)}4.6%{transform:translateY(0);z-index:3}25%{transform:translateY(0);opacity:1;z-index:3}25.01%{z-index:2}30%{transform:translateY(0);opacity:1;z-index:2}30.01%,100%{transform:translateY(0);opacity:0;z-index:1}',
 'iv':'0%{transform:translateY(-100%);animation-timing-function:cubic-bezier(.7,0,.18,1)}4.6%,100%{transform:translateY(0)}',
 'ed':'0%{transform:translateY(0);opacity:1;animation-timing-function:cubic-bezier(.7,0,.18,1)}4.2%{opacity:1}5.4%,100%{opacity:0}',
 'q':'0%,3%{opacity:0;transform:translateY(10px)}5%{opacity:1;transform:none}23.5%{opacity:1;transform:none}25%,100%{opacity:0;transform:none}',
 'dt':'0%,5.6%{opacity:0;transform:translateY(6px)}6.6%{opacity:1;transform:none}9.4%{opacity:1;transform:none}10%,100%{opacity:0;transform:none}',
 'a':'0%,9.6%{opacity:0;transform:translateY(10px)}11.6%{opacity:1;transform:none}23.5%{opacity:1;transform:none}25%,100%{opacity:0;transform:none}',
 'tg':'0%,1%{opacity:0;transform:translateY(5px)}3%{opacity:1;transform:none}24%{opacity:1;transform:none}25%,100%{opacity:0;transform:none}',
 'bar':'0%{transform:scaleX(0)}25%{transform:scaleX(1)}25.01%,100%{transform:scaleX(0)}',
 'on':'0%{opacity:1}24.5%{opacity:1}25%,100%{opacity:0}',
 'of':'0%{opacity:0}24.5%{opacity:0}25%,100%{opacity:1}',
}
# icons: κλιμακωτή είσοδος μετά την απάντηση
for j in range(5):
    s=3.6+j*0.9
    KF[f'c{j}']=f'0%,{s:.1f}%{{opacity:0;transform:translateY(8px)}}{s+2.2:.1f}%{{opacity:1;transform:none}}23.5%{{opacity:1;transform:none}}25%,100%{{opacity:0;transform:none}}'

def d(i,k):
    v=(T-S*(i-k))%T
    return '0s' if v==0 else '-%ds'%v
def engine(types):
    c=[]
    for t in types:
        c.append('@keyframes %s{%s}'%(t,KF[t]))
        for k in range(N): c.append('@keyframes %s_%d{%s}'%(t,k,KF[t]))
        ease='linear' if t in('bar',) else ('step-end' if t in('on','of') else E)
        if t in('im','iv','ed'): ease='linear'
        for i in range(N):
            c.append('.%s .x-%s.i%d{animation:%s %ds %s infinite both;animation-delay:%s}'%(P,t,i,t,T,ease,d(i,0)))
            for k in range(N):
                c.append('.%s:has(#%s%d:checked) .x-%s.i%d{animation-name:%s_%d;animation-delay:%s}'%(P,P,k,t,i,t,k,d(i,k)))
    return '\n'.join(c)
def hid(i): return '' if i==0 else ' style="opacity:0"'

def media(i,o):
    kind,key,fm,fd=o['m']; base='media/'+key
    if kind=='img':
        inner=f'<picture><source media="(max-width:767px)" srcset="{base}-m.jpg"><img src="{base}-d.jpg" alt="{o["n"]}" style="--fm:{fm};--fd:{fd}"></picture>'
    else:
        inner=(f'<video autoplay muted loop playsinline preload="auto" poster="{base}-d.jpg" aria-label="{o["n"]}" style="--fm:{fm};--fd:{fd}">'
               f'<source media="(max-width:767px)" src="{base}-m.mp4" type="video/mp4"><source src="{base}-d.mp4" type="video/mp4"></video>')
    return f'<div class="sl x-im i{i}"><div class="sli x-iv i{i}">{inner}</div><i class="edge x-ed i{i}"></i></div>'

def build():
    radios=''.join(f'<input type="radio" name="{P}" id="{P}{k}" aria-label="{o["n"]}">' for k,o in enumerate(OCC))
    slides=''.join(media(i,o) for i,o in enumerate(OCC))
    tag=''.join(f'<span class="x-tg i{i}"{hid(i)}>0{i+1} {o["n"]}</span>' for i,o in enumerate(OCC))
    det=''
    for i,o in enumerate(OCC):
        bk,bt=o['b']
        items=''.join(f'<li class="x-c{j+1} i{i}"{hid(i)}>{icon(k)}<span>{t}</span></li>' for j,(k,t) in enumerate(o['t']))
        det+=f'''<div class="dt-g g{i}">
<p class="lb x-c0 i{i}"{hid(i)}>Before the day</p>
<div class="bd x-c0 i{i}"{hid(i)}>{icon(bk)}<span>{bt}</span></div>
<p class="lb x-c1 i{i}"{hid(i)}>At the table</p>
<ul>{items}</ul></div>'''
    chat=''
    for i,o in enumerate(OCC):
        chat+=f'''<div class="cv g{i}">
<div class="bq x-q i{i}"{hid(i)}><p>“{o["q"]}”</p></div>
<div class="ra"><div class="ty x-dt i{i}" style="opacity:0"><i></i><i></i><i></i></div>
<div class="ba x-a i{i}"{hid(i)}><p>{o["a"]}</p><span>Food &amp; Style</span></div></div></div>'''
    tabs=''
    for i,o in enumerate(OCC):
        tabs+=f'''<label for="{P}{i}"><span class="tl"><i class="x-bar i{i}"></i></span>
<span class="tt"><span class="x-of i{i}"{'' if i else ' style="opacity:0"'}><b>0{i+1}</b>{o["n"]}</span><span class="on x-on i{i}"{hid(i)}><b>0{i+1}</b>{o["n"]}</span></span></label>'''
    css=CSS+'\n'+engine(['im','iv','ed','tg','q','dt','a','c0','c1','c2','c3','c4','bar','on','of'])
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Food &amp; Style · Every event starts with a question</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow:wght@200;300;400&amp;family=Inter+Tight:wght@300;400;600&amp;display=swap" rel="stylesheet">
<style>{css}</style></head>
<body><section class="{P}" aria-label="Every event starts with a question">{radios}
<div class="vis">
{slides}
<div class="scr"></div>
<div class="lay">
<header class="hd"><h2>Every event starts<br>with a question</h2><p>The questions every host asks,<br>answered in the Food &amp; Style voice.</p></header>
<div class="tag"><i class="pearl"></i><span class="tgw">{tag}</span></div>
<div class="det">{det}</div>
<div class="gap"></div>
<div class="chat"><div class="sep"><span>In conversation</span></div><div class="cvw">{chat}</div></div>
<div class="foot"><div class="nx"><span>Next step</span><b>Ask for a quote</b></div><nav class="tabs">{tabs}</nav></div>
</div></div>
</section></body></html>'''

CSS=r'''
*{box-sizing:border-box}
html,body{margin:0;background:#ECEBE7}
body{-webkit-font-smoothing:antialiased}
.fq{--it:'Inter Tight',sans-serif;--ba:Barlow,sans-serif;position:relative;background:#0B0B0B;padding:0;color:#F7F6F3}
.fq input{position:absolute;opacity:0;pointer-events:none}
/* --- ΕΝΑ VISUAL: όλο το section, όλα τα κείμενα μέσα --- */
.vis{position:relative;min-height:100svh;overflow:hidden;background:#0B0B0B;isolation:isolate}
.sl{position:absolute;inset:0;overflow:hidden;will-change:transform}
.sli{position:absolute;inset:0;will-change:transform}
.sl img,.sl video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:var(--fm);display:block}
.edge{position:absolute;left:0;right:0;top:0;height:1px;background:rgba(255,255,255,.85);box-shadow:0 0 18px 2px rgba(255,255,255,.55);display:block;z-index:2}
.scr{position:absolute;inset:0;z-index:5;pointer-events:none;background:linear-gradient(180deg,rgba(11,11,11,.74) 0%,rgba(11,11,11,.5) 26%,rgba(11,11,11,.16) 40%,rgba(11,11,11,.12) 50%,rgba(11,11,11,.5) 70%,rgba(11,11,11,.82) 100%)}
.lay{position:relative;z-index:6;min-height:100svh;display:flex;flex-direction:column;padding:96px 20px 24px}
.hd{text-align:center}
.hd h2{margin:0;font-family:var(--it);font-weight:300;font-size:30px;line-height:1.08;letter-spacing:-.02em;color:#F7F6F3}
.hd p{margin:11px 0 0;font-family:var(--it);font-weight:300;font-size:15px;line-height:1.5;color:rgba(247,246,243,.82)}
/* pearl tag, στο κέντρο */
.tag{position:relative;align-self:center;margin-top:24px;height:34px;padding:0 41px;display:flex;align-items:center;border-radius:3px;background:rgba(250,249,246,.62);-webkit-backdrop-filter:blur(20px) saturate(1.2);backdrop-filter:blur(20px) saturate(1.2);box-shadow:inset 0 0 0 1px rgba(255,255,255,.55);font-family:var(--it);font-size:10.5px;letter-spacing:.18em;text-transform:uppercase;color:#0B0B0B}
.pearl{position:absolute;left:14px;top:12.5px;width:9px;height:9px;border-radius:50%;background:radial-gradient(circle at 35% 35%,#fff 0%,#EEE9E0 55%,#CFC6B6 100%);box-shadow:0 0 10px rgba(255,255,255,.9);display:block;animation:pearl 2.4s ease-in-out infinite}
@keyframes pearl{0%,100%{opacity:.55;transform:scale(.8)}50%{opacity:1;transform:scale(1)}}
.tgw{position:relative;display:grid;justify-items:center;line-height:14px;margin-right:-.18em;transform:translateY(.5px)}
.tgw span{grid-area:1/1;white-space:nowrap;text-align:center}
/* --- ICONS --- */
.det{display:grid;margin-top:43px;color:#fff}
.dt-g{grid-area:1/1}
.lb{margin:0;text-align:center;font-family:var(--it);font-size:9.5px;letter-spacing:.24em;text-transform:uppercase;color:rgba(255,255,255,.72)}
.bd{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:10px;margin:12px 0 22px}
.bd span{font-family:var(--ba);font-weight:300;font-size:17px;line-height:1.3;color:#fff;text-wrap:balance}
.ic{width:34px;height:34px;flex:none;fill:none;stroke:#fff;stroke-width:1.25;stroke-linecap:round;stroke-linejoin:round;overflow:visible}
.ic *{vector-effect:non-scaling-stroke}
.dt-g ul{list-style:none;margin:14px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.dt-g li{display:flex;flex-direction:column;align-items:center;text-align:center;gap:10px;padding-top:4px}
.dt-g li span{font-family:var(--it);font-weight:400;font-size:11px;letter-spacing:.06em;line-height:1.35;color:rgba(255,255,255,.92)}
.gap{flex:1 0 220px}
/* --- CHAT --- */
.chat{margin:0 -6px}
.sep{display:flex;align-items:center;gap:12px;margin:0 6px 14px;font-family:var(--it);font-size:9.5px;letter-spacing:.24em;text-transform:uppercase;color:rgba(255,255,255,.8)}
.sep:before,.sep:after{content:"";flex:1;height:1px;background:rgba(255,255,255,.34)}
.cvw{display:grid}
.cv{grid-area:1/1;display:flex;flex-direction:column;justify-content:flex-end;align-items:flex-start}
.ra{position:relative;align-self:flex-end;max-width:84%;margin-top:10px}
.bq{position:relative;max-width:80%;padding:13px 16px 14px;border-radius:16px 16px 16px 4px;background:rgba(250,249,246,.72);-webkit-backdrop-filter:blur(26px) saturate(1.25);backdrop-filter:blur(26px) saturate(1.25);box-shadow:inset 0 0 0 1px rgba(255,255,255,.6),0 14px 40px rgba(11,11,11,.16)}
.bq p{margin:0;font-family:var(--ba);font-weight:300;font-size:18px;line-height:1.3;color:#0B0B0B}
.ty{position:absolute;right:0;bottom:0;display:flex;gap:4px;padding:12px 14px;border-radius:16px 16px 4px 16px;background:rgba(11,11,11,.5);-webkit-backdrop-filter:blur(20px);backdrop-filter:blur(20px);box-shadow:inset 0 0 0 1px rgba(255,255,255,.16)}
.ty i{width:5px;height:5px;border-radius:50%;background:#fff;display:block;animation:dotb 1s infinite}
.ty i:nth-child(2){animation-delay:.18s}.ty i:nth-child(3){animation-delay:.36s}
@keyframes dotb{0%,100%{opacity:.25}50%{opacity:1}}
.ba{position:relative;padding:14px 16px 12px;border-radius:16px 16px 4px 16px;background:rgba(11,11,11,.52);-webkit-backdrop-filter:blur(24px) saturate(1.2);backdrop-filter:blur(24px) saturate(1.2);box-shadow:inset 0 0 0 1px rgba(255,255,255,.16),0 14px 40px rgba(11,11,11,.2)}
.ba p{margin:0;font-family:var(--it);font-weight:300;font-size:14.5px;line-height:1.5;color:#F7F6F3}
.ba span{display:block;margin-top:9px;text-align:right;font-family:var(--it);font-size:9px;letter-spacing:.24em;text-transform:uppercase;color:rgba(255,255,255,.6)}
/* --- FOOT μέσα στο visual: Next step χωρίς γραμμή + tabs --- */
.foot{margin-top:28px}
.nx{display:flex;justify-content:space-between;align-items:center;height:44px}
.nx span{font-family:var(--it);font-size:10px;letter-spacing:.2em;text-transform:uppercase;color:rgba(255,255,255,.6)}
.nx a,.nx b{font-family:var(--it);font-weight:400;font-size:12px;letter-spacing:.16em;text-transform:uppercase;color:#fff;text-decoration:none}
.tabs{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.tabs label{display:block;cursor:pointer;padding:12px 0 4px}
.tl{display:block;position:relative;height:1px;background:rgba(255,255,255,.22);overflow:hidden}
.tl i{position:absolute;inset:0;background:#fff;transform-origin:0 50%;transform:scaleX(0);display:block}
.tt{display:block;position:relative;margin-top:12px;height:46px}
.tt>span{position:absolute;inset:0;color:rgba(255,255,255,.55);font-family:var(--it);font-size:10px;letter-spacing:.16em;text-transform:uppercase}
.tt>span.on{color:#fff;font-weight:600}
.tt b{display:block;margin-bottom:6px;font-family:var(--ba);font-weight:200;font-size:24px;line-height:1;letter-spacing:0}
/* --- DESKTOP --- */
@media (min-width:768px){
 .sl img,.sl video{object-position:var(--fd)}
 .scr{background:linear-gradient(180deg,rgba(11,11,11,.66) 0%,rgba(11,11,11,.3) 26%,rgba(11,11,11,.1) 42%,rgba(11,11,11,.2) 58%,rgba(11,11,11,.62) 82%,rgba(11,11,11,.8) 100%)}
 .lay{display:grid;grid-template-columns:minmax(0,1fr) min(480px,40vw);grid-template-rows:auto auto 1fr auto auto;column-gap:64px;padding:120px 64px 40px}
 .hd,.tag,.gap,.foot{grid-column:1 / -1}
 .hd h2{font-size:44px;line-height:1.05;letter-spacing:-.025em}
 .hd p{font-size:17px;margin-top:16px}
 .tag{justify-self:center}
 .gap{min-height:120px}
 .det{grid-column:1;grid-row:4;align-self:end;margin-top:0;width:min(470px,100%)}
 .chat{grid-column:2;grid-row:4;align-self:end;margin:0}
 .bd span{font-size:22px}
 .ic{width:40px;height:40px}
 .dt-g li span{font-size:12px}
 .bq p{font-size:22px}
 .ba p{font-size:15.5px}
 .foot{grid-row:5;margin-top:40px;display:grid;grid-template-columns:1fr auto;gap:64px;align-items:end}
 .foot .nx{order:2;gap:32px;height:auto;padding-bottom:22px}
 .foot .tabs{order:1;gap:24px}
 .tt b{font-size:30px}
}
'''
open(os.path.join(OUT,'section.html'),'w').write(build())
print('ok')
