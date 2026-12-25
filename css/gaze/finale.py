import re
s=open('/home/user/t/p12-el.html').read()
mk=re.search(r'\.gzf\{--mk:.*?--exd',s,re.S)[0].replace('.gzf{','.f{').rsplit(';--exd',1)[0]+'}'
LK='''<div class="lk"><div class="mv"><svg class="ol" viewBox="0 0 293.8 436.5" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M146.900 292.800 293.500 436.500V0H.3V436.500z"/></svg><div class="mp"><img src="m/436532.webp" alt=""><img src="m/45434.webp" alt=""><img src="m/436833.webp" alt=""></div></div><span class="wo" role="img" aria-label="BIOGRAPH"><img src="m/strip.webp" alt=""></span></div>'''
fr='<svg class="fr" aria-hidden="true"><rect pathLength="1"/></svg>'
H=f'''<!DOCTYPE html>
<html lang="el"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Φινάλε AI Productions</title>
<meta name="claude:search" content="Three full-screen animated endings for an AI Productions page: a poster layout, an empty frame drawn in light, and an iris rising from below. Swipe down to move from one to the next. Black background, a colour-filled BIOGRAPH logo, text in Greek.">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500;600&display=swap">
<style>
{mk}
html{{background:#000;scroll-snap-type:y mandatory}}body{{margin:0;background:#000;color:#F7F6F3;font-family:"Inter Tight",sans-serif;font-weight:300;-webkit-font-smoothing:antialiased}}
*{{box-sizing:border-box}}
.f{{position:relative;height:100svh;min-height:540px;overflow:hidden;background:#000;scroll-snap-align:start;scroll-snap-stop:always;--z:0;--mw:min(300px,72vw)}}.f.on{{--z:1}}
.f:not(.on) *{{transition:none!important}}
.n{{position:absolute;left:20px;top:18px;font-size:13px;color:#a5a29b;z-index:5}}.n b{{font-weight:500;color:#F7F6F3}}
h2{{margin:0;font-weight:300;color:#CFCDC7;letter-spacing:-.025em;line-height:1.06;text-wrap:balance}}p{{margin:0;font-size:16px;line-height:1.45;text-wrap:balance}}
.lk{{position:absolute;left:50%;top:var(--ly);width:var(--mw);aspect-ratio:1103.75/584.42;transform:translate(-50%,-50%)}}
.mv{{position:absolute;left:39.04%;top:0;width:22.63%;height:63.5%;transform-origin:50% 62%;transform:scale(calc(1 + (1 - var(--z))*2.3));transition:transform 1.2s cubic-bezier(.6,0,.15,1) 1.5s}}
.mv>*{{position:absolute;inset:0;width:100%;height:100%}}
.ol{{overflow:visible;filter:drop-shadow(0 0 2px rgba(255,255,255,.9)) drop-shadow(0 0 7px rgba(255,236,205,.55));opacity:calc(1 - var(--z));transition:opacity .6s linear 1.3s}}.ol path{{fill:none;stroke:#fff;stroke-width:1.4;stroke-dasharray:1;stroke-dashoffset:calc(1 - var(--z));vector-effect:non-scaling-stroke;transition:stroke-dashoffset 1.05s cubic-bezier(.5,0,.2,1) .25s}}
.mp{{overflow:hidden;background:linear-gradient(#6b5a3c,#d9c79a);-webkit-mask:var(--mk) center/100% 100% no-repeat;mask:var(--mk) center/100% 100% no-repeat;opacity:var(--z);transition:opacity .8s ease 1s}}
.mp img{{position:absolute;left:50%;top:50%;width:640%;max-width:none;margin:-98% 0 0 -320%;filter:brightness(1.5) saturate(1.1);opacity:0;animation:gM 9s ease-in-out infinite}}.mp img:nth-child(2){{animation-delay:-3s}}.mp img:nth-child(3){{animation-delay:-6s}}
@keyframes gM{{0%{{opacity:0;transform:rotate(0)}}14%,34%{{opacity:1}}48%,100%{{opacity:0;transform:rotate(50deg)}}}}
.wo{{position:absolute;left:0;right:0;bottom:0;height:25.4%;overflow:hidden;background:#d9c79a;-webkit-mask:var(--wd) center/100% 100% no-repeat;mask:var(--wd) center/100% 100% no-repeat;opacity:var(--z);transform:translateY(calc((1 - var(--z))*12px));transition:opacity .9s ease 2s,transform 1.1s cubic-bezier(.22,.7,.2,1) 2s}}
.wo img{{position:absolute;left:0;top:-4%;height:108%;width:auto;max-width:none;aspect-ratio:7400/180;animation:gS 60s linear infinite}}@keyframes gS{{to{{transform:translateX(-50%)}}}}
/* σειρά εμφάνισης */
.r{{opacity:var(--z);transform:translateY(calc((1 - var(--z))*14px));transition:opacity .9s ease var(--d),transform 1.1s cubic-bezier(.22,.7,.2,1) var(--d)}}
/* πλαίσιο από φως */
.fr{{position:absolute;inset:0;width:100%;height:100%;overflow:visible;pointer-events:none}}
.fr rect{{x:.65px;y:.65px;width:calc(100% - 1.3px);height:calc(100% - 1.3px);rx:3px;fill:none;stroke:#fff6e6;stroke-width:1.3;stroke-dasharray:1 1.1;stroke-dashoffset:calc(1.04 - var(--z)*1.04);transition:stroke-dashoffset 1.3s cubic-bezier(.45,.05,.3,1) var(--d)}}
.gl:before{{content:"";position:absolute;inset:0;border-radius:3px;pointer-events:none;border:1.3px solid #fff6e6;box-shadow:0 0 5px rgba(255,232,196,.75),0 0 14px rgba(255,214,150,.42),0 0 30px rgba(255,200,120,.2),inset 0 0 5px rgba(255,232,196,.5),inset 0 0 14px rgba(255,214,150,.2);opacity:var(--z);transition:opacity .8s ease calc(var(--d) + 1.1s)}}
.c{{position:relative;display:flex;align-items:center;justify-content:center;height:46px;padding:0 26px;font-size:12px;font-weight:400;letter-spacing:.16em;text-transform:uppercase;white-space:nowrap;color:#F7F6F3;text-decoration:none}}.c span{{opacity:var(--z);transition:opacity .7s ease calc(var(--d) + .5s)}}
/* 1 αφίσα */
.a{{--ly:27svh;--mw:min(340px,84vw)}}.a .b{{position:absolute;left:20px;right:20px;bottom:max(40px,6svh)}}.a h2{{font-size:clamp(42px,12.4vw,56px)}}.a p{{margin-top:18px;max-width:320px}}.a .c{{margin-top:44px;height:54px}}
/* 2 κενό κάδρο */
.k{{--ly:19svh;--mw:min(210px,50vw)}}.k .bx{{position:absolute;left:50%;top:33svh;width:min(280px,70vw);height:42svh;margin-left:calc(min(280px,70vw)/-2);display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:24px;color:inherit;text-decoration:none}}
.k .bx:after{{content:"";position:absolute;inset:0;background:radial-gradient(90% 70% at 50% 0,rgba(255,222,170,.16),transparent);opacity:var(--z);transition:opacity 1.6s ease 4s}}
.k h2{{font-size:31px}}.k .go{{margin-top:36px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;font-weight:400}}
.k .cap{{position:absolute;left:50%;top:calc(75svh + 34px);width:min(280px,70vw);margin-left:calc(min(280px,70vw)/-2);font-size:14px;line-height:1.5}}.k .cap b{{font-weight:500;display:block}}.k .cap i{{color:#CFCDC7}}
/* 3 ίριδα που ανατέλλει */
.i{{--ly:23svh;--mw:min(280px,68vw);--q:max(330vw,190svh);--cy:calc(56svh + var(--q)*.1855)}}
.i .ir{{position:absolute;left:50%;top:var(--cy);width:var(--q);height:var(--q);margin:calc(var(--q)/-2) 0 0 calc(var(--q)/-2);opacity:var(--z);transform:translateY(calc((1 - var(--z))*30svh));transition:opacity 1.4s ease 2.5s,transform 2.2s cubic-bezier(.16,.7,.2,1) 2.4s;-webkit-mask:radial-gradient(circle closest-side,#000 40%,rgba(0,0,0,.72) 45%,rgba(0,0,0,.25) 52%,transparent 59%);mask:radial-gradient(circle closest-side,#000 40%,rgba(0,0,0,.72) 45%,rgba(0,0,0,.25) 52%,transparent 59%)}}
.i .ir img{{display:block;width:100%;height:100%;animation:gR 160s linear infinite}}@keyframes gR{{to{{transform:rotate(360deg)}}}}
.i .b{{position:absolute;left:24px;right:24px;top:calc(56svh + 64px);display:flex;flex-direction:column;align-items:center;text-align:center}}.i h2{{font-size:31px;max-width:240px}}.i .c{{margin-top:40px}}
@media(min-width:768px){{.n{{left:64px;top:28px}}.a{{--ly:42svh;--mw:min(560px,44vw)}}.a .b{{left:64px;right:64px;bottom:56px;display:grid;grid-template-columns:1fr auto;align-items:end;gap:0 40px}}.a h2{{font-size:64px;grid-column:1}}.a p{{grid-column:1;max-width:460px}}.a .c{{grid-column:2;grid-row:1/3;min-width:300px;margin:0}}
.k .bx{{width:420px;margin-left:-210px}}.k .cap{{width:420px;margin-left:-210px;top:calc(75svh + 24px)}}.k h2{{font-size:40px}}.i{{--q:200svh;--ly:20svh;--mw:min(300px,40svh);--cy:calc(58svh + var(--q)*.1855)}}.i .b{{top:calc(58svh + 8svh)}}.i h2{{font-size:34px;max-width:270px}}.i .c{{margin-top:32px}}}}
</style></head><body>
<section class="f a"><div class="n"><b>1</b> Αφίσα</div>{LK}<div class="b"><h2 class="r" style="--d:2.7s">Τώρα, ας κοιτάξουν εσάς.</h2><p class="r" style="--d:3.1s">Πείτε μας τι φτιάχνετε. Το Studio Biograph αναλαμβάνει την ιδέα, τη σκηνοθεσία και την τελική εικόνα.</p><a class="c gl" style="--d:3.6s" href="https://www.studiobiograph.com/el-contact">{fr}<span>Ξεκινήστε ένα project</span></a></div></section>
<section class="f k"><div class="n"><b>2</b> Το κενό κάδρο</div>{LK}<a class="bx gl" style="--d:2.7s" href="https://www.studiobiograph.com/el-contact">{fr}<h2 class="r" style="--d:3.9s">Αυτή η θέση είναι για εσάς.</h2><span class="go r" style="--d:4.8s">Ξεκινήστε ένα project</span></a><div class="cap r" style="--d:4.3s"><b>Το brand σας</b><i>Χωρίς τίτλο ακόμα</i>, 2027</div></section>
<section class="f i"><div class="n"><b>3</b> Η ίριδα ανατέλλει</div><div class="ir"><img src="m/iris.webp" alt=""></div>{LK}<div class="b"><h2 class="r" style="--d:3.7s">Τώρα, ας κοιτάξουν εσάς.</h2><a class="c gl" style="--d:4.3s" href="https://www.studiobiograph.com/el-contact">{fr}<span>Ξεκινήστε ένα project</span></a></div></section>
<script>{{const o=new IntersectionObserver(e=>e.forEach(x=>x.target.classList.toggle('on',x.intersectionRatio>.55)),{{threshold:[0,.55,.6]}});document.querySelectorAll('.f').forEach(f=>o.observe(f))}}</script></body></html>'''
open('/mnt/project-files/capabilities/finale-23dec/index.html','w').write(H)
