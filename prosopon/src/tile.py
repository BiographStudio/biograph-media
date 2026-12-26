import subprocess
G='/home/user/biograph-media';J='https://cdn.jsdelivr.net/gh/BiographStudio/biograph-media@';A,B=open('/tmp/w/shas').read().split();C=open('/tmp/w/sha3').read().strip();D=open('/tmp/w/sha4').read().strip()
css=open('/tmp/w/csrules.css').read().replace('data-bio-wt=cs','data-bio-wt=pr')
import re
u=iter([f'{J}{C}/prosopon/fin-m.jpg',f'{J}{C}/prosopon/fin.jpg']);css=re.sub(r'url\("[^"]*"\)',lambda m:f'url("{next(u)}")',css)
css+='html body:not(#bio-x):not(#bio-y) #page .page-section .bio-wt[data-bio-wt=pr]:after{background:linear-gradient(20deg,rgba(0,0,0,.42) 0%,rgba(0,0,0,.14) 40%,rgba(0,0,0,0) 62%)}'
t=f'''<div class="bio-wt" data-bio-wt="pr"><style>/* PROSOPON ΣΤΟ WORK (27 DEC 2026) */
{css}</style><data class="bio-pl bio-ps" aria-hidden="true" style="--pm:url({J}{C}/prosopon/fin-m.jpg);--pd:url({J}{C}/prosopon/fin.jpg)"></data><video autoplay muted loop playsinline webkit-playsinline disablepictureinpicture disableremoteplayback loading="lazy" preload="metadata"><source media="(max-width:767px)" src="{J}{A}/prosopon/hevc/fin-m.mp4" type='video/mp4; codecs="hvc1.1.6.L120.90"'><source media="(max-width:767px)" src="{J}{A}/prosopon/fin-m.mp4" type="video/mp4"><source src="{J}{C}/prosopon/fin.mp4" type="video/mp4"></video></div>'''
open('/tmp/w/tile.txt','w').write(t);print(len(t),css.count('url('))
