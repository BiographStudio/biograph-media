# LIVE εκδοχή (EN + ΕΛ) του A2: ένα <section id="fsConv"> + <style> για το code block της σελίδας F&S.
# Αντικαθιστά το <section class="fsx occ" id="fsOcc"> (Seven occasions).
import os,re,sys
HERE=os.path.dirname(os.path.abspath(__file__))
src=open(os.path.join(HERE,'gen.py')).read()
src=src[:src.index("open(os.path.join(OUT,'section.html')")]
g={'__file__':os.path.join(HERE,'gen.py')}; exec(src,g)
CDN=sys.argv[1] if len(sys.argv)>1 else 'media'   # π.χ. https://cdn.jsdelivr.net/gh/BiographStudio/biograph-media@<sha>/food-style-conv
EL=dict(
 head=('Κάθε εκδήλωση ξεκινά<br>με μια ερώτηση','Οι ερωτήσεις που κάνει κάθε οικοδεσπότης,<br>με τη φωνή του Food &amp; Style.'),
 lb=('Πριν από τη μέρα','Στο τραπέζι','Σε συνομιλία','Επόμενο βήμα','Ζητήστε προσφορά'),
 occ=[
  dict(n='Γάμοι',q='Παντρευόμαστε τον Ιούνιο, σε έναν χώρο που αγαπάμε. Μπορείτε να μαγειρέψετε εκεί;',
       a='Ναι. Σε έναν από τους συνεργαζόμενους χώρους μας ή όπου εσείς επιλέξετε, με τους δικούς μας σεφ, σερβιτόρους, maître και ομάδα bar.',
       b='Γευστική δοκιμή, για να στήσουμε το μενού γύρω σας',t=['Εποχικό μενού','Τραπέζι γλυκών','Bar']),
  dict(n='Βαπτίσεις',q='Οι μισοί καλεσμένοι μας είναι παιδιά, και κάποιοι τρώνε χωρίς γλουτένη.',
       a='Τότε το μενού ακολουθεί εκείνους: πιάτα για παιδιά, χορτοφαγικές επιλογές και επιλογές χωρίς γλουτένη, και mocktails στο bar.',
       b='Ένα μενού για τα παιδιά, ένα για τους μεγάλους',t=['Χορτοφαγικά','Χωρίς γλουτένη','Mocktails']),
  dict(n='Εταιρικά',q='Χρειαζόμαστε coffee breaks και cocktail υποδοχή σε μια έκθεση.',
       a='Αναλαμβάνουμε όλο το περίπτερο: finger food, cocktail stations, live cooking, το στήσιμο και το σέρβις.',
       b='Πλήρες στήσιμο, εξοπλισμός και προσωπικό',t=['Finger food','Cocktail stations','Live cooking']),
  dict(n='Ιδιωτικά',q='Το πάρτι μας είναι σε νησί. Έρχεστε τόσο μακριά;',
       a='Οργανώνουμε εκδηλώσεις σε όλη την Ελλάδα, και σχεδιάζουμε μαζί σας τη μετακίνηση από το πρώτο τηλεφώνημα.',
       b='Η οργάνωση, σχεδιασμένη μαζί σας',t=['Ιδιωτικά δείπνα','Επέτειοι','Θεματικές βραδιές']),
 ])
EN=dict(head=('Every event starts<br>with a question','The questions every host asks,<br>answered in the Food &amp; Style voice.'),
 lb=('Before the day','At the table','In conversation','Next step','Ask for a quote'),
 occ=[dict(n=o['n'],q=o['q'],a=o['a'],b=o['b'][1],t=[x[1] for x in o['t']]) for o in g['OCC']])

FONT='''@font-face{font-family:'FS Chat';font-style:normal;font-weight:200;font-display:swap;src:url(https://fonts.gstatic.com/s/barlow/v13/7cHqv4kjgoGqM7E3w-os51ostz0rdg.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'FS Chat';font-style:normal;font-weight:300;font-display:swap;src:url(https://fonts.gstatic.com/s/barlow/v13/7cHqv4kjgoGqM7E3p-ks51ostz0rdg.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD}
@font-face{font-family:'FS Chat';font-style:normal;font-weight:200 300;font-display:swap;src:url(https://fonts.gstatic.com/s/commissioner/v24/tDbw2o2WnlgI0FNDgduEk4jAhwgumbU1SVfU5BD8OuRL8OstC6KOhgvBYWSFJ-Mgdrgiju6fF8m0aUXaaRg2_rah.woff2) format('woff2');unicode-range:U+0370-0377,U+037A-037F,U+0384-038A,U+038C,U+038E-03A1,U+03A3-03FF}'''

R='#fsConv'
def css():
    c=re.sub(r'/\*.*?\*/','',g['CSS'],flags=re.S)
    # αφαίρεση html/body και * κανόνων της πρότασης
    c=c.replace('*{box-sizing:border-box}\nhtml,body{margin:0;background:#ECEBE7}\nbody{-webkit-font-smoothing:antialiased}\n','')
    c=c.replace(".fq{--it:'Inter Tight',sans-serif;--ba:Barlow,sans-serif;",".fq,.fq *{box-sizing:border-box}\n.fq{--it:'Inter Tight',sans-serif;--ba:'FS Chat',Barlow,sans-serif;-webkit-font-smoothing:antialiased;margin:0;")
    # tokens του site: 96/120 padding, τίτλος 30/44, κείμενο 15/17, 11/16 κενό
    c=c.replace('padding:64px 0 56px;','padding:96px 0 96px;').replace(' .fq{padding:128px 0 96px}',' .fq{padding:120px 0 120px}')
    c=c.replace(' .hd h2{font-size:clamp(40px,3.4vw,56px)}',' .hd h2{font-size:44px;line-height:1.05;letter-spacing:-.025em}')
    c=c.replace('.tgw{position:relative;display:block;width:132px;height:14px}','.tgw{position:relative;display:block;width:150px;height:14px}')
    c=c.replace('.nx a{','.nx b{font-weight:400;')
    # scope: .fq -> #fsConv, keyframes prefix
    c=re.sub(r'(?<![\w-])\.fq\b',R,c)
    # κάθε επιλογέας χωρίς #fsConv μπροστά (π.χ. .hd, .vis) σε όλους τους κανόνες
    out=[]
    for line in c.split('\n'):
        out.append(line)
    c='\n'.join(out)
    return c
def scope_rules(c):
    # προσθέτει #fsConv μπροστά από κάθε selector που δεν το έχει
    res=[];i=0
    def sc(sel):
        parts=[]
        for s in sel.split(','):
            s=s.strip()
            if not s or s.startswith(R) or s.startswith('@') or re.match(r'^(\d+(\.\d+)?%|from|to)$',s): parts.append(s); continue
            parts.append(R+' '+s)
        return ','.join(parts)
    out='';depth=0;buf=''
    # simple tokenizer: handle @media and @keyframes
    def walk(t,inkf=False):
        o='';i=0
        while i<len(t):
            j=t.find('{',i)
            if j<0: o+=t[i:];break
            sel=t[i:j]; 
            # find matching }
            d=1;k=j+1
            while d: 
                if t[k]=='{':d+=1
                elif t[k]=='}':d-=1
                k+=1
            body=t[j+1:k-1]; s=sel.strip()
            if s.startswith('@media'): o+=sel+'{'+walk(body)+'}'
            elif s.startswith('@keyframes') or s.startswith('@font-face'): o+=sel+'{'+body+'}'
            else: o+=(sel[:len(sel)-len(sel.lstrip())])+sc(s)+'{'+body+'}'
            i=k
        return o
    return walk(c)
def kfprefix(c):
    names=set(re.findall(r'@keyframes\s+([\w-]+)',c))
    for n in sorted(names,key=len,reverse=True):
        c=re.sub(r'(@keyframes\s+)'+n+r'\b',r'\1fc-'+n,c)
        c=re.sub(r'(animation(?:-name)?:\s*)'+n+r'\b',r'\1fc-'+n,c)
    return c

def build(L,lang):
    P=g['P']; OCC=g['OCC']; icon=g['icon']; hid=g['hid']
    occ=L['occ']; lb=L['lb']
    radios=''.join(f'<input type="radio" name="fsconv" id="{P}{k}" aria-label="{o["n"]}">' for k,o in enumerate(occ))
    def media(i,o):
        kind,key,fm,fd=o['m']; base=CDN+'/'+key
        if kind=='img':
            inner=f'<picture><source media="(max-width:767px)" srcset="{base}-m.jpg"><img src="{base}-d.jpg" alt="{occ[i]["n"]}" style="--fm:{fm};--fd:{fd}"></picture>'
        else:
            inner=(f'<video autoplay muted loop playsinline webkit-playsinline preload="metadata" poster="{base}-m.jpg" aria-label="{occ[i]["n"]}" disablepictureinpicture disableremoteplayback style="--fm:{fm};--fd:{fd}">'
                   f'<source media="(max-width:767px)" src="{base}-m.mp4" type="video/mp4"><source src="{base}-d.mp4" type="video/mp4"></video>')
        return f'<div class="sl x-im i{i}"><div class="sli x-iv i{i}">{inner}</div><i class="edge x-ed i{i}"></i></div>'
    slides=''.join(media(i,o) for i,o in enumerate(OCC))
    tag=''.join(f'<span class="x-tg i{i}"{hid(i)}>0{i+1} — {o["n"]}</span>' for i,o in enumerate(occ))
    det=''
    for i,o in enumerate(OCC):
        bk=o['b'][0]; t=occ[i]
        items=''.join(f'<li class="x-c{j+1} i{i}"{hid(i)}>{icon(k)}<span>{t["t"][j]}</span></li>' for j,(k,_) in enumerate(o['t']))
        det+=f'<div class="dt-g g{i}"><p class="lb x-c0 i{i}"{hid(i)}>{lb[0]}</p><div class="bd x-c0 i{i}"{hid(i)}>{icon(bk)}<span>{t["b"]}</span></div><p class="lb x-c1 i{i}"{hid(i)}>{lb[1]}</p><ul>{items}</ul></div>'
    chat=''
    for i,o in enumerate(occ):
        chat+=f'<div class="cv g{i}"><div class="bq x-q i{i}"{hid(i)}><p>“{o["q"]}”</p></div><div class="ra"><div class="ty x-dt i{i}" style="opacity:0"><i></i><i></i><i></i></div><div class="ba x-a i{i}"{hid(i)}><p>{o["a"]}</p><span>Food &amp; Style</span></div></div></div>'
    tabs=''
    for i,o in enumerate(occ):
        tabs+=f'<label for="{P}{i}"><span class="tl"><i class="x-bar i{i}"></i></span><span class="tt"><span class="x-of i{i}"{"" if i else " style=\"opacity:0\""}><b>0{i+1}</b>{o["n"]}</span><span class="on x-on i{i}"{hid(i)}><b>0{i+1}</b>{o["n"]}</span></span></label>'
    eng=g['engine'](['im','iv','ed','tg','q','dt','a','c0','c1','c2','c3','c4','bar','on','of'])
    eng=eng.replace('.'+P+' ',R+' ').replace('.'+P+':has(',R+':has(')
    c=kfprefix(scope_rules(css())+'\n'+eng)  # @font-face 'FS Chat' ζει στο Custom CSS
    title='/* FOOD & STYLE · «EVERY EVENT STARTS WITH A QUESTION»: ΣΥΝΟΜΙΛΙΑ A2 ΓΑΛΑΚΤΕΡΟ GLASS (FIX WEBSITE BUGS 10.0, 21 DEC) */'
    c=re.sub(r'\n\s*\n','\n',c)
    return (f'<section class="fq" id="fsConv" lang="{lang}" aria-label="{re.sub("<br>"," ",L["head"][0])}">'
            f'<style>{title}\n{c}</style>{radios}'
            f'<header class="hd"><h2>{L["head"][0]}</h2><p>{L["head"][1]}</p></header>'
            f'<div class="vis">{slides}<div class="scr"></div><div class="tag"><i class="pearl"></i><span class="tgw">{tag}</span></div>'
            f'<div class="det">{det}</div><div class="chat"><div class="sep"><span>{lb[2]}</span></div><div class="cvw">{chat}</div></div></div>'
            f'<div class="foot"><div class="nx"><span>{lb[3]}</span><b>{lb[4]}</b></div><nav class="tabs">{tabs}</nav></div></section>')
CLS=['hd','vis','sl','sli','edge','scr','tag','pearl','tgw','det','dt-g','lb','bd','ic','chat','sep','cvw','cv','ra','bq','ty','ba','foot','nx','tabs','tl','tt','on','g0','g1','g2','g3']
def ren(h):
    # μετονομασία κλάσεων σε fc-* (αποφυγή σύγκρουσης με .bgp-fs .hd κ.λπ.)
    def cls_attr(m):
        return 'class="'+' '.join(('fc-'+c if c in CLS else c) for c in m.group(1).split())+'"'
    h=re.sub(r'class="([^"]*)"',cls_attr,h)
    st=h[h.index('<style>'):h.index('</style>')]
    st2=re.sub(r'\.('+'|'.join(sorted(map(re.escape,CLS),key=len,reverse=True))+r')(?![\w-])',lambda m:'.fc-'+m.group(1),st)
    return h.replace(st,st2)
open(os.path.join(HERE,'live-en.html'),'w').write(ren(build(EN,'en')))
open(os.path.join(HERE,'live-el.html'),'w').write(ren(build(EL,'el')))
print('ok',len(build(EN,'en')),len(build(EL,'el')))
