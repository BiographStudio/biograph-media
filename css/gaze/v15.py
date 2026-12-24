# v15 (24 Δεκ): κίτρινη καρέκλα στο The Eye, «Η εικόνα που θυμούνται», τίτλος και κείμενα στο κέντρο του hero. python3 v15.py <commit των gaze/{m,d}/2-i.webp>
import re,sys,os
from v12 import one
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'live/')
SL={'en':('AI is the paint.','Not the painter.'),'el':('Το AI είναι το πινέλο.','Όχι ο ζωγράφος.')}
WHY={'en':'How Studio Biograph works with AI, told through classic paintings.','el':'Πώς δουλεύει το Studio Biograph με το AI, μέσα από κλασικούς πίνακες.'}
CSS='''
/* V15 (24 DEC 2026): HERO, ΤΙΤΛΟΣ ΚΑΙ ΚΕΙΜΕΝΑ ΣΤΟ ΚΕΝΤΡΟ ΤΟΥ ΠΙΝΑΚΑ. ΣΒΗΝΟΥΝ ΜΟΛΙΣ ΑΡΧΙΣΕΙ ΤΟ SCROLL, Ο ΠΙΝΑΚΑΣ ΦΩΤΙΖΕΤΑΙ ΚΑΙ ΜΕΤΑ ΞΕΚΙΝΑ Η ΒΟΥΤΙΑ */
.gzf .h{background:radial-gradient(ellipse max(60vw,330px) 40svh at 50% 50svh,rgba(0,0,0,.2),transparent),linear-gradient(transparent 78%,rgba(0,0,0,.4)),rgba(0,0,0,.08);animation:gzHm 1ms linear both;animation-timeline:--gz;animation-range:contain 0px contain 16svh}
@keyframes gzHm{to{opacity:0}}
.gzf .h .hm{position:absolute;left:10px;right:10px;top:50svh;transform:translateY(-50%)}
.gzf .h h1{font-size:24px;line-height:1.2;font-weight:400;letter-spacing:-.015em;color:#fff}
.gzf .h .sl{margin:16px 0 0;font-size:46px;line-height:1.04;font-weight:300;letter-spacing:-.02em;color:#fff;text-wrap:balance}
.gzf .h .sl span{display:block}
.gzf .h .hm{text-shadow:0 0 3px rgba(0,0,0,.35),0 0 20px rgba(0,0,0,.45)}
.gzf .h .why{margin:18px auto 0;max-width:290px;font-size:15px;line-height:1.42;font-weight:500;color:#fff;text-shadow:0 0 3px rgba(0,0,0,.6),0 0 12px rgba(0,0,0,.6),0 0 28px rgba(0,0,0,.5);text-wrap:balance}
@media(min-width:768px){.gzf .h h1{font-size:34px}.gzf .h .sl{margin-top:18px;font-size:84px}.gzf .h .why{margin-top:26px;max-width:440px;font-size:17px}
/* η κίτρινη καρέκλα ολόκληρη πάνω από τη λεζάντα */
.gzf .ey .p{height:94svh;width:167.12svh;left:calc(50% - 83.56svh);top:-1svh}}
'''
def page(l,K):
    h=open(D+f'v14-page-{l}.txt').read();U=re.search(r'https://cdn[^"]*?@[0-9a-f]{40}/gaze/',h)[0];N=re.sub(r'@[0-9a-f]{40}','@'+K,U)
    for f in('1-p.webp','1-r.webp'):
        for k in 'md': h=one(h,f'/gaze/{k}/{f}',f'/gaze/{k}/2-{f[2:]}')
    h=one(h,'/gaze/v/1-d.mp4','/gaze/v/2-d.mp4')
    for k in 'md':
        a=U+k+'/1-i.webp';assert h.count(a)==2,h.count(a);h=h.replace(a,N+k+'/2-i.webp')
    h=one(h,*{'en':('The face they remember.','The image they remember.'),'el':('Το πρόσωπο που θυμούνται.','Η εικόνα που θυμούνται.')}[l])
    h=one(h,'<h1>AI Productions</h1>',f'<div class="hm"><h1>AI Productions</h1><p class="sl"><span>{SL[l][0]}</span> <span>{SL[l][1]}</span></p><p class="why">{WHY[l]}</p></div>')
    e=h.index('</style>',h.index('/* V14'));return h[:e]+CSS+h[e:]
if __name__=='__main__':
    for l in('en','el'): open(D+f'v15-page-{l}.txt','w').write(page(l,sys.argv[1]))
