import os,importlib,sys
import film2
css=open('style.css').read()
f1=''
try: import film1;f1=film1.html
except ImportError: pass
html=f'''<!DOCTYPE html><html lang="el"><head><meta charset="utf-8"><title>AI Productions, δύο ταινίες</title><meta name="claude:search" content="Two scroll-driven short films for a studio page called AI Productions: one told with dancing silk that changes colour, one with great paintings that turn into the iris of an eye. Greek and English."><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;600&family=Montserrat:wght@300&display=swap" rel="stylesheet"><style>{css}</style></head><body data-s="{'1' if f1 else '2'}" data-l="el">
{f1}{film2.html}
<div class="sw" role="group" aria-label="Προεπισκόπηση"><button data-k="s" data-v="1">Το ύφασμα</button><button data-k="s" data-v="2">Το βλέμμα</button><button data-k="l" data-v="en">EN</button><button data-k="l" data-v="el">ΕΛ</button></div>
<script>const B=document.body;function u(){{document.querySelectorAll('.sw button').forEach(b=>b.setAttribute('aria-pressed',B.dataset[b.dataset.k]==b.dataset.v))}}document.querySelectorAll('.sw button').forEach(b=>b.onclick=()=>{{B.dataset[b.dataset.k]=b.dataset.v;if(b.dataset.k=='s')scrollTo(0,0);u()}});u()</script></body></html>'''
open('index.html','w').write(html);print(len(html))
