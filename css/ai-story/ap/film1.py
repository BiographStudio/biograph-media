from lib import *
import os
F=Film()
def fr(n,a,b,c=''): F.add(f'<img class="f {c}" src="m/c/{n}.webp" alt="" decoding="sync" @@>',a,b)
def seq(L,y,step,last=0):
    # L: ονόματα καρέ, step: svh ανά καρέ (αριθμός ή συνάρτηση)
    for j,n in enumerate(L):
        d=step(n) if callable(step) else step
        nx=(step(L[j+1]) if callable(step) else step) if j<len(L)-1 else last
        fr(n,y,y+d+nx);y+=d
    return y+last
ex=lambda p,r:[f'{p}{i:03d}' for i in r if os.path.exists(f'm/c/{p}{i:03d}.webp')]
# 1. πέφτει αργά
A=ex('a',range(1,120,2));D=ex('d',range(0,206))
if len(D)<206: D=[n for n in D if int(n[1:])%2==0]
F.add('<header class="hero c" @@><h1>AI Productions</h1></header>',0,24)
F.add(txt(None,None,('AI can make almost anything.','Το AI φτιάχνει σχεδόν τα πάντα.')),22,58)
y=seq(A,0,lambda n:4.6 if int(n[1:])<60 else 3.4) if A else 90
F.add(txt(None,None,('Without an idea, it falls flat.','Χωρίς ιδέα, πέφτει κάτω.'),None,'up'),y-14,y+52)
# 2. χορεύει, σε κάθε πέρασμα βάφεται
HO=[35,64,93,122,151,180];Y={}
def st(n):
    i=int(n[1:]);k=1 if len(D)==206 else 2
    if i<8: return 5.*k
    d=min(abs(i-h) for h in HO);return (5.4 if d<=6 else 1.9)*k
yy=y
for n in D: Y[int(n[1:])]=yy;yy+=st(n)
near=lambda i:Y[min(Y,key=lambda k:abs(k-i))]
TX=[('tag',('Research','Έρευνα'),('First, read the label.','Πρώτα, η ετικέτα.'),('The market, the reviews, the competitors. Read in full before the first sketch.','Αγορά, κριτικές, ανταγωνισμός. Διαβάζονται ολόκληρα πριν από το πρώτο σχέδιο.')),
('scissors',('Directions','Κατευθύνσεις'),('Cut many. Keep one.','Κόβονται πολλές. Μένει μία.'),('More visual routes early on, while it is still easy to change course.','Περισσότεροι οπτικοί δρόμοι από νωρίς, όσο η αλλαγή πορείας είναι ακόμα εύκολη.')),
('tape',('Image & film','Εικόνα & film'),('One shoot, made to measure.','Μία φωτογράφιση, στα μέτρα σου.'),('Real material goes further: new formats, cleaner frames, stills that move.','Το πραγματικό υλικό πάει πιο μακριά: νέα κάδρα, καθαρές εικόνες, φωτογραφίες που κινούνται.')),
('needle',('Words','Κείμενα'),('No loose threads.','Ούτε κλωστή να περισσεύει.'),('The tone is tested in two languages. The final line is always written by a person.','Ο τόνος δοκιμάζεται σε δύο γλώσσες. Την τελική φράση τη γράφει πάντα άνθρωπος.')),
('hanger',('Websites','Websites'),('Try it on early.','Το προβάρεις από νωρίς.'),('A working prototype on your phone. You decide by touching it.','Ένα πρωτότυπο που λειτουργεί στο κινητό σου. Αποφασίζεις αγγίζοντάς το.')),
('button',('AI search','Αναζήτηση με AI'),('Your name, sewn in.','Το όνομά σου, ραμμένο μέσα.'),('Pages built so that Google and AI assistants can read them. No promised rankings.','Σελίδες δομημένες ώστε να τις διαβάζουν η Google και οι βοηθοί AI. Χωρίς υποσχέσεις κατάταξης.'))]
for h,(ic,k,a,b) in zip(HO,TX):
    if Y and max(Y)>h: F.add(txt(ic,k,a,b,'dn' if h in(35,93,151) else 'hh'),near(h-(9 if h in(35,93,151) else 6)),near(h+9))
y=seq(D,y,st)
# 3. κάθεται στην καρέκλα
F.add(txt(None,None,('Give it an idea and it takes shape.','Με μια ιδέα από κάτω, παίρνει μορφή.'),None,'tp'),y+26,y+104)
y=seq(ex('l',range(8,90)),y,3.1,20)
# 4. χωρίς scroll: το κείμενο αλλάζει και τα χρώματα περνούν μόνα τους
FAB=['red','gold','blue','chrome','velvet','copper','clay','latex'];n=len(FAB)
F.add('<div class="fab" @@><img class="b" src="m/c/f-silk.webp" alt="">'+''.join(f'<img src="m/c/f-{m}.webp" alt="" style="animation-delay:{-1.5*(n-j):.1f}s">' for j,m in enumerate(FAB))+'<img class="cv" src="m/c/f-silk.webp" alt=""><div class="o1"><h2>'+T('One idea.','Μία ιδέα.')+'</h2></div><div class="o2"><h2>'+T('Endless ways to dress it.','Άπειροι τρόποι να ντυθεί.')+'</h2><p>'+T('One of them is yours. AI opens the options, the studio chooses.','Ένας είναι ο δικός σου. Το AI ανοίγει δρόμους, το studio διαλέγει.')+'</p></div></div>',y-20,y+120)
y+=112
if os.path.exists('apollo1.py'): exec(open('apollo1.py').read())
# 5. ετικέτα φροντίδας
C=dict(tub='<path d="M5 14l5 25h28l5-25M5 17c6 5 8-3 13 0s7 4 12 0 7 3 13 0"/>',hand='<path d="M5 14l5 25h28l5-25M16 27c5-8 9-16 11-15 2 1-2 7-2 9h9c3 0 2 4 0 6l-5 6H18"/>',tri='<path d="M24 8 42 40H6zM12 12l24 26M36 12 12 38"/>',iron='<path d="M6 36h36L38 20H20C12 20 7 28 6 36zM18 20c0-6 3-8 7-8h11M22 29v.1M28 29v.1M34 29v.1"/>',sq='<path d="M8 8h32v32H8zM24 12a12 12 0 1 1 0 24 12 12 0 0 1 0-24M24 24v.1"/>')
R=[('tub',('Cut to the idea.','Κόβεται στα μέτρα της ιδέας.'),('No tool opens before the brief is agreed.','Κανένα εργαλείο δεν ανοίγει πριν συμφωνηθεί το brief.')),
('hand',('Handle the real with care.','Τα αληθινά με προσοχή.'),('Your rooms, dishes, products and people are shown as they are.','Οι χώροι, τα πιάτα, τα προϊόντα και οι άνθρωποί σου δείχνονται όπως είναι.')),
('tri',('Do not share.','Δεν δανείζεται.'),('Confidential material never goes into public tools.','Εμπιστευτικό υλικό δεν μπαίνει ποτέ σε δημόσια εργαλεία.')),
('iron',('Press out every crease.','Σιδερώνεται μέχρι την τελευταία ζάρα.'),('Facts, licences, type. Refined by hand until nothing looks generated.','Στοιχεία, άδειες, τυπογραφία. Δουλεύεται στο χέρι μέχρι τίποτα να μη δείχνει έτοιμο.')),
('sq',('It says so on the label.','Το γράφει η ετικέτα.'),('You are told where AI was used. The studio answers for all of it.','Σου λέμε πού χρησιμοποιήθηκε AI. Για όλα απαντά το studio.'))]
F.add('<div class="sat" @@><video src="m/silk.mp4" poster="m/silk.jpg" autoplay muted loop playsinline preload="auto"></video></div>',y-14,y+376)
for j,(c,h,p) in enumerate(R):
    F.add('<div class="t" @@>'+IC(C[c])+f'<small>{T("Care label","Ετικέτα φροντίδας")}</small><h2>{T(*h)}</h2><p>{T(*p)}</p></div>',y+j*58,y+j*58+56)
y+=5*58+6
LG=[('zahara2','Zahara',62),('coffee-science','Coffee Science',62),('nikol-pilates','Nikol Pilates',46),('food-style-2','Food & Style',62),('titan-office','Titan Office',42),('aether-development','Aether Development',30)]
F.add('<div class="t lg" @@><small>'+T('Dressed by Studio Biograph','Τα έντυσε το Studio Biograph')+'</small><div class="ls">'+''.join(f'<img src="m/{f}.svg" alt="{a}" style="width:{w}%;animation-delay:{-1.8*(6-j)}s">' for j,(f,a,w) in enumerate(LG))+'</div></div>',y,y+72);y+=80
# 6. αποκάλυψη
F.add(txt(None,None,('Fabrics change. The idea stays.','Τα υφάσματα αλλάζουν. Η ιδέα μένει.'),None,'tt'),y,y+62)
y=seq(ex('r',range(12,133)),y,2.9,0);fr('r132',y-4,y+2000)
F.add(f'<div class="t fin wmk" @@><b class="wm">BIOGRAPH</b><a class="cta" href="https://www.studiobiograph.com/contact">{T("Start a project","Ξεκίνα ένα project")}</a></div>',y-14,y+1000)
F.y=y+70
html=F.out('s1','cloth')
