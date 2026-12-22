from lib import *
F=Film();X='webp'
def fr(n,a,b,c=''): F.add(f'<picture><source media="(min-width:768px)" srcset="m/fd/{n}.{X}"><img class="f {c}" src="m/fm/{n}.{X}" alt="" decoding="sync" @@></picture>',a,b)
def iris(i,a,b,c=''): F.add(f'<picture><source media="(min-width:768px)" srcset="m/fd/{i}-i.{X}"><img class="ir {c}" src="m/fm/{i}-i.{X}" alt="" @@></picture>',a,b,extra=(a,b))
lab=lambda n,w,y,a,b,c='':F.add(f'<div class="lab {c}" @@><b>{n}</b><i>{w}</i>, {y}</div>',a,b)
# 1. μέσα στο μάτι
S=3.1;HOLD=26;n=27
for k in range(n):
    a=0 if k==0 else HOLD+k*S
    b=HOLD+(k+2)*S if k<n-1 else HOLD+n*S+42
    fr(f'z-{k:02d}',a-(.2 if k else 0),b)
F.add(f'<header class="hero" @@><h1>AI Productions</h1><div class="lab in"><b>Vincent van Gogh</b><i>Self-Portrait with a Straw Hat</i>, 1887</div></header>',0,HOLD+8*S)
y=HOLD+n*S
run=[436524,438821,436535,435809,437980]
cyc='<div class="cyc" @@>'+''.join(f'<picture><source media="(min-width:768px)" srcset="m/fd/{i}-i.{X}"><img src="m/fm/{i}-i.{X}" alt="" style="animation-delay:{-2*(len(run)-j)}s"></picture>' for j,i in enumerate(run))+'</div>'
F.add(cyc,y+30,y+250)
F.add('<i class="dk" @@></i>',y+92,y+178)
F.add(txt('eye',None,('AI has seen almost every painting.','Το AI έχει δει σχεδόν όλους τους πίνακες.')),y+4,y+88)
F.add(txt(None,None,('It has never stood in front of one.','Δεν έχει σταθεί μπροστά σε κανέναν.')),y+94,y+172)
F.add(txt(None,None,('That takes an eye.','Θέλει μάτι.'),('At Studio Biograph AI opens the options. Direction, taste and the final decision stay with the studio.','Στο Studio Biograph το AI ανοίγει δρόμους. Η κατεύθυνση, το γούστο και η τελική απόφαση μένουν στο studio.'),'big'),y+176,y+250)
y+=240
W=[(435809,'wheat',('Research','Έρευνα'),('First, the harvest.','Πρώτα ο θερισμός.'),('The market, the reviews, the competitors. Read in full before the first sketch, checked at the source.','Αγορά, κριτικές, ανταγωνισμός. Διαβάζονται πριν από το πρώτο σχέδιο και ελέγχονται στην πηγή.'),'Pieter Bruegel the Elder','The Harvesters','1565'),
(435868,'cards',('Directions','Κατευθύνσεις'),('See every hand. Play one.','Όλα τα χαρτιά στο τραπέζι. Παίζεται ένα.'),('More visual routes early on, while it is still easy to change course.','Περισσότεροι οπτικοί δρόμοι από νωρίς, όσο η αλλαγή πορείας είναι ακόμα εύκολη.'),'Paul Cézanne','The Card Players','1890–92'),
(437881,'window',('Image & film','Εικόνα & film'),('It was always about the light.','Πάντα ήταν θέμα φωτός.'),('One real shoot goes further: new formats, cleaner frames, stills that move.','Μία πραγματική φωτογράφιση πάει πιο μακριά: νέα κάδρα, καθαρές εικόνες, φωτογραφίες που κινούνται.'),'Johannes Vermeer','Young Woman with a Water Pitcher','ca. 1662'),
(435844,'fork',('Words','Κείμενα'),('Tuned before anyone listens.','Κουρδισμένα πριν ακουστούν.'),('The tone is tested in two languages. The final line is always written by a person.','Ο τόνος δοκιμάζεται σε δύο γλώσσες. Την τελική φράση τη γράφει πάντα άνθρωπος.'),'Caravaggio','The Musicians','1597'),
(45434,'wave',('Websites','Websites'),('Moves like water. Stands like Fuji.','Κυλά σαν νερό. Στέκεται σαν το Φούτζι.'),('A working prototype on your phone early on. You decide by touching it.','Ένα πρωτότυπο που λειτουργεί στο κινητό σου από νωρίς. Αποφασίζεις αγγίζοντάς το.'),'Katsushika Hokusai','Under the Wave off Kanagawa','ca. 1830–32'),
(436819,'face',('AI search','Αναζήτηση με AI'),('The face they remember.','Το πρόσωπο που θυμούνται.'),('Pages built so that Google and AI assistants can read them. No promised rankings.','Σελίδες δομημένες ώστε να τις διαβάζουν η Google και οι βοηθοί AI. Χωρίς υποσχέσεις κατάταξης.'),'Gustav Klimt','Mäda Primavesi','1912–13')]
K=3.0
for i,ic,k,h,p,who,wt,yr in W:
    iris(i,y-14,y+4,'in')
    fr(f'{i}-8',y,y+K*2)
    for j in range(7,0,-1): a=y+(8-j)*K;fr(f'{i}-{j}',a,a+2*K)
    y+=8*K;HO=30;fr(f'{i}-0',y,y+HO+2*K);lab(who,wt,yr,y-1,y+HO)
    y+=HO
    for j in range(1,9): a=y+(j-1)*K;fr(f'{i}-{j}',a,a+2*K if j<8 else a+2*K)
    y+=8*K;iris(i,y,y+86,'rot')
    F.add(txt(ic,k,h,p),y+1,y+66);y+=78
F.add(cyc,y-10,y+470)
R=[('door',('The idea enters first.','Η ιδέα μπαίνει πρώτη.'),('No tool opens before the brief is agreed.','Κανένα εργαλείο δεν ανοίγει πριν συμφωνηθεί το brief.')),
('rope',('Please do not touch what is real.','Μην αγγίζετε το αληθινό.'),('Your rooms, dishes, products and people are shown as they are.','Οι χώροι, τα πιάτα, τα προϊόντα και οι άνθρωποί σου δείχνονται όπως είναι.')),
('label',('Nothing leaves the room.','Τίποτα δεν βγαίνει από την αίθουσα.'),('Confidential material never goes into public tools.','Εμπιστευτικό υλικό δεν μπαίνει ποτέ σε δημόσια εργαλεία.')),
('loupe',('Every piece is inspected.','Κάθε έργο περνά από έλεγχο.'),('Facts, licences, type. Refined by hand until nothing looks generated.','Στοιχεία, άδειες, τυπογραφία. Δουλεύεται στο χέρι μέχρι τίποτα να μη δείχνει έτοιμο.')),
('label',('The label always says so.','Η ταμπέλα το γράφει πάντα.'),('You are told where AI was used. The studio answers for all of it.','Σου λέμε πού χρησιμοποιήθηκε AI. Για όλα απαντά το studio.'))]
F.add('<i class="dk half" @@></i>',y-6,y+300)
for j,(ic,h,p) in enumerate(R): F.add(txt(ic,('House rules','Κανόνες της αίθουσας'),h,p),y+j*58,y+j*58+56)
y+=5*58+6
LG=[('zahara2','Zahara',62),('coffee-science','Coffee Science',62),('nikol-pilates','Nikol Pilates',46),('food-style-2','Food & Style',62),('titan-office','Titan Office',42),('aether-development','Aether Development',30)]
logos='<div class="t lg" @@><small>'+T('In the collection','Στη συλλογή')+'</small><div class="ls">'+''.join(f'<img src="m/{f}.svg" alt="{a}" style="width:{w}%;animation-delay:{-1.8*(6-j)}s">' for j,(f,a,w) in enumerate(LG))+'</div></div>'
F.add(logos,y,y+72);y+=78
F.add('<i class="dk end" @@></i>',y+20,y+90)
F.add(f'<div class="t fin" @@><i class="mk"></i><b class="wm">BIOGRAPH</b><p class="un"><b>{T("Untitled (your brand)","Άτιτλο (το brand σου)")}</b>{T("This one is not finished yet.","Αυτό δεν έχει τελειώσει ακόμα.")}</p><a class="cta" href="https://www.studiobiograph.com/contact">{T("Start a project","Ξεκίνα ένα project")}</a></div>',y+8,y+1000)
F.y=y+96
html=F.out('s2','eye')
