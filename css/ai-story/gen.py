# AI story, Capabilities: παράγει index.html (2 ιστορίες, EN/ΕΛ). Η κίνηση είναι μόνο CSS, το JS είναι μόνο για τους διακόπτες της προεπισκόπησης
import os
def T(en,el,tag='span',c=''): return f'<{tag} class="en {c}" lang="en">{en}</{tag}><{tag} class="el {c}" lang="el">{el}</{tag}>'
def H(en,el,c=''): return f'<h2 class="{c}">{T(en,el)}</h2>'
def P(en,el,c=''): return f'<p class="{c}">{T(en,el)}</p>'
def V(n,c=''): return f'<video class="{c}" src="m/{n}.mp4" poster="m/{n}.jpg" autoplay muted loop playsinline preload="auto"></video>'
CTA='<a class="cta" href="#top">'+T('Start a project','Ξεκίνα ένα project')+'</a>'
FAB=[('silk','Silk','Μετάξι'),('red','Lacquer','Λάκα'),('chrome','Chrome','Χρώμιο'),('velvet','Velvet','Βελούδο'),('gold','Gold','Χρυσός'),('blue','Cobalt','Κοβάλτιο'),('latex','Latex','Λάτεξ'),('clay','Clay','Πηλός'),('copper','Copper','Χαλκός'),('linen','Linen','Λινό'),('silk','Silk','Μετάξι')]
n=len(FAB);kf='';im='';lb=''
for i,(m,e,g) in enumerate(FAB):
    a=8+i*(74/n);b=8+(i+1)*(74/n)
    if i==0: kf+=f'@keyframes f0{{0%,100%{{opacity:1}}}}@keyframes l0{{0%,{b:.2f}%{{opacity:1}}{b+.01:.2f}%,100%{{opacity:0}}}}'
    else:
        kf+=f'@keyframes f{i}{{0%,{a:.2f}%{{opacity:0}}{a+.6:.2f}%,100%{{opacity:1}}}}'
        kf+=f'@keyframes l{i}{{0%,{a:.2f}%{{opacity:0}}{a+.01:.2f}%{{opacity:1}}'+('100%{opacity:1}}' if i==n-1 else f'{b:.2f}%{{opacity:1}}{b+.01:.2f}%,100%{{opacity:0}}}}')
    im+=f'<img src="m/f-{m}.jpg" alt="" style="animation-name:f{i}">'
    lb+=f'<b style="animation-name:l{i}">{T(e,g)}</b>'
use=[('house',('Research','Έρευνα'),('The market, the reviews, the competitors. Read in full before the first sketch, then checked at the source.','Η αγορά, οι κριτικές, ο ανταγωνισμός. Διαβάζονται ολόκληρα πριν από το πρώτο σχέδιο και ελέγχονται στην πηγή.'),('Directions','Κατευθύνσεις'),('More visual routes on the table early, while changing course still costs nothing.','Περισσότεροι οπτικοί δρόμοι από νωρίς, όσο η αλλαγή πορείας δεν κοστίζει ακόμη τίποτα.')),
('bottle',('Image & film','Εικόνα & film'),('One real shoot goes further. New formats, cleaner frames, stills that move.','Μία πραγματική φωτογράφιση πάει πιο μακριά. Νέα κάδρα, πιο καθαρές εικόνες, φωτογραφίες που κινούνται.'),('Words','Κείμενα'),('Tone tested in two languages. The final line is always written by a person.','Ο τόνος δοκιμάζεται σε δύο γλώσσες. Την τελική φράση τη γράφει πάντα άνθρωπος.')),
('phone',('Websites','Websites'),('A working prototype on your phone early on. You decide by touching it.','Ένα πρωτότυπο που λειτουργεί στο κινητό σου από νωρίς. Αποφασίζεις αγγίζοντάς το.'),('AI search','Αναζήτηση με AI'),('Pages structured so that Google and AI assistants can read them. No promised rankings.','Σελίδες δομημένες ώστε να τις διαβάζουν η Google και οι βοηθοί AI. Χωρίς υποσχέσεις κατάταξης.'))]
pan=''.join(f'<section class="pan"><img src="m/v-{k}.jpg" alt=""><i class="sh"></i><div class="two"><div><h3>{T(*a)}</h3>{P(*b)}</div><div><h3>{T(*c)}</h3>{P(*d)}</div></div></section>' for k,a,b,c,d in use)
rules=[(('The idea comes first','Πρώτα η ιδέα'),('No tool opens before the brief is agreed: who it is for, what it says, what it must never look like.','Κανένα εργαλείο δεν ανοίγει πριν συμφωνηθεί το brief: σε ποιον μιλά, τι λέει, με τι δεν πρέπει ποτέ να μοιάζει.')),
(('Real stays real','Το αληθινό μένει αληθινό'),('Your rooms, dishes, products and people are shown as they are. The room in the picture is the room the guest walks into.','Οι χώροι, τα πιάτα, τα προϊόντα και οι άνθρωποί σου δείχνονται όπως είναι. Το δωμάτιο της φωτογραφίας είναι το δωμάτιο που θα βρει ο επισκέπτης.')),
(('Your files stay yours','Τα αρχεία σου μένουν δικά σου'),('Confidential material never goes into public tools.','Εμπιστευτικό υλικό δεν μπαίνει ποτέ σε δημόσια εργαλεία.')),
(('Everything is checked','Όλα ελέγχονται'),('Facts, details, licences, type. Then it is refined by hand until nothing looks generated.','Στοιχεία, λεπτομέρειες, άδειες, τυπογραφία. Μετά δουλεύεται στο χέρι, μέχρι τίποτα να μη δείχνει φτιαγμένο από μηχανή.')),
(('You always know','Ξέρεις πάντα'),('You are told where AI was used. The studio answers for all of it.','Σου λέμε πού χρησιμοποιήθηκε AI. Για όλα απαντά το studio.'))]
rul=''.join(f'<li><h3>{T(*a)}</h3>{P(*b)}</li>' for a,b in rules)
gain=[(('You see more before you decide.','Βλέπεις περισσότερα πριν αποφασίσεις.'),('Options arrive early, on a real screen.','Οι επιλογές έρχονται νωρίς, σε πραγματική οθόνη.')),
(('The budget goes where people look.','Το budget πάει εκεί που κοιτάζει ο κόσμος.'),('Less of it on repetition, more on design, photography and detail.','Λιγότερο στην επανάληψη, περισσότερο στο design, στη φωτογραφία και στη λεπτομέρεια.')),
(('One shoot lasts longer.','Μία φωτογράφιση κρατά περισσότερο.'),('The same material feeds the website, the reels and the season after.','Το ίδιο υλικό τροφοδοτεί το website, τα reels και την επόμενη σεζόν.')),
(('It looks like you.','Μοιάζει με εσένα.'),('Everyone has the same tools. Your idea is the part nobody else has.','Τα εργαλεία τα έχουν όλοι. Η ιδέα σου είναι αυτό που δεν έχει κανείς άλλος.'))]
gai=''.join(f'<li><h2>{T(*a)}</h2>{P(*b)}</li>' for a,b in gain)
s1=f'''<main id="s1">
<section class="pin" style="--h:270svh"><div class="st">{V('c-none','fit')}<div class="tx a1">{H('AI can make almost anything.','Το AI φτιάχνει σχεδόν τα πάντα.')}</div><div class="tx a2">{H('Without an idea, it falls flat.','Χωρίς ιδέα, δεν στέκεται.')}</div></div></section>
<section class="pin" style="--h:270svh"><div class="st">{V('c-chair','fit sf')}<div class="tx a1">{H('Give it an idea and it takes shape.','Με μια ιδέα από κάτω, παίρνει μορφή.')}</div><div class="tx a2 lo">{P('At Studio Biograph AI comes second. First comes direction: who the brand is for, what it should say, and what is worth making at all.','Στο Studio Biograph το AI έρχεται δεύτερο. Πρώτα έρχεται η κατεύθυνση: σε ποιον μιλά το brand, τι έχει να πει και τι αξίζει να φτιαχτεί.')}</div></div></section>
<section class="pin" style="--h:560svh"><div class="st fab">{im}<div class="tx a0">{H('One idea. Endless ways to dress it.','Μία ιδέα. Άπειροι τρόποι να ντυθεί.')}</div><div class="tx a9">{H('One of them is yours.','Ένας είναι ο δικός σου.')}{P('AI opens the options. The studio chooses.','Το AI ανοίγει δρόμους. Το studio διαλέγει.')}</div><div class="lb">{lb}</div></div></section>
<section class="ttl">{H('What the studio uses it for','Πού το χρησιμοποιεί το studio')}</section>
{pan}
<section class="pap">{H('How it is run','Πώς δουλεύει')}<ol>{rul}</ol></section>
<section class="gn"><div class="bg">{V('silk')}<i></i></div><ul>{gai}</ul></section>
<section class="pin" style="--h:200svh"><div class="st">{V('c-mark','fit sf')}<div class="tx b1">{H('Fabrics change. The idea stays.','Τα υφάσματα αλλάζουν. Η ιδέα μένει.')}</div><div class="tx b1 bot">{CTA}</div></div></section>
</main>'''
dv=[('crete','The Crete Collection'),('fs','Food &amp; Style'),('aether','Aether Development')]
dvh='';dk=''
for i,(k,nm) in enumerate(dv):
    a=4+i*32;z=(i<2)
    dk+=f'@keyframes r{i}{{0%,{a}%{{opacity:0}}{a+12}%,100%{{opacity:1}}}}@keyframes q{i}{{0%,{a+17}%{{opacity:0}}{a+19}%,100%{{opacity:1}}}}'
    dk+=f'@keyframes w{i}{{0%{{opacity:{0 if i else 1}}}{a}%{{opacity:{0 if i else 1}}}{a+.1}%,100%{{opacity:1}}}}@keyframes n{i}{{0%,{a+19}%{{opacity:0}}{a+21}%,{a+31 if z else 100}%{{opacity:1}}'+(f'{a+32}%,100%{{opacity:0}}' if z else '')+'}'
    dvh+=f'<i class="wet" style="animation-name:w{i}"></i><img src="m/p-{k}-r.jpg" alt="" style="animation-name:r{i}"><img src="m/p-{k}.jpg" alt="" style="animation-name:q{i}"><b style="animation-name:n{i}">{nm}</b>'
tr=[(('Expose','Έκθεση'),('The brief. Who it is for, what it says, what it must never look like. Nothing is generated before this.','Το brief. Σε ποιον μιλά, τι λέει, με τι δεν πρέπει ποτέ να μοιάζει. Πριν από αυτό δεν παράγεται τίποτα.')),
(('Develop','Εμφάνιση'),('AI brings up the possibilities: research, visual routes, prototypes that work on a phone.','Το AI φέρνει στην επιφάνεια τις δυνατότητες: έρευνα, οπτικούς δρόμους, πρωτότυπα που δουλεύουν στο κινητό.')),
(('Stop','Διακοπή'),('A photographer lifts the print at the right second. The studio does the same with ideas.','Ο φωτογράφος σηκώνει το χαρτί στο σωστό δευτερόλεπτο. Το studio κάνει το ίδιο με τις ιδέες.')),
(('Fix','Στερέωση'),('Design, type, film and code are finished by hand. Facts and licences are checked.','Design, τυπογραφία, film και κώδικας τελειώνουν στο χέρι. Στοιχεία και άδειες ελέγχονται.')),
(('Lights on','Φως'),('You see everything, and you are told where AI was used.','Τα βλέπεις όλα και ξέρεις πού χρησιμοποιήθηκε AI.'))]
trh=''.join(f'<li><h2>{T(*a)}</h2>{P(*b)}</li>' for a,b in tr)
s2=f'''<main id="s2">
<section class="pin" style="--h:270svh"><div class="st">{V('d-develop')}<i class="sh"></i><div class="tx a1">{H('In a darkroom, the picture is on the paper before anyone can see it.','Στον σκοτεινό θάλαμο, η εικόνα είναι στο χαρτί πριν τη δει κανείς.')}</div><div class="tx a2">{H('It is called a latent image.','Τη λένε λανθάνουσα εικόνα.')}</div></div></section>
<section class="pin" style="--h:270svh"><div class="st">{V('d-contact')}<i class="sh"></i><div class="tx a1">{H('AI holds almost any picture you can ask for.','Το AI κρατά σχεδόν κάθε εικόνα που μπορείς να ζητήσεις.')}</div><div class="tx a2">{H('Someone has to know which one to develop.','Κάποιος πρέπει να ξέρει ποια αξίζει να εμφανιστεί.')}</div></div></section>
<section class="pin" style="--h:620svh"><div class="st dev">{dvh}<i class="cp"></i></div></section>
<section class="gn tr"><div class="bg">{V('d-tray')}<i></i></div><ul>{trh}</ul></section>
<section class="pap">{H('What it changes for you','Τι αλλάζει για σένα')}<ol>{''.join(f"<li><h3>{T(*a)}</h3>{P(*b)}</li>" for a,b in gain)}</ol></section>
<section class="pin" style="--h:170svh"><div class="st">{V('d-hands')}<i class="sh"></i><div class="tx b1">{H('The tool is new. The eye is not.','Το εργαλείο είναι καινούριο. Το μάτι όχι.')}</div><div class="tx b1 bot">{CTA}</div></div></section>
</main>'''
css='''
:root{color-scheme:dark}*{box-sizing:border-box;min-width:0}html{background:#000;-webkit-text-size-adjust:100%}
body{margin:0;background:#000;color:#F7F6F3;font:300 17px/1.45 "Inter Tight",system-ui,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}
h2,h3,p,ol,ul{margin:0;padding:0;font-weight:300;list-style:none}h2{font-size:38px;line-height:1.04;letter-spacing:-.03em;color:#CFCDC7;text-wrap:balance}h3{font-size:24px;line-height:1.1;letter-spacing:-.02em;color:#CFCDC7}
body[data-l=en] .el,body[data-l=el] .en{display:none}body[data-s="1"] #s2,body[data-s="2"] #s1{display:none}
.pin{height:var(--h);view-timeline:--p block;position:relative}.st{position:sticky;top:0;height:100svh;overflow:hidden;background:#000}
.st>video,.st>img,.pan>img,.bg video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.tx{position:absolute;left:20px;right:20px;top:104px;text-align:center;z-index:4}.tx p{max-width:34ch;margin:11px auto 0;text-wrap:pretty}.tx.bot{top:auto;bottom:36px}
.sh{position:absolute;inset:0;z-index:2;background:linear-gradient(180deg,rgba(0,0,0,.72),rgba(0,0,0,.3) 34%,rgba(0,0,0,0) 52%,rgba(0,0,0,0) 66%,rgba(0,0,0,.6))}
.a1,.a2,.a0,.a9,.b1,.fab img,.lb b,.dev>*{animation:linear both;animation-timeline:--p;animation-range:contain 0% contain 100%}
.a1{animation-name:a1}.a2{animation-name:a2}.a0{animation-name:a0}.a9{animation-name:a9}.b1{animation-name:b1}
@keyframes a1{0%,34%{opacity:1;transform:none}46%,100%{opacity:0;transform:translateY(-18px)}}
@keyframes a2{0%,48%{opacity:0;transform:translateY(18px)}62%,100%{opacity:1;transform:none}}
@keyframes a0{0%,70%{opacity:1}76%,100%{opacity:0}}@keyframes a9{0%,82%{opacity:0;transform:translateY(18px)}92%,100%{opacity:1;transform:none}}
@keyframes b1{0%,20%{opacity:0;transform:translateY(18px)}55%,100%{opacity:1;transform:none}}
.lb{position:absolute;left:0;right:0;bottom:36px;height:24px;z-index:4;text-align:center}.lb b{position:absolute;inset:0;font-weight:300;font-size:17px}
@media(max-width:767px){.sf,.fab img{transform:translateY(10svh)}}.ttl{padding:128px 20px 20px;text-align:center;background:#000}
.pan{position:relative;height:100svh;overflow:hidden;background:#000}.pan>img{top:-9%}.two{position:absolute;left:20px;right:20px;bottom:44px;z-index:3;display:grid;gap:26px;text-align:center;justify-items:center}.two p{margin-top:8px;max-width:36ch;text-wrap:pretty}.pan .sh{background:linear-gradient(180deg,rgba(0,0,0,0) 42%,rgba(0,0,0,.82) 66%,#000)}
.pap{background:#ECEBE7;color:#5d5b56;padding:88px 20px}.pap h2,.pap h3{color:#0B0B0B}.pap ol{margin-top:43px;display:grid;gap:43px}.pap h3{font-size:28px;line-height:1.06}.pap li p{margin-top:11px;max-width:40ch;text-wrap:pretty}
.gn{position:relative;background:#000}.bg{position:sticky;top:0;height:100svh;overflow:hidden}.bg i{position:absolute;inset:0;background:rgba(0,0,0,.34)}.gn ul{position:relative;z-index:2;margin-top:-100svh}.gn li{min-height:100svh;display:flex;flex-direction:column;justify-content:center;text-align:center;align-items:center;padding:0 20px;view-timeline:--g block}
.gn li>*{animation:g linear both;animation-timeline:--g;animation-range:cover 0% cover 100%}.gn p{margin-top:14px;max-width:34ch;text-wrap:balance}@keyframes g{0%,26%{opacity:0}42%,60%{opacity:1}76%,100%{opacity:0}}
.tr .bg i{background:rgba(0,0,0,.4)}
.wet{position:absolute;inset:0;background:#9c2a0b}.dev b{position:absolute;left:20px;right:20px;bottom:44px;text-align:center;font-weight:300;font-size:17px;color:#fff;z-index:5;text-shadow:0 0 22px rgba(0,0,0,.6)}
.dev .cp{position:absolute;inset:60% 0 0;background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.55));z-index:4;animation:none}.cta{display:inline-flex;align-items:center;justify-content:center;height:46px;padding:0 26px;border-radius:3px;border:1px solid rgba(255,255,255,.42);background:rgba(20,20,20,.3);-webkit-backdrop-filter:blur(18px);backdrop-filter:blur(18px);color:#fff;text-decoration:none;font-size:12px;font-weight:400;letter-spacing:.08em;text-transform:uppercase}.el.cta,.cta .el{letter-spacing:.06em}
.sw{position:fixed;z-index:50;left:50%;top:14px;transform:translateX(-50%);display:flex;gap:2px;background:rgba(24,24,24,.78);-webkit-backdrop-filter:blur(20px);backdrop-filter:blur(20px);border-radius:4px;padding:3px;white-space:nowrap}.sw button{all:unset;cursor:pointer;min-height:40px;padding:0 13px;font:400 14px/40px "Inter Tight",system-ui,sans-serif;color:#b9b7b1;border-radius:3px}.sw button[aria-pressed=true]{background:#ECEBE7;color:#0B0B0B}.sw button:focus-visible{outline:2px solid #fff}
@media(min-width:768px){.fit,.fab img{transform:translateY(7svh)}h2{font-size:64px}.tx h2{max-width:16ch;margin-inline:auto}h3{font-size:30px}body{font-size:19px}.tx{top:9svh}.fit,.fab img,.pan>img{object-fit:contain!important;-webkit-mask-image:linear-gradient(90deg,transparent calc(50% - 28svh),#000 calc(50% - 16svh),#000 calc(50% + 16svh),transparent calc(50% + 28svh));mask-image:linear-gradient(90deg,transparent calc(50% - 28svh),#000 calc(50% - 16svh),#000 calc(50% + 16svh),transparent calc(50% + 28svh))}.fab img{background:#000}.two{grid-template-columns:1fr 1fr;left:64px;right:64px;gap:52svh;top:0;bottom:0;align-items:center}.pan .sh{background:none}.pan>img{top:0}.pap{padding:128px 64px}.pap ol{grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:67px 48px;margin-top:67px}.gn h2{max-width:18ch}}
@supports not (animation-timeline:view()){.pin{height:auto}.st{position:relative}.a1{display:none}.a0{display:none}.gn li{min-height:70svh}.dev{height:100svh}}
'''
html=f'''<!DOCTYPE html><html lang="el"><head><meta charset="utf-8"><title>AI story, Capabilities</title><meta name="claude:search" content="Two scroll-driven film-like stories proposing how a creative studio presents its use of AI: one told with silk falling over veiled forms, one in a photographic darkroom. English and Greek copy, live on mobile."><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;600&display=swap" rel="stylesheet"><style>{css}{kf}{dk}</style></head><body data-s="1" data-l="en" id="top">
{s1}{s2}
<div class="sw" role="group" aria-label="Προεπισκόπηση"><button data-k="s" data-v="1">Το ύφασμα</button><button data-k="s" data-v="2">Ο θάλαμος</button><button data-k="l" data-v="en">EN</button><button data-k="l" data-v="el">ΕΛ</button></div>
<script>const B=document.body;function u(){{document.querySelectorAll('.sw button').forEach(b=>b.setAttribute('aria-pressed',B.dataset[b.dataset.k]==b.dataset.v));document.querySelectorAll('video').forEach(v=>{{v.offsetParent===null?v.pause():v.play().catch(()=>{{}})}})}}document.querySelectorAll('.sw button').forEach(b=>b.onclick=()=>{{B.dataset[b.dataset.k]=b.dataset.v;if(b.dataset.k=='s')scrollTo(0,0);u()}});u()</script></body></html>'''
open(os.path.dirname(os.path.abspath(__file__))+'/index.html','w').write(html)
