# v15 (24 Δεκ): κίτρινη καρέκλα στο The Eye, «Η εικόνα που θυμούνται», μικρό κείμενο στο hero που εξηγεί τους πίνακες. python3 v15.py <commit των gaze/{m,d}/2-i.webp> [1|2|3]
import re,sys,os
from v12 import one
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'live/')
WHY={1:{'en':'Studio Biograph designs websites. Each&nbsp;painting is one stage of the work.','el':'Το Studio Biograph σχεδιάζει websites. Κάθε&nbsp;πίνακας είναι ένα στάδιο της δουλειάς.'},
2:{'en':'Why paintings? Because a website, like&nbsp;a&nbsp;painting, takes an eye first.','el':'Γιατί πίνακες; Γιατί ένα website, όπως κι&nbsp;ένας πίνακας, θέλει πρώτα μάτι.'},
3:{'en':'Studio Biograph designs websites. The&nbsp;paintings show how.','el':'Το Studio Biograph σχεδιάζει websites. Οι&nbsp;πίνακες δείχνουν πώς.'}}
CSS='''
/* V15 (24 DEC 2026): ΜΙΚΡΟ ΚΕΙΜΕΝΟ ΣΤΟ HERO, ΓΙΑΤΙ ΒΛΕΠΟΥΜΕ ΠΙΝΑΚΕΣ */
.gzf .h .why{margin:14px auto 0;max-width:300px;font-size:15px;line-height:1.42;color:#F7F6F3;text-wrap:balance}
@media(min-width:768px){.gzf .h .why{margin-top:18px;max-width:440px;font-size:17px}
/* η κίτρινη καρέκλα ολόκληρη πάνω από τη λεζάντα */
.gzf .ey .p{height:94svh;width:167.12svh;left:calc(50% - 83.56svh);top:-1svh}}
'''
def page(l,K,n=1):
    h=open(D+f'v14-page-{l}.txt').read();U=re.search(r'https://cdn[^"]*?@[0-9a-f]{40}/gaze/',h)[0];N=re.sub(r'@[0-9a-f]{40}','@'+K,U)
    for f in('1-p.webp','1-r.webp'):
        for k in 'md': h=one(h,f'/gaze/{k}/{f}',f'/gaze/{k}/2-{f[2:]}')
    h=one(h,'/gaze/v/1-d.mp4','/gaze/v/2-d.mp4')
    for k in 'md':
        a=U+k+'/1-i.webp';assert h.count(a)==2,h.count(a);h=h.replace(a,N+k+'/2-i.webp')
    h=one(h,*{'en':('The face they remember.','The image they remember.'),'el':('Το πρόσωπο που θυμούνται.','Η εικόνα που θυμούνται.')}[l])
    h=one(h,'<h1>AI Productions</h1>',f'<h1>AI Productions</h1><p class="why">{WHY[n][l]}</p>')
    e=h.index('</style>',h.index('/* V14'));return h[:e]+CSS+h[e:]
if __name__=='__main__':
    for l in('en','el'): open(D+f'v15-page-{l}.txt','w').write(page(l,sys.argv[1],int((sys.argv+[1])[2])))
