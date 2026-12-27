# Prosopon project page · φτιάχνει το index.html (μόνο HTML + CSS, 1 μικρό script για τη γλώσσα)
from fontTools.ttLib import TTFont
from fontTools.ttLib.removeOverlaps import removeOverlaps
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
import os,sys
sys.path.insert(0,'/tmp/lg');import veil
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
f=instantiateVariableFont(TTFont(R+'/f/InterTight-latin.woff2'),{'wght':500});removeOverlaps(f);gs=f.getGlyphSet();cm=f.getBestCmap();U=f['head'].unitsPerEm
def path(lines,ls=-.045,lh=.86):
    d='';X=[1e9,-1e9];Y=[1e9,-1e9]
    for r,t in enumerate(lines):
        x=0
        for ch in t:
            g=cm[ord(ch)];p=SVGPathPen(gs,ntos=lambda v:str(round(v)));T=(1,0,0,-1,x,r*lh*U);gs[g].draw(TransformPen(p,T));d+=p.getCommands()
            b=BoundsPen(gs);gs[g].draw(TransformPen(b,T))
            if b.bounds:X=[min(X[0],b.bounds[0]),max(X[1],b.bounds[2])];Y=[min(Y[0],b.bounds[1]),max(Y[1],b.bounds[3])]
            x+=gs[g].width+ls*U
    return d,X[0],Y[0],X[1]-X[0],Y[1]-Y[0]
def ko(lines,cls,label):
    d,x,y,w,h=path(lines);B=60000
    return f'<svg class="{cls}" viewBox="{x:.0f} {y:.0f} {w:.0f} {h:.0f}" role="img" aria-label="{label}" style="aspect-ratio:{w/h:.4f}"><path fill="#0B0B0B" fill-rule="nonzero" d="M{-B} {-B}V{B}H{B}V{-B}Z{d}"/></svg>',w/h,(w,h)
def nz(d):return d
KO,ar,_=ko(['Prosopon'],'kos','Prosopon')
KN,arn,_=ko(['The Crete','Collection'],'kns','The Crete Collection')
def t(en,el):return f'<span class="en">{en}</span><span class="el" lang="el">{el}</span>'
FACES=[('The Witness','Ο μάρτυρας','Says nothing. Misses nothing.','Δεν λέει τίποτα. Δεν του ξεφεύγει τίποτα.',.34),
('The Stranger','Ο άγνωστος','Familiar, from a place you have never been.','Γνώριμος, από μέρος που δεν έχεις πάει.',.58),
('The Guest','Η καλεσμένη','Arrives late. Leaves last.','Έρχεται αργά. Φεύγει τελευταία.',.51),
('The Patron','Η προστάτιδα','Wore it first, and still does.','Το φόρεσε πρώτη και το φοράει ακόμα.',.50),
('The Muse','Η μούσα','Tired of waiting to be painted.','Βαρέθηκε να περιμένει να τη ζωγραφίσουν.',.47),
('The Heir','Η κληρονόμος','Inherited the house. Moved the walls.','Κληρονόμησε τον οίκο. Μετακίνησε τους τοίχους.',.33),
('The Oracle','Ο μάντης','Sees better this way.','Έτσι βλέπει καλύτερα.',.42),
('The Rebel','Η ανυπότακτη','Learned the pattern, then cut it.','Έμαθε το πατρόν και μετά το έκοψε.',.47)]
EY=[(1, 1.111, -10.1), (4, 1.25, 1.9), (3, 2.0, -12.4), (2, 1, 2.9), (5, 1.304, -22.9), (8, 1, -1.1), (6, 1.304, -17.2), (7, 1.667, -15.5)]  # εικόνα, zoom και κλίση ώστε τα μάτια να πέφτουν στην ίδια ευθεία
MK=[('silk','Silk','Μετάξι','It lets the light in and keeps the name out.','Αφήνει το φως να περάσει και κρατά έξω το όνομα.'),
('breath','Breath','Ανάσα','One warm breath, and the face is gone.','Μια ζεστή ανάσα και το πρόσωπο χάνεται.'),
('veil','Veil','Πέπλο','Everyone sees the face. Nobody is sure.','Όλοι βλέπουν το πρόσωπο. Κανείς δεν είναι σίγουρος.'),
('glass','Glass','Γυαλί','Close enough to touch. Never close enough to see.','Τόσο κοντά που το αγγίζεις. Ποτέ τόσο που να το δεις.')]
REELS=[('18:20','The walk','Η βόλτα','Before the show, on the roof. The first look tests its own shadow.','Πριν από το σόου, στην ταράτσα. Το πρώτο look δοκιμάζει τη σκιά του.'),
('21:00','The show','Το σόου','One hat, one yellow suit, no music for the first minute.','Ένα καπέλο, ένα κίτρινο κοστούμι, κανένας ήχος στο πρώτο λεπτό.'),
('00:15','The way home','Ο γυρισμός','One light left on behind her. It is enough.','Ένα φως έμεινε αναμμένο πίσω της. Φτάνει.')]
def vid(n,cls='',m=None):
    s=(f'<source media="(max-width:767px)" src="m/{m}.mp4" type="video/mp4">' if m else '')+f'<source src="m/{n}.mp4" type="video/mp4">'
    return f'<video class="{cls}" autoplay muted loop playsinline preload="auto" poster="m/{n}.jpg">{s}</video>'
def cta(h,en,el,x=''):
    a=t(en,el);return f'<a class="cta" href="{h}"{x}><span>{a}</span><span aria-hidden="true">{a}</span></a>'
def head(en,el,pe,pl,cls=''):return f'<div class="hd {cls}"><h2>{t(en,el)}</h2>'+(f'<p>{t(pe,pl)}</p>' if pe else '')+'</div>'
fr=[]
for k,alt,v in [(1,'Prosopon homepage','s1'),(2,'Collection index, seven looks',''),(7,'Eyewear, Shield','s7'),(3,'Look page, Armour',''),(4,'Chapter two, The mask',''),(8,'The show at 18:20','s8'),(5,'Choose the mask','s5'),(6,'Private tailoring','')]:
    fr.append(f'<div class="frame">{vid(v) if v else ""}<img src="m/web-{k}.webp" alt="{alt}" loading="eager"></div>')
faces=''.join(f'<label class="p" for="c{i+1}" style="--i:{i};--z:{EY[i][1]};--a:{EY[i][2]}deg{";--t:4.6%" if i==3 else ""}"><span class="cl"><img src="m/eye-{EY[i][0]}.webp" alt="{a}"></span><i class="dm"></i><span class="cp"><b>{t(a,b)}</b><span>{t(c,d)}</span></span></label>' for i,(a,b,c,d,e) in enumerate(FACES))
rad=lambda n,k,labels,chk=0:''.join(f'<input type="radio" name="{n}" id="{k}{i+1}" class="rd" aria-label="{l}"{" checked" if chk==i+1 else ""}>' for i,l in enumerate(labels))
films=''.join(f'<div class="mf">{vid("mk-"+k,"",f"mk-{k}-m")}</div>' if k!='silk' else '<div class="mf sk">'+''.join(f'<picture class="s{q}"><source media="(max-width:767px) and (orientation:portrait)" srcset="m/silk-{q}-p.webp"><img src="m/silk-{q}.webp" alt="Silk"></picture>' for q in 'ba')+'</div>' for k,*_ in MK)
mname=''.join(f'<div class="mn"><b>{t(a,b)}</b><p>{t(c,d)}</p></div>' for _,a,b,c,d in MK)
mlab=''.join(f'<label for="m{i+1}"><span>{t(a,b)}</span><span aria-hidden="true">{t(a,b)}</span></label>' for i,(_,a,b,_c,_d) in enumerate(MK))
LK=[('Armour','Armour','Look five. Made to be seen from across a street, and then from very close.','Το πέμπτο look. Φτιαγμένο για να φαίνεται από την άλλη άκρη του δρόμου, και μετά από πολύ κοντά.'),
('The shoulder','Ο ώμος','Four layers held open, like a book stopped mid-page.','Τέσσερις στρώσεις ανοιχτές, σαν βιβλίο που σταμάτησε στη μέση της σελίδας.'),
('The cloth','Το ύφασμα','Metal lamé pressed into ribs. It bends like fabric and answers light like steel.','Μεταλλικό λαμέ με ανάγλυφες ραβδώσεις. Λυγίζει σαν ύφασμα και απαντά στο φως σαν ατσάλι.'),
('The hem','Το τελείωμα','Every edge is bound in white, so the shape stays drawn even in the dark.','Κάθε άκρη δεμένη με λευκό, για να μένει το σχήμα ζωγραφισμένο και στο σκοτάδι.')]
look=''.join(f'<div class="lc l{i+1}"><h3>{t(a,b)}</h3><p>{t(c,d)}</p></div>' for i,(a,b,c,d) in enumerate(LK))
HS=[('scarf','The scarf','Το μαντίλι','One red disc on ivory silk. It falls exactly where the face would be.','Ένας κόκκινος δίσκος σε ιβουάρ μετάξι. Πέφτει ακριβώς εκεί που θα ήταν το πρόσωπο.'),
('box','The box','Το κουτί','Three boxes, one red. Recognised before it is read.','Τρία κουτιά, ένα κόκκινο. Το αναγνωρίζεις πριν το διαβάσεις.'),
('bag','The bag','Η τσάντα','Half black leather, half red lacquer. The handle is the open O.','Μισή μαύρο δέρμα, μισή κόκκινη λάκα. Η λαβή είναι το ανοιχτό Ο.'),
('shield','The Shield','Το Shield','One red lens, no frame. Two steel Os hold it in place.','Ένας κόκκινος φακός, χωρίς σκελετό. Τον κρατούν δύο ατσάλινα Ο.'),
('button','The buttons','Τα κουμπιά','Open, covered, in between. Three buttons close one coat.','Ανοιχτό, καλυμμένο, ανάμεσα. Τρία κουμπιά κλείνουν ένα παλτό.')]
house=''.join(f'<article><img src="m/house-{k}.webp" alt="{a}"><h3>{t(a,b)}</h3><p>{t(c,d)}</p></article>' for k,a,b,c,d in HS)
os_=''.join(f'<div class="oo o{i}">{vid(f"o{i}")}<i class="ring"></i></div>' for i in(1,2,3))
gly=lambda k:f'<svg class="g{k}" viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="49.3" fill="none" stroke="currentColor" stroke-width="1.4"/>'+{1:'<circle cx="50" cy="50" r="36" fill="none" stroke="currentColor" stroke-width="1.4"/>',2:'<circle cx="50" cy="50" r="36" fill="currentColor"/>',3:'<g><circle cx="50" cy="50" r="35.3" fill="none" stroke="currentColor" stroke-width="1.4"/><path d="M50 14a36 36 0 0 1 0 72z" fill="currentColor"/></g>'}[k]+'</svg>'
SG=[('The face','Πρόσωπο','Open','Ανοιχτό'),('The mask','Μάσκα','Covered','Καλυμμένο'),('The character','Χαρακτήρας','In between','Ανάμεσα')]
key='<div class="kp"><span class="kl"><b>%s</b><b>%s</b></span><span>%s</span><span class="kr"><b>%s</b><b>%s</b></span></div>'%((t('The face','Το πρόσωπο'),)*2+(t('The character','Ο χαρακτήρας'),)+(t('The mask','Η μάσκα'),)*2)
reels=''.join(f'<article><div class="rl">{vid(f"reel-{i+1}") if i!=1 else '<img src="m/show.webp" alt="The show">'}</div><div class="tm">{h}</div><div class="rt"><h3>{t(a,b)}</h3><p>{t(c,d)}</p></div></article>' for i,(h,a,b,c,d) in enumerate(REELS))
css=open(R+'/src/page.css').read().replace('__AR__',f'{ar:.4f}').replace('__ARN__',f'{arn:.4f}').replace('__EMN__',f'{_[0]/U:.4f}')
sel=''.join(f'#c{k}:checked~.cast .p:nth-of-type(n+{k+1})'+'{--o:1}' for k in range(1,8))+''.join(f'#c{k}:checked~.cast .p:nth-of-type({k})'+'{--n:1;cursor:default}#c%d:checked~.cast .p:nth-of-type(%d) .dm{opacity:0}#c%d:checked~.cast .p:nth-of-type(%d) .cp{opacity:1;transition-delay:.45s}'%(k,k,k,k) for k in range(1,9))
sel+=''.join(f'#m{k}:checked~.stage .mf:nth-child({k}),#m{k}:checked~.ui .mn:nth-child({k})'+'{opacity:1;transform:none}'+f'#m{k}:checked~.ui label:nth-child({k})>span:first-child'+'{opacity:0}'+f'#m{k}:checked~.ui label:nth-child({k})>span[aria-hidden]'+'{opacity:1}' for k in range(1,5))
html=f'''<!DOCTYPE html>
<html lang="en" data-l="en"><head><meta charset="utf-8"><title>Prosopon</title>
<meta name="claude:search" content="A self-initiated case study by Studio Biograph: Prosopon, a fashion house. It opens on film inside large letters, then shows the brief, eight website screens, a wordmark whose three Os open on film, eight black and white portraits that open on click, a full screen mask chapter with four films to choose from, three reels, a close reading of one look, packaging, three giant city screens and the next project. English and Greek.">
<meta name="viewport" content="width=device-width,initial-scale=1"><style>
{open(R+'/f/fonts.css').read().replace('url(','url(f/')}
{css}
{sel}
</style></head><body>
<input type="checkbox" id="mn" class="rd" aria-label="Menu"><header class="top"><a class="wm" href="https://www.studiobiograph.com/" target="_blank" rel="noopener">BIOGRAPH</a><label class="bu" for="mn" aria-label="Menu"><i></i><i></i></label></header>
<nav class="menu"><ol>{''.join(f'<li style="--n:{i}"><a href="https://www.studiobiograph.com/{h}" target="_blank" rel="noopener"><small>0{i+1}</small>{n}</a></li>' for i,(n,h) in enumerate([("Work","work"),("About","about"),("Capabilities","capabilities"),("AI Productions","ai-productions"),("Contact","contact")]))}</ol>
<dl><dt>Phone</dt><dd><a href="tel:+306936678106">+30 693 6678106</a></dd><dt>Email</dt><dd><a href="mailto:info@studiobiograph.com">info@studiobiograph.com</a></dd><dt>Lang</dt><dd class="lgs"><button type="button" data-g="el">Ελληνικά</button><button type="button" data-g="en">English</button></dd></dl></nav>
<main>
<section id="hero"><div class="pin">{vid('hero','hv','hero-m')}<i class="sh"></i><i class="li"></i>
<div class="ko">{KO}</div>
<div class="ht"><h1>Prosopon</h1><p>{t('Face. Mask. Character.','Πρόσωπο. Μάσκα. Χαρακτήρας.')}</p></div>
<div class="hb"><dl><dt>{t('Field','Κλάδος')}</dt><dd>{t('Fashion','Fashion')}</dd><dt>{t('Scope','Έργο')}</dt><dd><span class="sc">Web Design ·</span> <span class="sc">UX/UI ·</span> <span class="sc">Creative Direction ·</span> <span class="sc">AI Production ·</span> <span class="sc">Brand Identity</span></dd></dl>
<div class="act">{cta('#film','View the case study','Δείτε το case study')}<small>{t('Case study. Self-initiated, 2026.','Case study. Αυτοτελές έργο, 2026.')}</small></div><a class="nima" href="#brief">{t('Scroll','Κύλιση')}</a></div></div></section>
<section id="brief"><span class="lab">{t('The brief','Το brief')}</span>
<p class="lead">{t('In ancient Greek one word named the face, the mask and the character. Prosopon is a fashion house built entirely on that word. Studio Biograph created the name, the identity, the creative direction, the packaging and the complete website.','Στα αρχαία ελληνικά μία λέξη σήμαινε το πρόσωπο, τη μάσκα και τον χαρακτήρα. Το Prosopon είναι ένας οίκος μόδας χτισμένος ολόκληρος πάνω σε αυτή τη λέξη. Το Studio Biograph δημιούργησε το όνομα, την ταυτότητα, το creative direction, τις συσκευασίες και ολόκληρο το website.')}</p>
<dl class="meta"><div><dt>Case study</dt><dd>Prosopon</dd></div><div><dt>{t('Sector','Κλάδος')}</dt><dd>{t('Luxury fashion','Πολυτελής μόδα')}</dd></div><div><dt>{t('Commission','Ανάθεση')}</dt><dd>{t('Self-initiated','Αυτοτελές έργο')}</dd></div><div><dt>{t('Year','Έτος')}</dt><dd>2026</dd></div></dl>
<div class="words"><div><h3>{t('Goal','Στόχος')}</h3><p>{t('Give a new house the presence of an old one. A website where the image speaks first, every look can be read up close, and a private tailoring hour is booked without leaving the story.','Ένας νέος οίκος με το κύρος ενός παλιού. Ένα website όπου πρώτα μιλά η εικόνα, κάθε look φαίνεται από κοντά και το ιδιωτικό ραντεβού για tailoring κλείνεται χωρίς να βγεις από την ιστορία.')}</p></div>
<div><h3>{t('Challenge','Πρόκληση')}</h3><p>{t('Luxury fashion online often follows one script: a film, a grid, a basket. This house had to be remembered after one visit, on a phone, with very few words.','Η πολυτελής μόδα στο διαδίκτυο ακολουθεί συχνά το ίδιο σενάριο: ένα φιλμ, ένα grid, ένα καλάθι. Αυτός ο οίκος έπρεπε να μένει στη μνήμη από την πρώτη επίσκεψη, στο κινητό, με ελάχιστα λόγια.')}</p></div>
<div><h3>{t('Approach','Προσέγγιση')}</h3><p>{t('Three chapters from one word. The face is a portrait. The mask is silk, a breath, a veil, a pane of glass. The character is followed out into the night. Black, white and a single red hold them together, and the three Os of the logo become the navigation.','Τρία κεφάλαια από μία λέξη. Το πρόσωπο είναι πορτρέτο. Η μάσκα γίνεται μετάξι, ανάσα, πέπλο, γυαλί. Τον χαρακτήρα τον ακολουθούμε έξω, στη νύχτα. Τα ενώνουν το μαύρο, το λευκό και ένα μόνο κόκκινο, ενώ τα τρία Ο του λογοτύπου γίνονται η πλοήγηση.')}</p></div></div></section>
<section id="film"><i class="ln"></i><div class="pin">{head('The website','Το website','You enter through a face and end in a private tailoring room.','Μπαίνεις από ένα πρόσωπο και καταλήγεις σε ένα ιδιωτικό ραντεβού με τον ράφτη.')}<div class="row">{''.join(fr)}</div></div></section>
<section id="sign">{head('The sign','Το σήμα','Three Os, three states of a face: open, covered and somewhere in between. Studio Biograph set them inside the name, then drew a veil across it, so something always stays hidden.','Τρία Ο, τρεις καταστάσεις ενός προσώπου: ανοιχτό, καλυμμένο και κάπου ανάμεσα. Το Studio Biograph τα έβαλε μέσα στο όνομα και τράβηξε πάνω του ένα πέπλο, ώστε κάτι να μένει πάντα κρυμμένο.','sp mid')}
<div class="sr"><div class="pin"><div class="fin">{vid("fin","","fin-m")}</div><div class="hole">{veil.hole()}</div><div class="wk" role="img" aria-label="Prosopon"><div class="bw"><div class="w0">{veil.svg("sharp",skip=(4,))}</div><div class="w1">{veil.svg("veil",idp="pa")}</div></div>{os_}<div class="ws" aria-hidden="true"><div class="v1">{veil.svg("veil",idp="pb")}</div><div class="v2">{veil.svg("rev",idp="pc")}</div>{key}</div></div></div></div></section>
<section id="face">{head('The face','Το πρόσωπο','Eight faces, chosen for character before beauty. Studio Biograph handled the selection, the crop and the grade, so eight strangers read as one house.','Οκτώ πρόσωπα, με κριτήριο τον χαρακτήρα πριν από την ομορφιά. Το Studio Biograph έκανε την επιλογή, το κάδρο και το grading, ώστε οκτώ άγνωστοι να μοιάζουν με έναν οίκο.','sp')}
{rad('c','c',[x[0] for x in FACES],4)}<div class="cast">{faces}</div></section>
<section id="mask">{rad('m','m',[x[1] for x in MK],1)}<div class="stage">{films}</div><i class="mg"></i>
<div class="ui">{head('The mask','Η μάσκα','A mask is whatever stands between a face and a look. Studio Biograph chose four, one film for each.','Μάσκα είναι ό,τι στέκεται ανάμεσα σε ένα πρόσωπο και ένα βλέμμα. Το Studio Biograph διάλεξε τέσσερις, με ένα φιλμ για την καθεμία.')}<div class="mb"><div class="ms">{mname}</div><div class="ml">{mlab}</div></div></div></section>
<section id="char">{head('The character','Ο χαρακτήρας','Clothes need a life. Three vertical films follow one evening, from the roof to the last light, cut by Studio Biograph for the website and for social.','Τα ρούχα θέλουν ζωή. Τρία κάθετα φιλμ ακολουθούν ένα βράδυ, από την ταράτσα ως το τελευταίο φως, μονταρισμένα από το Studio Biograph για το website και τα social.','sp')}<div class="rls">{reels}</div></section>
<section id="look"><div class="pin"><img src="m/look.webp" alt="Armour, look five"><i class="lg"></i>{head('The look','Το look','','')}<div class="lcs">{look}</div></div></section>
<section id="house">{head('The house','Ο οίκος','Everything the house makes carries one of the three Os. Studio Biograph designed five pieces in 3D, from the silk to the last button.','Ό,τι φτιάχνει ο οίκος φέρει ένα από τα τρία Ο. Το Studio Biograph σχεδίασε πέντε κομμάτια σε 3D, από το μετάξι ως το τελευταίο κουμπί.','sp')}<div class="hs">{house}</div></section>
<section id="city">{head('The city','Η πόλη','Three films, three screens, one wall. The evening leaves the website and plays at the size of a building.','Τρία φιλμ, τρεις οθόνες, ένας τοίχος. Το βράδυ βγαίνει από το website και παίζει στο μέγεθος ενός κτιρίου.','sp mid')}<div class="cy">{vid('city','','city-m')}<i></i></div></section>
<section id="next"><span class="lab">{t('Next project','Επόμενο project')}</span><div class="nk">{vid('next')}{KN}</div><div class="nb">{cta('https://www.studiobiograph.com/work','Back to work','Πίσω στα έργα',' target="_blank" rel="noopener"')}{cta('https://www.studiobiograph.com/the-crete-collection','View project','Δείτε το project',' target="_blank" rel="noopener"')}</div></section>
</main>
<script>{{const r=document.documentElement;document.querySelectorAll('[data-g]').forEach(b=>b.addEventListener('click',()=>{{r.dataset.l=r.lang=b.dataset.g;document.getElementById('mn').checked=false}}))}}</script>
</body></html>'''
open(R+'/index.html','w').write(html);print(len(html),ar,arn)
