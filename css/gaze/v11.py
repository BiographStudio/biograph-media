# v11 (23 Δεκ): αλλαγές πάνω στα έτοιμα κείμενα v9. python3 v11.py <sha των εικόνων 8987>
import re,sys
D=__file__.rsplit('/',1)[0]+'/live/';K=sys.argv[1]
N=11;at=lambda n:f'{(n-.6)/(N-1)*100:.3f}%'
def one(h,a,b,n=1):
    assert h.count(a)==n,(h.count(a),a[:90]);return h.replace(a,b)
CSS='''
/* V11 (23 DEC 2026): ΠΙΝΑΚΕΣ +2s, ΞΑΝΑΦΑΙΝΟΝΤΑΙ ΣΤΟ SCROLL ΠΡΟΣ ΤΑ ΠΙΣΩ, ΑΠΑΛΗ ΕΝΑΛΛΑΓΗ ΣΤΑ ΜΗΝΥΜΑΤΑ */
/* κάθε σκηνή υπάρχει μόνο στη στάση της: μόλις εμφανιστεί, από όπου κι αν έρθεις, παίζει από την αρχή (πίνακας, ίριδα, κείμενο) */
.gzf .aw{position:absolute;inset:0;transition:display 1.35s allow-discrete}
.gzf .aw.z{transition-duration:1.8s}
.gzf .aw .i,.gzf .aw .ko .k,.gzf .aw .t>div,.gzf .aw .lb>p{transition:none}
.gzf .aw .i{animation:gzA 1.3s cubic-bezier(.5,.02,.2,1) 3.7s both,gzB .5s linear 3.7s both}
.gzf .aw .ko .k{animation:gzC .85s cubic-bezier(.6,.02,.2,1) 3.75s both}
.gzf .aw .t>div{animation:gzD .9s cubic-bezier(.22,.7,.2,1) 4.1s both,gzF .5s ease 4.15s both}
.gzf .aw .lb>p{animation:gzE .5s linear 3.6s both}
.gzf .dr .aw .i{animation-delay:6.5s,6.5s}.gzf .dr .aw .ko .k{animation-delay:6.55s}.gzf .dr .aw .t>div{animation-delay:6.9s,6.95s}.gzf .dr .aw .lb>p{animation-delay:6.4s}
@keyframes gzA{from{transform:rotate(-64deg) scale(1.9)}to{transform:rotate(0deg) scale(1)}}
@keyframes gzB{from{opacity:.004}to{opacity:1}}
@keyframes gzC{from{transform:scale(0)}to{transform:scale(1.05)}}
@keyframes gzD{from{transform:translateY(14px)}to{transform:translateY(0)}}
@keyframes gzE{from{opacity:1}to{opacity:0}}
@keyframes gzF{from{opacity:0}to{opacity:1}}
/* μηνύματα στη μαύρη κόρη: οι ίριδες περνούν η μία μέσα στην άλλη και συνεχίζουν αδιάκοπα και στη συλλογή */
.gzf .bgc{position:absolute;inset:0;transition:display 1.5s allow-discrete}
.gzf .bgc>div{position:absolute;inset:0;background:#000;animation:gzF 1.6s ease-in-out both}
.gzf .bgw{position:absolute;inset:0;transition:opacity 1.4s ease-in-out}
.gzf .ho .bgc .io{transition:none;opacity:0;animation:gzW 25s linear infinite both}
@keyframes gzW{0%{visibility:visible;opacity:0;transform:rotate(-12deg) scale(1.1);animation-timing-function:cubic-bezier(.4,0,.4,1)}8%{opacity:1;transform:rotate(-6deg) scale(1.03)}20%{opacity:1;transform:rotate(2deg) scale(1);animation-timing-function:cubic-bezier(.4,0,.4,1)}28%{opacity:0;transform:rotate(8deg) scale(1);visibility:visible}28.01%,100%{opacity:0;transform:rotate(8deg) scale(1);visibility:hidden}}
.gzf .ru,.gzf .lg{transition:opacity .7s ease-in-out,display .75s allow-discrete}
.gzf .ru>div{animation:gzT 25s linear infinite both}
@keyframes gzT{0%{opacity:0;transform:translateY(9px);animation-timing-function:cubic-bezier(.3,.1,.3,1)}4.4%{opacity:1;transform:none}16.4%{opacity:1;transform:none;animation-timing-function:cubic-bezier(.5,0,.7,.9)}20%{opacity:0;transform:translateY(-7px)}100%{opacity:0;transform:translateY(9px)}}
.gzf .lg>div{animation:gzF 1s ease-in-out .55s both}
@keyframes gzL{0%{opacity:0;animation-timing-function:ease-in-out}5%{opacity:1}13%{opacity:1;animation-timing-function:ease-in-out}17.6%,100%{opacity:0}}
/* υπολογιστής: 160px ανά στάση, ένα κλικ της ρόδας = η επόμενη στάση */
@media(min-width:768px){section.gzf{--T:1600px!important;height:calc(1600px + 100lvh)!important}'''+''.join(f'.gzf>.s:nth-of-type({n+1}){{top:{160*n}px!important}}' for n in range(1,N))+'''}
'''
def page(l):
    h=open(D+f'page-{l}.txt').read()
    U=re.search(r'https://cdn[^"]*?/gaze/',h)[0];NU=re.sub(r'@[0-9a-f]{40}','@'+K,U)
    # 1 Kandinsky
    for f in 'md':
        for k in 'pi': h=one(h,f'{U}{f}/547951-{k}.webp',f'{NU}{f}/8987-{k}.webp')
    h=one(h,'<b>Artist unknown</b><i>Portrait of the Boy Eutyches</i>, AD 100–150' if l=='en' else '<b>Άγνωστος ζωγράφος</b><i>Portrait of the Boy Eutyches</i>, 100–150 μ.Χ.','<b>Wassily Kandinsky</b><i>Painting with Green Center</i>, 1913')
    # 2 κέντρο της ίριδας (μετρημένο πάνω στον πίνακα). Η κοντινή λήψη .ve μένει στη θέση της
    h=one(h,'var(--vx,55)','var(--vx,63)');h=one(h,'var(--vy,-203)','var(--vy,-196)');h=one(h,'--vx:85;--vy:-77','--vx:98;--vy:-65')
    h=one(h,'left:calc(50% + var(--dx) - var(--cp)*135);top:calc(50% + var(--dy) - var(--cp)*240)','left:calc(50% - var(--cp)*80);top:calc(50% - var(--cp)*443)')
    h=one(h,'left:calc(50% + var(--dx) - var(--cp)*300);top:calc(50% + var(--dy) - var(--cp)*168.75)','left:calc(50% - var(--cp)*215);top:calc(50% - var(--cp)*245.75)')
    # 3 σκηνές που ξεκινούν από την αρχή
    vs=[];parts=re.split(r'(<div class="sc au(?: dr)?" style="[^"]*">)',h);o=parts[0]
    for j in range(6):
        head,body=parts[1+2*j],parts[2+2*j];last=j==5
        e=body.index('<div class="sc ho"') if last else len(body)
        inner=body[:e];assert inner.endswith('</div>');inner=inner[:-6]
        o+=head+f'<div class="aw{" z" if last else ""}" style="display:var(--w{j})">'+inner+'</div></div>'+body[e:];vs.append((f'--w{j}',2+j,3+j))
    h=o
    # 4 ίριδες πίσω από τα μηνύματα
    i=h.index('<div class="io"',h.index('<div class="sc ho"'));j=h.index('<div class="t ru"',i);op=re.search(r'opacity:(var\(--v\d+\))',h[i:j])[1]
    ir=''.join(f'<div class="io" style="animation-delay:{5*q}s"><picture class="br"><source media="(min-width:768px)" srcset="{U}d/{p}-i.webp"><img class="i" src="{U}m/{p}-i.webp" alt="" decoding="async" style="opacity:1"></picture></div>' for q,p in enumerate((435809,435868,1,435844,45434)))
    h=h[:i]+f'<div class="bgw" style="opacity:{op}"><div class="bgc" style="display:var(--w6)"><div>{ir}</div></div></div>'+h[j:];vs.append(('--w6',8,99))
    i=h.index('<div class="t ru"');j=h.index('<div class="t lg"',i);r=h[i:j]
    for q in range(5): r=one(r,f'<div style="animation-delay:{4.5*q}s">',f'<div style="animation-delay:{.5+5*q}s">')
    h=h[:i]+r+h[j:]
    # μεταβλητές στις ίδιες στάσεις με τις υπόλοιπες
    a=h.index('@keyframes gzV{');b=h.index('</style>',a);k=h[a:b]
    for v,s,e in vs:
        k=one(k,'@keyframes gzV{0.000%{',f'@keyframes gzV{{0.000%{{{v}:none;')
        k=one(k,at(s)+'{',at(s)+f'{{{v}:block;')
        if e<N: k=one(k,at(e)+'{',at(e)+f'{{{v}:none;')
        k=one(k,'100%{',f'100%{{{v}:{"block" if e>=N else "none"};')
    k=k+CSS
    h=h[:a]+k+h[b:]
    return h
def cap(l):
    h=open(D+f'cap-{l}.txt').read()
    h=one(h,'width:clamp(92px,16.4svh,124px)','width:clamp(73.6px,13.12svh,99.2px)');h=one(h,'width:clamp(120px,21svh,190px)','width:clamp(96px,16.8svh,152px)')
    h=one(h,'margin-top:2px;font-weight:400;font-size:15px','margin-top:2px;font-weight:400;font-size:13.2px');h=one(h,'.gzo li b{font-size:17px','.gzo li b{font-size:15px')
    for a,b in {'en':(('Creative direction','Creative Direction'),('Website design','Website Design'),('Visuals & film','Visuals & Film'),('Logos & branding','Logos & Branding'),('AI search','AI Search')),'el':(('Creative direction','Creative Direction'),('Σχεδιασμός websites','Σχεδιασμός Websites'),('Εικόνα & film','Εικόνα & Film'),('Λογότυπα & branding','Λογότυπα & Branding'))}[l]: h=one(h,f'<b>{a}</b>',f'<b>{b}</b>')
    return h
if __name__=='__main__':
    for l in('en','el'):
        for n,f in(('page',page),('cap',cap)): x=f(l);open(D+f'v11-{n}-{l}.txt','w').write(x);print(n,l,len(x))
