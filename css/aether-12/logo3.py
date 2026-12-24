# logo3.py <βάση media> → patch/logo3.json {en, el}: The logo (ισοϋψείς) + ιδέα/εφαρμογή + κτίριο, ένα συνεχόμενο φόντο
import json,sys
B=sys.argv[1];DV='nod' not in sys.argv  # nod = χωρίς video στο desktop (μόνο εικόνα)
CSS='''<style>/* AETHER 13 (22 DEC): THE LOGO + ΚΤΙΡΙΟ ΣΑΝ ΕΝΑ ΣΥΝΕΧΟΜΕΝΟ ΤΟΠΙΟ, ΤΟ ΝΤΕΓΚΡΑΝΤΕ ΣΚΟΥΡΑΙΝΕΙ ΠΡΟΣ ΤΑ ΚΑΤΩ */
.bgp-ae{--k1:#7a2912;--k2:#521c14}
.bgp-ae :is(.lxt,.lxk){height:auto;min-height:100svh;overflow:hidden;position:relative;display:flex;flex-direction:column;justify-content:space-between;z-index:2;color:#fbf0e4}
.bgp-ae .lxt{background:var(--k1)}.bgp-ae .lxk{background:var(--k2)}
.bgp-ae :is(.lxt,.lxk) .lx-vd{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}
.bgp-ae :is(.lxt,.lxk) .lx-vd.m{display:none}
.bgp-ae :is(.lxt,.lxk)::before,.bgp-ae :is(.lxt,.lxk)::after{content:"";position:absolute;left:0;right:0;z-index:1;pointer-events:none}
.bgp-ae .lxt::before{top:0;height:34%;background:linear-gradient(rgba(58,16,9,.72),rgba(58,16,9,0))}
.bgp-ae .lxt::after{bottom:-1px;height:42%;background:linear-gradient(rgba(122,41,18,0),rgba(122,41,18,.55) 52%,var(--k1) 96%)}
.bgp-ae .lxk::before{top:-1px;height:40%;background:linear-gradient(var(--k2) 4%,rgba(82,28,20,.6) 46%,rgba(82,28,20,0))}
.bgp-ae .lxk::after{bottom:-1px;height:44%;background:linear-gradient(rgba(11,11,11,0),rgba(20,10,10,.66) 52%,#0b0b0b 98%)}
.bgp-ae :is(.lxt,.lxk) .head{position:relative;inset:auto;margin:0 auto;padding:var(--head-top) var(--m) 0;z-index:3;flex:none}
.bgp-ae :is(.lxt,.lxk) .head .ttl,.bgp-ae .lx-cap b{color:#fbf0e4}
.bgp-ae :is(.lxt,.lxk) .head .body,.bgp-ae .lx-cap span{color:rgba(251,240,228,.86)}
.bgp-ae .lx-cap{position:relative;z-index:3;flex:none;text-align:center;margin:0 auto;max-width:640px;padding:0 var(--m) 56px}
.bgp-ae .lx-cap b{display:block;font-size:30px;font-weight:300;letter-spacing:-.02em;line-height:1.15}
.bgp-ae .lx-cap span{display:block;font-size:17px;font-weight:300;line-height:1.5;margin-top:12px;text-wrap:balance}
.bgp-ae .lx-mid{position:relative;z-index:2;margin:-1px 0;background:linear-gradient(var(--k1),#742712 35%,var(--k2));display:flex;flex-direction:column;align-items:center;gap:64px;padding:72px 0}
.bgp-ae .lx-mid .lx-cap{padding:0 var(--m);margin:0;flex:none}
/* Η γραμμή του æ, οριζόντια από άκρη σε άκρη: ένα φως τη διασχίζει αργά, loop χωρίς scroll, μόνο transform */
.bgp-ae .lx-ln{position:relative;flex:none;align-self:stretch;height:1px;overflow:hidden;background:rgba(251,240,228,.34)}
.bgp-ae .lx-ln i{position:absolute;left:0;top:0;width:45%;height:100%;background:linear-gradient(90deg,rgba(255,255,255,0),#fff 80%,rgba(255,255,255,0));animation:lxLn 5s cubic-bezier(.45,0,.35,1) infinite}
@keyframes lxLn{0%{transform:translate3d(-100%,0,0)}75%,100%{transform:translate3d(230%,0,0)}}
@media (max-width:767px){.bgp-ae .lx-cap b{font-size:22px}.bgp-ae .lx-cap span{font-size:15px;margin-top:8px}
.bgp-ae .lx-mid{gap:43px;padding:43px 0}.bgp-ae .lx-mid .lx-cap{max-width:none}
.bgp-ae :is(.lxt,.lxk) .lx-vd.d{display:none}.bgp-ae :is(.lxt,.lxk) .lx-vd.m{display:block}}
@supports (-webkit-touch-callout:none){/* iPhone: σταθερή φωτό από κάτω, το video φαίνεται μόνο όσο παίζει (ποτέ play, ποτέ μαύρο) */
html body .bgp-ae :is(#aLt,#aLk) .lx-vd:not(#a):not(#b):not(#c):not(#d){opacity:.01!important}
html body .bgp-ae :is(#aLt,#aLk) .lx-vd.m:not(#a):not(#b):not(#c):not(#d){display:block!important}
html body .bgp-ae :is(#aLt,#aLk) .lx-vd:not(#a):not(#b):not(#c):not(#d):playing{opacity:1!important}
@media (min-width:768px){html body .bgp-ae :is(#aLt,#aLk) .lx-vd.m:not(#a):not(#b):not(#c):not(#d){display:none!important}html body .bgp-ae :is(#aLt,#aLk) .lx-vd.d:not(#a):not(#b):not(#c):not(#d){display:block!important}}
@media (min-width:768px){.bgp-ae .lxt .bio-iv{background-image:var(--pd)}}}
</style>'''
T={'en':dict(t='The logo',b='A quiet serif wordmark, built around one ligature: æ.',c='Two letters, one shared stroke.',s='The stems are three times the hairline. One crossbar runs through both letters and holds them together.',
i='The idea',ib='Aether is the bright upper air. The mark gives it structure: two letters, drawn like a floor plan.',a='The application',ab='One colour, no effects. The full wordmark leads the website, the æ stands alone where space is tight.',
t2='From mark to building',b2='Seen from above, it is the logo. From the street, it is a place.',c2='33 floors, one for every development.',s2='The outline becomes the plan. Every curve turns into a wall, every counter into a courtyard.'),
'el':dict(t='Το λογότυπο',b='Ένα διακριτικό serif λογότυπο, χτισμένο γύρω από ένα δίψηφο σύμπλεγμα: æ.',c='Δύο γράμματα, μία κοινή γραμμή.',s='Οι κορμοί είναι τρεις φορές η λεπτή γραμμή. Μία οριζόντια κρατά μαζί τα δύο γράμματα.',
i='Η ιδέα',ib='Αιθέρας, ο φωτεινός αέρας ψηλά. Το σήμα τού δίνει δομή, δύο γράμματα σαν κάτοψη.',a='Η εφαρμογή',ab='Ένα χρώμα, χωρίς εφέ. Ολόκληρο το λογότυπο στο website, μόνο το æ στα μικρά μεγέθη.',
t2='Από το σήμα στο κτίριο',b2='Από ψηλά είναι το λογότυπο. Από τον δρόμο είναι ένας τόπος.',c2='33 όροφοι, ένας για κάθε έργο.',s2='Το περίγραμμα γίνεται κάτοψη. Κάθε καμπύλη γίνεται τοίχος και κάθε κενό αίθριο.')}
def media(n):
    v=lambda k:f'<video class="lx-vd {k}" src="{B}{n}-{k}.mp4" poster="{B}{n}-{k}.jpg" autoplay muted loop playsinline webkit-playsinline preload="auto" disablepictureinpicture disableremoteplayback></video>'
    vd=v('d') if DV else f'<img class="lx-vd d" src="{B}{n}-d.jpg" alt="">'
    return f'<picture class="bio-iv" aria-hidden="true" style="--pd:url({B}{n}-d.jpg);--pm:url({B}{n}-m.jpg)"><source media="(min-width:768px)" srcset="{B}{n}-d.jpg"><img src="{B}{n}-m.jpg" alt=""></picture>'+vd+v('m')
cap=lambda b,s:f'<div class="lx-cap"><b>{b}</b><span>{s}</span></div>'
sec=lambda c,i,n,t,b,h,s:f'<section class="asc {c}" id="{i}">{media(n)}<div class="head"><h2 class="ttl">{t}</h2><p class="body">{b}</p></div>{cap(h,s)}</section>'
json.dump({k:CSS+'\n'+sec('lxt','aLt','ae-contour',x['t'],x['b'],x['c'],x['s'])+f'\n<div class="lx-mid">{cap(x["i"],x["ib"])}<div class="lx-ln" aria-hidden="true"><i></i></div>{cap(x["a"],x["ab"])}</div>\n'+sec('lxk','aLk','ae-terrain',x['t2'],x['b2'],x['c2'],x['s2']) for k,x in T.items()},open('patch/logo3.json','w'),ensure_ascii=False)
