import json,re
O='/mnt/project-files/fix-website-bugs/aether-12/v4/'
b=json.load(open('/root/ae/patch/logo3.json'))['en']
css=re.search(r'<style>(.*?)</style>',b,re.S).group(1);css=css[:css.index('@supports (-webkit')]
b=b[b.index('</style>')+8:]
b=re.sub(r'https://cdn[^"()]*/','',b);b=re.sub(r'<picture.*?</picture>','',b,flags=re.S)
b=re.sub(r'<video class="lx-vd (.)" src="([^"]*)\.mp4".*?</video>',r'<img class="lx-vd \1" src="\2.jpg" alt="">',b,flags=re.S)
i=b.index('<div class="lx-mid">');j=b.index('<section class="asc lxk"');S1,M,S2=b[:i],b[i:j],b[j:]
A=[('1','Το αίθριο','','Το κενό του e γίνεται αυλή. Οι στρώσεις κατεβαίνουν προς το φως, όπως σε κάτοψη που την κοιτάς από ψηλά.'),
('2','Ο ορίζοντας','Σύσταση','Η κοινή γραμμή του æ γίνεται ορίζοντας. Από πάνω αέρας, από κάτω γη. Το πιο ήσυχο από τα τρία, ανάμεσα σε δύο δυνατές εικόνες.'),
('3','Τα μεγέθη','','Το ίδιο σήμα σε τέσσερα μεγέθη πάνω στην ίδια γραμμή. Εξηγεί την εφαρμογή, όμως φέρνει τρίτο æ ανάμεσα σε δύο.')]
def mid(k):
    a,c=re.findall(r'<div class="lx-cap">.*?</div>',M)
    return f'<div class="lx-mid has">{a}<div class="lx-el e{k}" aria-hidden="true"><img src="{k}a.jpg" alt=""><img class="n" src="{k}b.jpg" alt=""></div>{c}</div>'
S=''.join(f'<div class="in"><h2>{k}. {t}</h2><p>{"<b>"+r+".</b> " if r else ""}{d}</p></div><div class="bgp-ae"><div class="cut a">{S1}</div>{mid(k)}<div class="cut z">{S2}</div></div>'.replace('id="aLt"','').replace('id="aLk"','') for k,t,r,d in A)
H='''<!DOCTYPE html><html lang="el"><head><meta charset="utf-8"><title>Aether: ανάμεσα στην ιδέα και την εφαρμογή</title><meta name="claude:search" content="Τρεις επιλογές για το στοιχείο ανάμεσα στα κείμενα The idea και The application του Aether: Το αίθριο, Ο ορίζοντας, Τα μεγέθη."><meta name="viewport" content="width=device-width,initial-scale=1"><style>
@font-face{font-family:IT;src:url(inter-tight-latin-wght-normal.woff2) format("woff2");font-weight:100 900}
@font-face{font-family:IT;src:url(inter-tight-greek-wght-normal.woff2) format("woff2");font-weight:100 900;unicode-range:U+0370-03FF,U+1F00-1FFF}
:root{color-scheme:dark;--m:64px;--head-top:96px}*{box-sizing:border-box;margin:0;padding:0}body{background:#0b0b0b;color:#f7f6f3;font:300 17px/1.5 IT,sans-serif;overflow-x:clip;-webkit-font-smoothing:antialiased}
.in{padding:88px 64px 43px;max-width:880px}.in h2,.ttl{font-weight:300;font-size:44px;line-height:1.05;letter-spacing:-.025em}.in h2{color:#cfcdc7;margin-bottom:16px}.in b{font-weight:500}
.head{max-width:680px;text-align:center}.head .ttl{margin-bottom:16px}.head .body{text-wrap:balance}
.cut{overflow:hidden;height:62svh;display:flex;flex-direction:column}.cut>section{flex:none;height:100svh!important}.cut.a{justify-content:flex-end}.cut.z{height:70svh}@media(max-width:767px){.cut.z{height:80svh}}
'''+css+'''
/* το στοιχείο: δύο φωτισμοί που σβήνουν αργά ο ένας μέσα στον άλλον, μόνο opacity, καμία άκρη */
.bgp-ae .lx-mid.has{align-items:center;gap:0;padding:0;overflow:hidden}
.bgp-ae .lx-mid.has .lx-cap{flex:0 0 clamp(300px,27vw,420px);z-index:3}
.lx-el{position:relative;z-index:1;flex:0 1 640px;aspect-ratio:1;margin:-20px 0;-webkit-mask:radial-gradient(closest-side,#000 48%,transparent 98%);mask:radial-gradient(closest-side,#000 48%,transparent 98%)}
.lx-el img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.lx-el .n{animation:sun 9s ease-in-out infinite alternate}@keyframes sun{0%,12%{opacity:0}88%,100%{opacity:1}}
@media(max-width:767px){:root{--m:20px}body{font-size:15px}.in{padding:67px 20px 32px}.in h2,.ttl{font-size:30px}.in h2,.head .ttl{margin-bottom:11.2px}
.bgp-ae .lx-mid.has{padding:43px 0}.bgp-ae .lx-mid.has .lx-cap{flex:none;padding:0 20px}
.lx-el{flex:none;width:100vw;margin:-24px 0 -30px;-webkit-mask:linear-gradient(transparent,#000 34%,#000 62%,transparent);mask:linear-gradient(transparent,#000 34%,#000 62%,transparent)}}
</style></head><body>'''+S+'<div style="height:96px"></div></body></html>'
open(O+'index.html','w').write(H)
