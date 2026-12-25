# Contact «Το αποτύπωμα»: παράγει τα code blocks EN + ΕΛ (μόνο HTML + CSS + SVG)
import json,urllib.parse,numpy as np
import ridge2 as r
CID={'en':'6b10b9542c410961920be9d5','el':'6b113e135549646be23eef01'}
T={'en':dict(t='Nobody else has yours.',s='Rest your thumb here.',t2='Good to meet you.',p='Brands are a bit like that. Each has one thing nobody else does. Tell us about yours, and that’s where it begins.',call='Call',sub='Hello from the website',m='Hi! I have something in mind and I’d like to talk it through.',aria='Rest your thumb here'),
'el':dict(t='Κανείς δεν έχει το ίδιο με σένα.',s='Ακούμπα εδώ τον αντίχειρά σου.',t2='Χάρηκα για τη γνωριμία.',p='Κάπως έτσι είναι και τα brands. Όλα έχουν κάτι που δεν το έχει κανείς άλλος. Πες μας για το δικό σου κι από εκεί ξεκινάμε.',call='ΚΛΗΣΗ',sub='Από το website',m='Γεια σας! Έχω κάτι στο μυαλό μου και θέλω να το συζητήσουμε.',aria='Ακούμπα εδώ τον αντίχειρά σου')}
def svg():
    o=json.load(open('t/ridge2.json'));mk=max(x['k'] for x in o);b=''
    for i,x in enumerate(o):
        da=x['da'][:];f=max(8,da[0]-x['o']);da[0]=round(f,1);d=r.pth(x['p']);dl=round(.09*x['k'],2)
        b+=f'<g class="{"abcd"[(x["k"]*3+i)%4]}" stroke-dasharray="{" ".join(f"{v:g}" for v in da)}"><path d="{d}"/><path class="c" style="transition-delay:{dl}s" d="{d}"/></g>'
    return f'''<svg viewBox="40 62 680 1056" fill="none" stroke-width="6.4" stroke-linecap="round" aria-hidden="true"><defs><linearGradient id="fpg" gradientUnits="userSpaceOnUse" x1="170" y1="60" x2="560" y2="1120"><stop class="s1" offset="0"/><stop class="s2" offset=".3"/><stop class="s3" offset=".62"/><stop class="s4" offset="1"/><animateTransform attributeName="gradientTransform" type="translate" values="0 0;-60 170;50 -150;0 0" keyTimes="0;.33;.7;1" calcMode="spline" keySplines=".45 0 .55 1;.45 0 .55 1;.45 0 .55 1" dur="16s" begin="fpt.click+1.5s" repeatCount="indefinite" restart="never"/></linearGradient></defs>{b}<rect id="fpt" x="40" y="62" width="680" height="1056" fill="#000" fill-opacity="0"/></svg>'''
def words(t,base,step=.07):return ' '.join(f'<i style="transition-delay:{base+n*step:.2f}s;animation-delay:{base+n*step:.2f}s">{w}</i>' for n,w in enumerate(t.split()))
STATE='''@ .q g path:first-child{opacity:0}
@ .q .c{opacity:1}
@ .q .s1{stop-color:#e4fff3}@ .q .s2{stop-color:#4fe0cf}@ .q .s3{stop-color:#2290ff}@ .q .s4{stop-color:#4a42e6}
@ .q .a{animation:fpA 2.8s cubic-bezier(.2,.7,.2,1) both,fpA2 6.4s ease-in-out 2.8s infinite alternate}
@ .q .b{animation:fpB 3.1s cubic-bezier(.2,.7,.2,1) both,fpB2 7.2s ease-in-out 3.1s infinite alternate}
@ .q .c0,@ .q g.c{opacity:1;animation:fpC 2.6s cubic-bezier(.2,.7,.2,1) both,fpC2 5.8s ease-in-out 2.6s infinite alternate}
@ .q .d{animation:fpD 3.4s cubic-bezier(.2,.7,.2,1) both,fpD2 7.8s ease-in-out 3.4s infinite alternate}
@ .q{transform:var(--qt)}
@ .one{opacity:0;transform:translateY(-14px);transition:opacity .6s,transform .8s cubic-bezier(.4,0,.2,1);pointer-events:none}
@ .two{visibility:visible}
@ .two i,@ .two .r{opacity:1;transform:none}'''.replace('@ .q .c0,','').replace('g.c{','g.e{')
def css(cid):
    B=f'html body#collection-{cid}';N=B+''.join(f':not(#h{k})' for k in range(1,7))
    st=lambda pre:STATE.replace('@ ',pre+' ')
    return f'''<style>
/* CONTACT «ΤΟ ΑΠΟΤΥΠΩΜΑ»: ακουμπάς τον αντίχειρα, παίρνει τα χρώματα του Αιγαίου και συστηνόμαστε (25 DEC) */
@property --on{{syntax:"<number>";inherits:true;initial-value:0}}
{B},{B} #siteWrapper,{B} #page,{B} #page .page-section{{background:#0b0b0b!important}}
/* HEADER ΣΤΟ CONTACT: ΧΩΡΙΣ ΜΠΑΡΑ, ΛΕΥΚΟ WORDMARK ΚΑΙ BURGER (25 DEC) */
{N} #header{{background:none!important;-webkit-background-clip:border-box!important;background-clip:border-box!important;box-shadow:none!important;-webkit-backdrop-filter:none!important;backdrop-filter:none!important}}
{N} #header .header-title-text a{{background:#fff!important}}
{N} #header .burger-box :is(.top-bun,.bottom-bun){{background-color:#fff!important}}
{N}:not(.header--menu-open) #siteWrapper>.cookie-banner-mount-point:empty{{background:#0b0b0b!important}}
/* μία οθόνη: χωρίς μπάρα κύλισης και χωρίς το ύψος που κρυβόταν πίσω από τις μπάρες του Safari (26 DEC) */
{N} #siteWrapper{{min-height:100vh!important;min-height:100svh!important}}
{N} #siteWrapper::after{{content:none!important;animation:none!important}}
/* όλη η πρώτη οθόνη */
{B} #page .fluid-engine{{display:block!important;padding:0!important;margin:0!important;max-width:none!important;min-height:0!important}}
{B} #page .content-wrapper{{padding:0!important;max-width:none!important}}
{B} #page .content{{width:100%!important;max-width:none!important}}
{B} #page .fe-block{{display:block!important;margin:0!important;width:auto!important;height:auto!important;transform:none!important}}
{B} #page .page-section{{min-height:0!important;padding:0!important}}
/* η παλιά φόρμα μένει στη σελίδα κρυφή, μέχρι το τελικό ok */
{B} #page .fluid-engine .fe-block:has(.sqs-block-form){{display:none!important}}
.fp{{--on:0;max-width:none!important;padding:0!important;position:relative;height:100vh;height:100svh;min-height:600px;overflow:hidden;background:#0b0b0b;font-family:"Inter Tight",system-ui,-apple-system,"Segoe UI",sans-serif;color:#f7f6f3;text-align:left;-webkit-font-smoothing:antialiased;transition:--on 0s 99999s}}
.fp:has(.q:active),.fp:has(#fpr:checked){{--on:1;transition:--on 0s 0s}}
.fp :where(h1,h2,p){{margin:0;padding:0;font:inherit;letter-spacing:inherit;text-transform:none;color:inherit}}
.fp a{{text-decoration:none!important;color:inherit}}
.fp #fpr{{position:absolute;opacity:0;width:1px;height:1px;margin:0;pointer-events:none}}
.fp #fpr:focus-visible~.v .q{{outline:1px solid rgba(236,235,231,.4);outline-offset:14px;border-radius:3px}}
.fp .q{{--qt:none;position:absolute;display:block;margin:0;cursor:pointer;transition:transform 1.8s cubic-bezier(.5,0,.1,1);-webkit-tap-highlight-color:transparent;-webkit-touch-callout:none;-webkit-user-select:none;user-select:none;touch-action:manipulation;right:12.5vw;top:max(96px,14svh);height:min(74svh,820px);height:min(calc(100svh - max(96px,14svh) - 9svh),820px);aspect-ratio:680/1056}}
.fp .q svg{{display:block;width:100%;height:100%;overflow:visible}}
.fp .q path{{stroke:#39393c;transition:opacity 1.5s ease-in-out}}
.fp .q .c{{stroke:url(#fpg);opacity:0}}
.fp .q stop{{transition:stop-color 3.2s cubic-bezier(.4,0,.3,1) .3s;stop-color:#2a2f9e}}
.fp .tx{{position:absolute;left:64px;bottom:9svh;width:min(41vw,620px)}}
.fp .one,.fp .two{{position:absolute;left:0;bottom:0;width:100%}}
.fp .one{{transition:opacity .6s,transform .8s}}
.fp .two{{visibility:hidden}}
.fp h1,.fp h2{{font-size:clamp(44px,5.2vw,88px);font-weight:300;line-height:1.02;letter-spacing:-.035em;color:#cfcdc7;text-wrap:balance}}
.fp .p{{margin-top:26px;max-width:470px;font-size:19px;font-weight:300;line-height:1.5;text-wrap:pretty}}
.fp i{{display:inline-block;font-style:normal}}
.fp .one i{{animation:fpW 1.1s cubic-bezier(.2,.7,.2,1) both}}
.fp .two i,.fp .two .r{{opacity:0;transform:translateY(.55em);transition:opacity 1.1s cubic-bezier(.2,.6,.3,1),transform 1.3s cubic-bezier(.2,.7,.2,1)}}
.fp .b3{{display:flex;gap:12px;margin-top:43px}}
.fp .b3 .r{{transform:translateY(12px)}}
.fp .b3 a{{display:flex;align-items:center;justify-content:center;box-sizing:border-box;height:46px;min-width:138px;padding:0 20px;border:1px solid rgba(236,235,231,.34);border-radius:3px;background:rgba(236,235,231,.06);color:#ecebe7;font-size:12px;font-weight:400;letter-spacing:.16em;line-height:1;text-transform:uppercase;white-space:nowrap;transition:background .35s,color .35s}}
.fp .dt{{display:flex;gap:28px;margin-top:22px;font-size:15px;font-weight:300;line-height:1.4;color:#8c8b87;white-space:nowrap}}
.fp .dt a{{display:inline-grid}}.fp .dt a::after{{content:attr(data-t);height:0;overflow:hidden;visibility:hidden;font-weight:600}}
@media(hover:hover){{.fp .b3 a:hover{{background:#ecebe7;color:#0b0b0b;font-weight:600}}.fp .dt a:hover{{font-weight:600;color:#f7f6f3}}}}
@media(max-width:1100px){{.fp .q{{right:7vw}}.fp .tx{{width:44vw}}.fp .b3{{gap:8px}}.fp .b3 a{{min-width:0;padding:0 16px}}}}
/* κινητό και όρθιο tablet: ο αντίχειρας πάνω, τα λόγια κάτω */
@media(max-width:767px),(orientation:portrait){{
.fp{{min-height:540px}}
.fp .q{{--qt:translateX(50%) scale(.6);right:50%;top:88px;height:calc(100svh - 88px - 232px);transform:translateX(50%);transform-origin:50% 0}}
.fp .tx{{left:20px;right:20px;width:auto;bottom:40px}}
.fp h1{{font-size:clamp(36px,10.4vw,44px)}}.fp h2{{font-size:clamp(33px,9.2vw,40px)}}
.fp .p{{margin-top:14px;font-size:17px;line-height:1.45}}
.fp .b3{{gap:8px;margin-top:32px}}.fp .b3 .r{{flex:1}}.fp .b3 a{{padding:0;min-width:0;letter-spacing:.12em}}
.fp .dt{{justify-content:space-between;gap:12px;margin-top:20px;font-size:14px}}
}}
@media(max-width:767px) and (min-height:760px){{.fp .q{{--qt:translateX(50%) scale(.72)}}}}
@media(min-width:600px) and (orientation:portrait){{.fp .tx{{left:64px;right:64px;bottom:64px}}.fp h1,.fp h2{{font-size:64px}}.fp .q{{--qt:translateX(50%) scale(.8);top:120px;height:calc(100svh - 120px - 330px)}}.fp .p{{font-size:19px}}.fp .b3 .r{{flex:none}}.fp .b3 a{{min-width:150px}}.fp .dt{{justify-content:flex-start;gap:28px;font-size:15px}}}}
@media(orientation:landscape) and (max-height:560px){{.fp{{min-height:380px}}.fp h1,.fp h2{{font-size:34px}}.fp .p{{font-size:15px;margin-top:10px}}.fp .b3{{margin-top:20px}}.fp .dt{{margin-top:12px;font-size:13px}}.fp .tx{{width:52vw;bottom:24px}}.fp .q{{top:64px;height:calc(100svh - 88px)}}}}
/* μόλις τον ακουμπήσεις */
{st('.fp:has(.q:active)')}
{st('.fp:has(#fpr:checked)')}
@container style(--on:1){{
{st('.fp .v')}
}}
@keyframes fpW{{from{{opacity:0;transform:translateY(.5em)}}}}
@keyframes fpA{{from{{stroke-dashoffset:0}}to{{stroke-dashoffset:120px}}}}@keyframes fpA2{{from{{stroke-dashoffset:120px}}to{{stroke-dashoffset:78px}}}}
@keyframes fpB{{from{{stroke-dashoffset:0}}to{{stroke-dashoffset:-150px}}}}@keyframes fpB2{{from{{stroke-dashoffset:-150px}}to{{stroke-dashoffset:-104px}}}}
@keyframes fpC{{from{{stroke-dashoffset:0}}to{{stroke-dashoffset:-90px}}}}@keyframes fpC2{{from{{stroke-dashoffset:-90px}}to{{stroke-dashoffset:-128px}}}}
@keyframes fpD{{from{{stroke-dashoffset:0}}to{{stroke-dashoffset:170px}}}}@keyframes fpD2{{from{{stroke-dashoffset:170px}}to{{stroke-dashoffset:126px}}}}
</style>'''
def page(l):
    t=T[l];q=lambda s:urllib.parse.quote(s,safe='');n='+30 693 6678106';e='info@studiobiograph.com'
    v=svg().replace('<g class="c"','<g class="e"')
    a=[('WhatsApp',f'https://wa.me/306936678106?text={q(t["m"])}',' target="_blank" rel="noopener"'),(t['call'],'tel:+306936678106',''),('Email',f'mailto:{e}?subject={q(t["sub"])}&amp;body={q(t["m"])}','')]
    bs=''.join(f'<div class="r" style="transition-delay:{4.0+i*.13:.2f}s"><a href="{h}"{x}>{n_}</a></div>' for i,(n_,h,x) in enumerate(a))
    return f'''<meta name="theme-color" content="#0B0B0B">{css(CID[l])}
<div class="bgp fp"><input type="radio" id="fpr" name="fpr" autocomplete="off" aria-label="{t['aria']}"><div class="v"><label class="q" for="fpr">{v}</label><div class="tx"><div class="one"><h1>{words(t['t'],.15)}</h1><p class="p">{words(t['s'],.75,.05)}</p></div><div class="two" aria-live="polite"><h2>{words(t['t2'],1.7,.11)}</h2><p class="p">{words(t['p'],2.3,.045)}</p><div class="b3">{bs}</div><div class="dt r" style="transition-delay:3.7s"><a href="tel:+306936678106" data-t="{n}">{n}</a><a href="mailto:{e}" data-t="{e}">{e}</a></div></div></div></div></div>'''
if __name__=='__main__':
    for l in CID:
        o=page(l);open(f'live/new-{l}.html','w').write(o);print(l,len(o))
        s=open(f"live/{'contact' if l=='en' else 'el-contact'}.html").read()
        # προεπισκόπηση μέσα στην πραγματική σελίδα: αλλάζει ο κώδικας, φεύγει η φόρμα
        i=s.index('<meta name="theme-color" content="#0B0B0B"><style>',s.index('<main'));j=s.index('</dl></div>',i)+11
        s=s[:i]+o+s[j:]
        k=s.index('<div class="sqs-block website-component-block sqs-block-website-component sqs-block-form');pass
        open(f'live/prev-{l}.html','w').write(s)
