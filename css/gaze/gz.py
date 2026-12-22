# «Το βλέμμα» για το live: κάθε στάση = μία κατάσταση, η κίνηση είναι CSS transitions σε transform/opacity (τα τρέχει η GPU). Χωρίς JS
import re,json,sys
sys.path.insert(0,'/root/w/ap')
from lib import I
L={'en':0,'el':1}
STEP=40
W=[(435809,'wheat',('Research','Έρευνα'),('First, the harvest.','Πρώτα ο θερισμός.'),('The market, the reviews, the competitors. Read in full before the first sketch, checked at the source.','Αγορά, κριτικές, ανταγωνισμός. Διαβάζονται πριν από το πρώτο σχέδιο και ελέγχονται στην πηγή.'),('Pieter Bruegel the Elder',)*2,('The Harvesters',)*2,('1565',)*2),
(435868,'cards',('Directions','Κατευθύνσεις'),('See every hand. Play one.','Όλα τα χαρτιά στο τραπέζι. Παίζεται ένα.'),('More visual routes early on, while it is still easy to change course.','Περισσότεροι οπτικοί δρόμοι από νωρίς, όσο η αλλαγή πορείας είναι ακόμα εύκολη.'),('Paul Cézanne',)*2,('The Card Players',)*2,('1890–92',)*2),
(1,'window',('Image & film','Εικόνα & film'),('It was always about the light.','Πάντα ήταν θέμα φωτός.'),('One real shoot goes further: new formats, cleaner frames, stills that move.','Μία πραγματική φωτογράφιση πάει πιο μακριά: νέα κάδρα, καθαρές εικόνες, φωτογραφίες που κινούνται.'),('Studio Biograph',)*2,('The Eye',)*2,('inspired by Picasso painting with light, 2026','εμπνευσμένο από τον Picasso που ζωγραφίζει με φως, 2026')),
(435844,'fork',('Words','Κείμενα'),('Tuned before anyone listens.','Κουρδισμένα πριν ακουστούν.'),('The tone is tested in two languages. The final line is always written by a person.','Ο τόνος δοκιμάζεται σε δύο γλώσσες. Την τελική φράση τη γράφει πάντα άνθρωπος.'),('Caravaggio',)*2,('The Musicians',)*2,('1597',)*2),
(45434,'wave',('Websites','Websites'),('Moves like water. Stands like Fuji.','Κυλά σαν νερό. Στέκεται σαν το Φούτζι.'),('A working prototype on your phone early on. You decide by touching it.','Ένα πρωτότυπο που λειτουργεί στο κινητό σας από νωρίς. Αποφασίζετε αγγίζοντάς το.'),('Katsushika Hokusai',)*2,('Under the Wave off Kanagawa',)*2,('ca. 1830–32',)*2),
(547951,'face',('AI search','Αναζήτηση με AI'),('The face they remember.','Το πρόσωπο που θυμούνται.'),('Pages built so that Google and AI assistants can read them. No promised rankings.','Σελίδες δομημένες ώστε να τις διαβάζουν η Google και οι βοηθοί AI. Χωρίς υποσχέσεις κατάταξης.'),('Artist unknown','Άγνωστος ζωγράφος'),('Portrait of the Boy Eutyches','Portrait of the Boy Eutyches'),('AD 100–150','100–150 μ.Χ.'))]
R=[(435809,'door',('The idea enters first.','Η ιδέα μπαίνει πρώτη.'),('No tool opens before the brief is agreed.','Κανένα εργαλείο δεν ανοίγει πριν συμφωνηθεί το brief.')),
(435868,'rope',('Please do not touch what is real.','Μην αγγίζετε το αληθινό.'),('Your rooms, dishes, products and people are shown as they are.','Οι χώροι, τα πιάτα, τα προϊόντα και οι άνθρωποι του χώρου σας δείχνονται όπως είναι.')),
(1,'label',('Nothing leaves the room.','Τίποτα δεν βγαίνει από την αίθουσα.'),('Confidential material never goes into public tools.','Εμπιστευτικό υλικό δεν μπαίνει ποτέ σε δημόσια εργαλεία.')),
(435844,'loupe',('Every piece is inspected.','Κάθε έργο περνά από έλεγχο.'),('Facts, licences, type. Refined by hand until nothing looks generated.','Στοιχεία, άδειες, τυπογραφία. Δουλεύεται στο χέρι μέχρι τίποτα να μη δείχνει έτοιμο.')),
(45434,'label',('The label always says so.','Η ταμπέλα το γράφει πάντα.'),('You are told where AI was used. The studio answers for all of it.','Λέγεται πάντα πού χρησιμοποιήθηκε AI. Για όλα απαντά το studio.'))]
OPEN=[('eye',('AI has seen almost every painting.','Το AI έχει δει σχεδόν όλους τους πίνακες.'),None),(None,('It has never stood in front of one.','Δεν έχει σταθεί μπροστά σε κανέναν.'),None),(None,('That takes an eye.','Θέλει μάτι.'),('At Studio Biograph AI opens the options. Direction, taste and the final decision stay with the studio.','Στο Studio Biograph το AI ανοίγει δρόμους. Η κατεύθυνση, το γούστο και η τελική απόφαση μένουν στο studio.'))]
LG=[('zahara2','Zahara',62),('coffee-science','Coffee Science',62),('nikol-pilates','Nikol Pilates',46),('food-style-2','Food & Style',62),('titan-office','Titan Office',37),('aether-development','Aether Development',30)]
class M:
    """μεταβλητές κατάστασης: κάθε μεταβλητή γράφεται μόνο στα βήματα που αλλάζει"""
    def __init__(s): s.v={};s.n=0
    def var(s,vals):
        k=f'--v{s.n}';s.n+=1;s.v[k]=vals;return f'var({k})'
    def css(s,N,name):
        at=lambda n:0 if n==0 else (n-.6)/(N-1)*100
        d=[{} for _ in range(N)]
        for k,v in s.v.items():
            assert len(v)==N,(k,len(v),N)
            for n in range(N):
                if n==0 or v[n]!=v[n-1]: d[n][k]=v[n]
        o=''.join(f'{at(n):.3f}%{{'+''.join(f'{k}:{x};' for k,x in d[n].items())+'}' for n in range(N) if d[n])
        return f'.{name}{{'+''.join(f'{k}:{v[0]};' for k,v in s.v.items())+f'}}\n@keyframes {name}{{{o}100%{{'+''.join(f'{k}:{v[-1]};' for k,v in s.v.items())+'}}'
E1='cubic-bezier(.62,.02,.2,1)';E2='cubic-bezier(.22,.7,.2,1)'
def pic(U,n,c,st,al=''):
    return f'<picture><source media="(min-width:768px)" srcset="{U}d/{n}.webp"><img class="{c}" src="{U}m/{n}.webp" alt="{al}" decoding="async" style="{st}"></picture>'
LIVE={'436532','435809','45434','1'}   # πίνακες όπου κάτι κινείται: πινελιές, στάχυα, θάλασσα
def live(U,i,d,st,mb=False):
    """βίντεο πάνω από τον ακίνητο πίνακα. iPhone: το βίντεο φαίνεται ΜΟΝΟ όσο παίζει (:playing), αλλιώς μένει ο πίνακας, ποτέ κουμπί play.
    Ποτέ mp4 μέσα σε <img>: κρατά κάθε καρέ ασυμπίεστο στη μνήμη και το Safari κλείνει τη σελίδα"""
    v=lambda f:f'{U}v/{i}-{f}.mp4'
    mob=f'<source src="{v("m")}" type="video/mp4">' if mb else ''   # κινητό: κανένα βίντεο στους πίνακες της σελίδας, το Safari του iPhone έκλεινε τη σελίδα
    return f'<span class="p lv" style="{st};display:{d}" aria-hidden="true"><video autoplay muted loop playsinline preload="metadata" disablepictureinpicture disableremoteplayback tabindex="-1"><source media="(min-width:768px)" src="{v("d")}" type="video/mp4">{mob}</video></span>'
def kit(l,U,N):
    # ΚΑΝΟΝΑΣ: ποτέ var() μέσα σε transition/animation (ο Chrome τα ακυρώνει όταν η μεταβλητή έρχεται από keyframes).
    # «έρχεται αργά, φεύγει αμέσως» = δύο στρώματα opacity: το έξω .3s χωρίς καθυστέρηση, το μέσα με καθυστέρηση
    t=lambda p:p[L[l]];m=M();V=m.var
    P=[];X=[]
    st=lambda f:[f(n) for n in range(N)]
    on=lambda a,b=None:V(st(lambda n:1 if a<=n<=(b or a) else 0))
    vis=lambda a,b:V(st(lambda n:'block' if a<=n<=b else 'none'))
    def sc(z,a,b,inner,c=''): return f'<div class="sc {c}" style="z-index:{z};--m:{vis(a,b)}">{inner}</div>'
    def painting(i,sp,z):
        # πύλη: μπαίνει στη θέση της μόνο όταν η προηγούμενη ίριδα έχει καλύψει την οθόνη, και φεύγει αμέσως στην επιστροφή
        g=V(st(lambda n:1 if n>=sp-1 else .004 if n>=sp-3 else 0));s=V(st(lambda n:1.3 if n<sp else 1 if n==sp else 1.22))
        P.append(sc(z,sp-2,sp+2,f'<div class="g" style="opacity:{g}"><div class="g2" style="opacity:{g}">'+pic(U,f'{i}-p','p',f'transform:scale({s})')+(live(U,i,V(st(lambda n:'block' if sp-1<=n<=sp+1 else 'none')),f'transform:scale({s})') if str(i) in LIVE else '')+'</div></div>'))
    def iris(i,a,b=None,fly=True,ent=True):
        b=b or a
        o=V(st(lambda n:1 if a<=n<=b or (n==b+1 and fly) else .004 if a-3<=n<a else 0));s=V(st(lambda n:(1 if n<a-1 else 1.42 if a==1 else 1.9 if ent else 1) if n<a else 1 if n<=b else 3.7 if fly else 1));r=V(st(lambda n:-64 if n<a else (n-a)*24 if n<=b else (b-a)*24+34))
        return pic(U,f'{i}-i','i',f'opacity:{o};transform:rotate(calc({r}*1deg)) scale({s})').replace('<picture>','<picture class="br">')
    def disc(a,b):
        o=V(st(lambda n:1 if n<=b else 0));s=V(st(lambda n:0 if n<a else 1));return f'<i class="k" style="opacity:{o};transform:scale({s})"></i>'
    def text(a,ic,k,h,p=None,c='',tag='h2'):
        o=on(a);y=V(st(lambda n:14 if n<a else 0 if n==a else -10))
        return f'<div class="t {c}" style="opacity:{o}"><div style="opacity:{o};transform:translateY(calc({y}*1px))">'+(I[ic] if ic else '')+(f'<small>{t(k)}</small>' if k else '')+f'<{tag}>{t(h)}</{tag}>'+(f'<p>{t(p)}</p>' if p else '')+'</div></div>'
    def label(a,who,wt,yr):
        o=on(a);return f'<div class="lb" style="opacity:{o}"><p class="lab" style="opacity:{o}"><b>{who}</b><i>{wt}</i>, {yr}</p></div>'
    return t,m,V,st,on,vis,sc,painting,iris,disc,text,label,P,X
def film(l,U,contact):
    """11 στάσεις: άνοιγμα, θέση, 6 πίνακες (ο καθένας γίνεται μόνος του ίριδα με το κείμενο), κανόνες, συλλογή, φινάλε"""
    N=11;t,m,V,st,on,vis,sc,_,iris0,disc0,text0,label,P,X=kit(l,U,N)
    since=lambda a:V(st(lambda n:1 if n>=a else 0))
    def iris(i,a,fly=True):
        # έξω: φεύγει αμέσως όταν προχωράμε / κρύβεται αμέσως όταν γυρίζουμε. Μέσα: έρχεται με καθυστέρηση, αφού φανεί ο πίνακας
        o=V(st(lambda n:0 if n<a-2 else .004 if n<a else 1 if (not fly or n<=a+1) else 0));z=V(st(lambda n:2.9 if (fly and n>a) else 1));w=V(st(lambda n:34 if (fly and n>a) else 0))
        e=V(st(lambda n:1 if n>=a else .004));s=V(st(lambda n:1 if n>=a else 1.9));r=V(st(lambda n:0 if n>=a else -64))
        return f'<div class="io" style="opacity:{o};transform:rotate(calc({w}*1deg)) scale({z})">'+pic(U,f'{i}-i','i',f'opacity:{e};transform:rotate(calc({r}*1deg)) scale({s})').replace('<picture>','<picture class="br">')+'</div>'
    def disc(a): return f'<div class="ko" style="opacity:{on(a)}"><i class="k" style="transform:scale(calc({since(a)} * 1.05))"></i></div>'
    def text(a,ic,k,h,p):
        z=since(a);return f'<div class="t" style="opacity:{on(a)}"><div style="opacity:{z};transform:translateY(calc((1 - {z})*14px))">'+I[ic]+(f'<small>{t(k)}</small>' if k else '')+f'<h2>{t(h)}</h2>'+(f'<p>{t(p)}</p>' if p else '')+'</div></div>'
    # 0-1: μέσα στο μάτι του Van Gogh
    ho=on(0);z=since(1);e=V(st(lambda n:1 if n<=1 else 0))
    P.append(sc(1,0,1,f'<div class="vz" style="--z:{z}"><div class="va">'+pic(U,'436532-p','p','')+live(U,436532,V(st(lambda n:'block' if n==0 else 'none')),'')+pic(U,'436532-e','ve','')+'</div></div>'))
    X.append(sc(30,0,2,f'<div class="vz" style="--z:{z}"><div class="ko" style="opacity:{e}"><i class="k"></i></div><div class="io" style="opacity:{e};transform:rotate(calc((1 - {e})*34deg)) scale(calc(1 + (1 - {e})*1.9))">'+pic(U,'436532-i','i','').replace('<picture>','<picture class="br">')+'</div></div>'+text(1,'eye',None,('AI has seen almost every painting. It still takes an eye.','Το AI έχει δει σχεδόν όλους τους πίνακες. Θέλει όμως μάτι.'),OPEN[2][2])
      +f'<header class="h" style="opacity:{ho}"><div style="opacity:{ho}"><h1>AI Productions</h1><p class="lab"><b>Vincent van Gogh</b><i>Self-Portrait with a Straw Hat</i>, 1887</p></div></header>','late'))
    for j,(i,ic,k,a,p,who,wt,yr) in enumerate(W):
        n0=2+j;last=j==len(W)-1
        g=V(st(lambda n:0 if n<n0-2 else .004 if n<n0 else 1));zs=V(st(lambda n:1.3 if n<n0 else 1))
        if i==1: P.append(sc(2+j,n0-1,n0,f'<div class="gx" style="opacity:{g}">'+draw(U,since(n0),'',V(st(lambda n:'block' if n0<=n<=n0+1 else 'none')))+'</div>'))
        else: P.append(sc(2+j,n0-1,n0,f'<div class="gx" style="opacity:{g}">'+pic(U,f'{i}-p','p',f'transform:scale({zs})')+(live(U,i,V(st(lambda n:'block' if n0-1<=n<=n0+1 else 'none')),f'transform:scale({zs})') if str(i) in LIVE else '')+'</div>'))
        lo=since(n0)
        X.append(sc(29-j,n0-1,N-1 if last else n0+1,disc(n0)+iris(i,n0,not last)+text(n0,ic,k,a,p)+f'<div class="lb" style="opacity:{on(n0)}"><p class="lab" style="opacity:calc(1 - {lo})"><b>{t(who)}</b><i>{t(wt)}</i>, {t(yr)}</p></div>','au dr' if i==1 else 'au'))
    # 8: οι κανόνες αλλάζουν μόνοι τους (ξεκινούν από την αρχή κάθε φορά που ανοίγουν) · 9: η συλλογή · ίδια κόρη, αλλάζει το μάτι γύρω της
    r=8;c=9;shut=since(r);sw=lambda i,a:f'<div class="io" style="opacity:{since(a)}">'+pic(U,f'{i}-i','i','opacity:1').replace('<picture>','<picture class="br">')+'</div>'
    show=lambda a:V(st(lambda n:'flex' if n==a else 'none'))
    H8=f'<div class="t ru" style="opacity:{on(r)};display:{show(r)}">'+''.join(f'<div style="animation-delay:{4.5*q}s">{I[ic]}<small>{t(("House rules","Κανόνες της αίθουσας"))}</small><h2>{t(a)}</h2><p>{t(p)}</p></div>' for q,(_,ic,a,p) in enumerate(R))+'</div>'
    H9=f'<div class="t lg" style="opacity:{on(c)};display:{show(c)}"><div><small>{t(("In the collection","Στη συλλογή"))}</small><div class="ls">'+''.join(f'<img src="{U}{f}.svg" alt="{a}" style="width:{w}%;animation-delay:{1.8*q}s">' for q,(f,a,w) in enumerate(LG))+'</div></div></div>'
    X.append(sc(31,r-1,N-1,f'<i class="k" style="opacity:{shut};transform:scale(1.05)"></i>'+sw(435868,r)+sw(45434,c)+H8+H9,'ho'))
    z=N-1;q=on(z)
    fin=f'''<div class="fin" style="--z:{q}"><i class="lid a"></i><i class="lid b"></i><div class="fo"><div class="slw"><i class="slit"></i></div>
<div class="lk"><div class="mv"><svg class="ol" viewBox="0 0 293.8 436.5" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M146.900 292.800 293.500 436.500V0H.3V436.500z"/></svg><div class="mp"><img src="{U}k/436532.webp" alt=""><img src="{U}k/45434.webp" alt=""><img src="{U}k/436833.webp" alt=""></div></div><span class="wo" role="img" aria-label="BIOGRAPH"><img src="{U}k/strip.webp" alt=""></span></div>
<div class="fx"><h2>{t(("Now, let them look at you.","Τώρα, ας κοιτάξουν εσάς."))}</h2><a class="cta" style="visibility:{vis(z,z)}" href="{contact}"><span>{t(("Start a project","Ξεκινήστε ένα project"))}</span><span aria-hidden="true">{t(("Start a project","Ξεκινήστε ένα project"))}</span></a></div></div></div>'''
    X.append(sc(60,z-1,z,fin));H=P+X
    sn=''.join(f'<i class="s" style="top:{n*STEP}svh"></i>' for n in range(N))
    html=f'<section class="gzf" lang="{l}" style="height:calc({(N-1)*STEP}svh + 100lvh);--T:{(N-1)*STEP}svh">{sn}<div class="st gzV">{"".join(H)}</div></section>'
    return html,m.css(N,'gzV')

# έξι εικονίδια, μία γραφή: λεπτή γραμμή φωτός που σχεδιάζεται (viewBox 64)
IC=[(('Creative direction','Creative direction'),['M32 6A26 26 0 1 1 31.9 6','M42 22 36 36 22 42 28 28Z','M32 6V11M32 53V58M6 32H11M53 32H58']),
(('Website design','Σχεδιασμός websites'),['M10 12H54Q58 12 58 16V48Q58 52 54 52H10Q6 52 6 48V16Q6 12 10 12Z','M6 22H58','M35 32 51 38 44 40.5 41.5 47Z','M13 32H27M13 39H22']),
(('Visuals & film','Εικόνα & film'),['M32 6A26 26 0 1 1 31.9 6','M42.5 32.0 27.7 57.6M37.2 41.1 7.6 41.1M26.8 41.1 11.9 15.5M21.5 32.0 36.3 6.4M26.7 22.9 56.4 22.9M37.2 22.9 52.1 48.5']),
(('Logos & branding','Λογότυπα & branding'),['M32 40.700 46 54.400V13H18V54.400Z','M4 13H60M4 54.400H60M18 5V60M46 5V60']),
(('Words','Κείμενα'),['M32 6 45 32 37 46H27L19 32Z','M32 6V30','M32 30A3.500 3.500 0 1 1 31.900 30','M25 52H39','M14 59H50']),
(('AI search','Αναζήτηση με AI'),['M27 7A20 20 0 1 1 26.900 7','M41.500 41.500 58 58','M27 16Q28.500 25.500 38 27 28.500 28.500 27 38 25.500 28.500 16 27 25.500 25.500 27 16Z'])]
def lines(l,f,w,h):
    d=json.load(open(f'/root/w/art/light/{f}.png.json'));n=[len(x) for x in d];T=sum(n)**1.0;o='';a=0
    for q in d:
        k=len(q)/T;g=2 if len(q)>100 else 1;p=q[::g]+([q[-1]] if (len(q)-1)%g else []);D='M'+' '.join(f'{round(x*w)} {round(y*h)}' for x,y in p)
        o+=f'<path pathLength="1" d="{D}" style="transition-duration:{max(.28,k*2.4):.2f}s;transition-delay:{.35+a*1.5:.2f}s"/>';a+=k
    return f'<svg class="ln {f}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{o}</svg>'
def draw(U,z,al,d,b=1):
    """The Eye: το δωμάτιο ανάβει όσο η γραμμή ζωγραφίζεται από τη μία άκρη ως την άλλη, στο τέλος μένει η πραγματική εικόνα και ένα ήρεμο κύμα φωτός"""
    o=''
    for f,w,h in(('m',1080,1920),('d',2400,1350)):
        q=json.load(open(f'/root/w/art/light/{"k-eye" if b==1 else "y"}-{f}.png.json'));q=[(x*w,y*h) for x,y in q];D=f'M{q[0][0]:.0f} {q[0][1]:.0f}Q'+' '.join(f'{x:.0f} {y:.0f} {(x+u)/2:.0f} {(y+v)/2:.0f}' for (x,y),(u,v) in zip(q[2:-1:2],q[4::2]+[q[-1]]))
        o+=f'<svg class="p ln w{f}" viewBox="0 0 {w} {h}" preserveAspectRatio="xMidYMin slice" aria-hidden="true"><defs><path id="gzl{f}" pathLength="1" d="{D}"/></defs>'+''.join(f'<use href="#gzl{f}" class="{c}"/>' for c in('g5','g4','g3','g2l','g1','co','h7','h6','h5','h4','h3','h2','h1'))+'</svg>'
    return f'<div class="ey" style="--z:{z}">'+pic(U,f'{b}-r','p er','')+o+'<div class="li">'+pic(U,f'{b}-p','p','',al)+live(U,b,d,'',b==2)+'</div></div>'
def teaser(l,U,page):
    """τα 2 sections των Capabilities: ζωγραφική με φως. Το μάτι σβήνει, η ίδια γραμμή σχεδιάζει ένα website, μετά έξι εικονίδια στον ίδιο τοίχο"""
    N=3;t=lambda p:p[L[l]];m=M();V=m.var;a=V([1,0,0]);b=V([0,1,0]);c=V([0,0,1])
    pc=lambda n,k,alt='':f'<picture><source media="(min-width:768px)" srcset="{U}d/{n}.webp"><img class="p {k}" src="{U}m/{n}.webp" alt="{alt}" decoding="async"></picture>'
    tx=lambda z,h,p:f'<div class="h" style="opacity:{z}"><div style="opacity:{z}"><h2>{t(h)}</h2><p>{t(p)}</p></div></div>'
    J=json.load(open('/root/w/art/light/icons.json'));ic=''
    for j,((k,_),n) in enumerate(zip(IC,('direction','web','film','logo','words','search'))):
        p='';w=.35+.16*j
        for q in J[n]:
            r=q[::2]+[q[-1]];D=f'M{r[0][0]} {r[0][1]}Q'+' '.join(f'{x:.1f} {y:.1f} {(x+u)/2:.1f} {(y+v)/2:.1f}' for (x,y),(u,v) in zip(r[1:-1],r[2:]));T=max(.25,min(1.3,len(q)/70));p+=f'<path pathLength="1" d="{D}" style="transition-duration:{T:.2f}s;transition-delay:{w:.2f}s"/>';w+=T*.55
        ic+=f'<li><span><svg viewBox="0 0 118 118" aria-hidden="true">{p}</svg><img src="{U}k/ic-{n}.webp" alt="" style="transition-delay:{w+.35:.2f}s"></span><b>{t(k)}</b></li>'
    H=f'<div class="wb" style="opacity:{b};--z:{b}">'+lines(l,'wm',1080,1920)+lines(l,'wd',2000,1125)+pc('web','lit',t(('A website drawn with light','Ένα website ζωγραφισμένο με φως')))+'</div>'
    H+=f'<div class="ea" style="opacity:{a}">'+draw(U,'var(--en)',t(('An eye drawn with light','Ένα μάτι ζωγραφισμένο με φως')),V(['block','block','none']),2)+'</div>'
    H+=tx(a,('AI Productions',)*2,('Creative direction, website design, visuals & logos. AI opens the options, Studio Biograph directs.','Creative direction, σχεδιασμός websites, visuals & λογότυπα. Το AI ανοίγει δρόμους, το Studio Biograph έχει τη διεύθυνση.'))
    H+=tx(b,('A website starts with one line.','Ένα website ξεκινά με μία γραμμή.'),('AI can draw endless versions. Choosing the right one for your brand, and building it properly, is the work of the studio.','Το AI σχεδιάζει αμέτρητες εκδοχές. Ποια ταιριάζει στο brand σας και πώς θα χτιστεί σωστά, είναι δουλειά του studio.'))
    H+=f'<div class="six" style="opacity:{c};--z:{c}"><h2>{t(("Six crafts, one\u00a0direction.","Έξι τέχνες, μία\u00a0κατεύθυνση."))}</h2><ul>{ic}</ul><a class="cta" style="visibility:{V(["hidden","hidden","visible"])}" href="{page}"><span>{t(("Enter AI Productions","Δείτε το AI Productions"))}</span><span aria-hidden="true">{t(("Enter AI Productions","Δείτε το AI Productions"))}</span></a></div>'
    sn=''.join(f'<i class="s" style="top:{n*STEP}svh"></i>' for n in range(N))
    return f'<div id="how" class="gzw"><section class="gzf gzo" lang="{l}" aria-label="AI Productions" style="height:calc({(N-1)*STEP}svh + 100lvh)">{sn}<div class="st gzO">{H}</div></section></div>',m.css(N,'gzO').replace('animation','animation')
