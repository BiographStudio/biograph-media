# Αρχική «0.05»: το website που μιλά. HTML + CSS, χωρίς JavaScript.
import os
D=os.path.dirname(os.path.abspath(__file__));SITE='https://www.studiobiograph.com';M='(max-aspect-ratio:4/5)'
ON,OFF=.046,.016          # δευτερόλεπτα ανά γράμμα: γράψιμο, σβήσιμο
T0=3.05                    # τότε πέφτει η γραμμή, μετά το «Hi, I’m a website.»
FL=T0+1.45                    # η στιγμή της κρίσης: το φλας κρατά ακριβώς 0,05
CSS='''*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;overflow:hidden;background:#0B0B0B}
body{color:#F7F6F3;font:300 15px/1.45 "Inter Tight",sans-serif;-webkit-font-smoothing:antialiased}
a{color:inherit;text-decoration:none}
main{position:relative;height:100vh;height:100svh;overflow:hidden}
header{position:absolute;z-index:5;left:64px;right:64px;top:0;height:64px;display:flex;align-items:center;justify-content:space-between}
header img{height:17px;display:block}header i{display:block;width:23px;height:10px;border:solid #fff;border-width:1px 0}
/* Η γραμμή που πέφτει από το κέντρο */
.ln{position:absolute;left:50%;top:0;width:2px;margin-left:-1px;height:46%;background:#fff;transform-origin:50% 0;animation:dn .75s cubic-bezier(.6,0,.2,1) @A@s both,up .3s cubic-bezier(.6,0,.2,1) @B@s forwards}
@keyframes dn{from{transform:scaleY(0)}}@keyframes up{to{transform:translateY(100%) scaleY(0)}}
/* Ο αριθμός */
.n{position:absolute;left:0;right:0;top:46%;text-align:center;font-weight:400;font-size:min(43vw,56svh);line-height:.74;letter-spacing:-.055em;margin-top:-4svh;font-variant-numeric:tabular-nums;color:#fff;translate:0 -50%;opacity:0}
.n b{font-weight:400;display:inline-grid}.n b span{grid-area:1/1}
/* Το φλας: ολόκληρη η οθόνη, 0,05 του δευτερολέπτου */
.fl{pointer-events:none;position:absolute;inset:0;z-index:9;background:#fff;opacity:0}
@keyframes v{from,to{opacity:1}}
/* Η φωνή */
p.t{position:absolute;left:64px;right:64px;top:46%;translate:0 -50%;text-align:center;font-weight:400;font-size:clamp(44px,min(5.6vw,11svh),116px);line-height:1.1;letter-spacing:-.035em;text-wrap:balance}
p.u{top:75svh;translate:none;font-size:clamp(22px,min(2.5vw,4.6svh),48px);letter-spacing:-.02em}
.w{display:inline-block;white-space:pre}
.w i{font-style:normal;position:relative;opacity:0;animation:v linear both;animation-fill-mode:none}
.w i:after{content:"";position:absolute;right:-.05em;top:.12em;width:max(2px,.045em);height:1em;background:#fff;opacity:0}
@keyframes bl{0%,50%{opacity:1}50.01%,to{opacity:0}}
/* Μόνο για τη δοκιμή, δεν μπαίνει στο site */
.dev{position:absolute;z-index:6;left:0;right:0;bottom:62px;text-align:center;font-size:13px;color:#8f8d88}.dev{pointer-events:none;margin-bottom:-13px}.dev a{pointer-events:auto;display:inline-block;padding:14px 10px}
.b{position:absolute;z-index:5;left:64px;right:64px;bottom:48px;display:flex;justify-content:space-between;align-items:flex-end}
.s{color:#CFCDC7}
.cta{position:relative;display:inline-flex;align-items:center;justify-content:center;height:46px;padding:0 24px;border-radius:3px;font-size:12px;font-weight:400;letter-spacing:.12em;white-space:nowrap;border:1px solid rgba(255,255,255,.3);background:rgba(255,255,255,.06);color:#fff}
.cta:hover,.cta em{background:#ECEBE7;color:#0B0B0B;font-weight:600}
.cta em{position:absolute;inset:-1px;border-radius:3px;display:flex;align-items:center;justify-content:center;font-style:normal;opacity:0}
@keyframes in{to{opacity:1}}
@media@M@{header{left:20px;right:20px;height:48px}header img{height:14px}
p.t{left:20px;right:20px;font-size:min(12.4vw,8svh);line-height:1.08}.n{margin-top:0}p.u{top:calc(46% + 27vw);font-size:min(6.4vw,4svh);line-height:1.25}
.b{left:20px;right:20px;bottom:32px;display:block}.s{white-space:nowrap}.cta{margin-top:20px}.dev{left:auto;right:10px;bottom:45px}}
'''.replace('@M@',M).replace('@A@',str(T0)).replace('@B@',f'{T0+.75:.2f}')
LIGHT='''/* Λευκή έκδοση */
html,body{background:#fff}body,.n{color:#0B0B0B}.ln,.fl,.w i:after{background:#0B0B0B}
header img{filter:invert(1)}header i{border-color:#0B0B0B}.s,.dev{color:#6b6965}
.cta{color:#0B0B0B;border-color:rgba(11,11,11,.3);background:none}.cta:hover,.cta em{background:#0B0B0B;color:#fff}
'''
T={'en':dict(t='I’m a website',n=('0.0','0','5'),u='seconds. That’s how long you took to judge me.',
 i='Hi, I’m a website.',w=('White','Black'),p=[('Your customers do the same to yours.',1.7),('Luckily, I was designed by Studio Biograph.',1.8),('Yours could be next.',0)],
 s='Independent creative studio, Athens',c='VIEW WORK',h='/work'),
 'el':dict(t='Είμαι ένα website',n=('0,0','0','5'),u='δευτερόλεπτα. Τόσο σου πήρε να με κρίνεις.',
 i='Γεια, είμαι ένα website.',w=('Λευκό','Μαύρο'),p=[('Το ίδιο κάνουν οι πελάτες σου με το δικό σου.',1.8),('Ευτυχώς, εμένα με σχεδίασε το Studio Biograph.',1.9),('Σειρά του δικού σου.',0)],
 s='Ανεξάρτητο δημιουργικό studio, Αθήνα',c='ΔΕΙΤΕ ΤΑ ΕΡΓΑ',h='/el-work')}
def typ(txt,t,hold,cls=''):
    """κάθε γράμμα έχει δικό του χρόνο: γράφεται, μένει, σβήνεται από το τέλος"""
    n=len(txt);end=t+n*ON;off=end+hold;o='';k=0;last=hold==0
    for wi,w in enumerate(txt.split(' ')):
        o+='<span class="w">'
        for ch in w:
            a=t+k*ON+(.22 if False else 0);z=off+(n-1-k)*OFF
            d=99999 if last else z-a
            cur=f'v {ON}s linear {a:.3f}s' if k<n-1 else f'bl 1.06s linear {a:.3f}s '+('infinite' if last else f'{hold/1.06:.2f}')
            if not last and k<n-1: cur+=f',v {OFF}s linear {z-OFF:.3f}s'
            o+=f'<i style="animation-duration:{d:.3f}s;animation-delay:{a:.3f}s;--c:{0}" class="k{len(KS)}">{ch}</i>';KS.append(cur);k+=1
        o+='</span> ';k+=wi<txt.count(' ')
    return f'<p class="t {cls}" aria-label="{txt}"><span aria-hidden="true">{o}</span></p>',off+n*OFF
for L,x in T.items():
    KS=[];b,_=typ(x['i'],.5,1.1);t=FL+.75;NS=T0+.9
    h,e=typ(x['u'],t,1.5,'u');b+=h;ne=e
    a,z,q=x['n'];num=f'<div class="n" style="animation:v {ne-NS:.3f}s linear {NS}s" aria-hidden="true">{a}<b><span style="opacity:0;animation:v {FL-NS:.3f}s linear {NS}s">{z}</span><span style="opacity:0;animation:v {ne-FL:.3f}s linear {FL}s">{q}</span></b></div>'
    t=e+.35
    for s,hold in x['p']:
        h,e=typ(s,t,hold);b+=h;t=e+.3;fin=t
    k=''.join(f'.k{i}:after{{animation:{c}}}' for i,c in enumerate(KS))
    done=fin+.2
    O='en' if L=='el' else 'el'
    F=lambda l,w:{'en0':'index','en1':'white','el0':'el','el1':'el-white'}[f'{l}{w}']+'.html'
    for W in (0,1):
        html=f'''<!DOCTYPE html><html lang="{L}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>0.05, αρχική BIOGRAPH</title><meta name="claude:search" content="Prototype of a studio homepage: a black screen where a website speaks to the visitor in typed sentences after a giant 0.05.">
<link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;600&display=swap" rel="stylesheet"><style>
{CSS}{LIGHT if W else ''}{k}</style></head><body><main><div class="ln"></div>{num}{b}<div class="fl" style="animation:v .05s linear {FL}s"></div>
<header><a href="{SITE}/"><img src="wm-w.svg" alt="BIOGRAPH"></a><i></i></header>
<div class="b"><p class="s">{x['s']}<br>Web Design, UX/UI, Website Development, Branding</p><a class="cta" href="{SITE}{x['h']}">{x['c']}<em style="animation:in .5s ease {done:.2f}s forwards" aria-hidden="true">{x['c']}</em></a></div><nav class="dev"><a href="{F(O,W)}">{'EN' if L=='el' else 'ΕΛ'}</a><a href="{F(L,1-W)}">{x["w"][W]}</a><a href="{F(L,W)}">{'Ξανά' if L=='el' else 'Replay'}</a></nav></main></body></html>'''
        open(f'{D}/{F(L,W)}','w').write(html)
    print(L,'τέλος',round(done,1))

# Δοκιμή: μία σελίδα με τις 4 εκδοχές, αλλάζουν επιτόπου χωρίς φόρτωση νέας σελίδας
import re,json
V={}
for f in ('index','white','el','el-white'):
    h=open(f'{D}/{f}.html').read();V[f+'.html']=[re.search(r'<style>(.*?)</style>',h,re.S)[1],re.search(r'<main>(.*)</main>',h,re.S)[1]]
h=open(f'{D}/index.html').read().replace('<style>','<style id="st">')
js='<script>const V='+json.dumps(V,ensure_ascii=False).replace('</','<\\/')+""";
document.addEventListener('click',e=>{const a=e.target.closest('.dev a');if(!a)return;e.preventDefault();const v=V[a.getAttribute('href')];document.getElementById('st').textContent=v[0];document.querySelector('main').innerHTML=v[1]});</script>"""
open(f'{D}/demo.html','w').write(h.replace('</body>',js+'</body>'))
