# Τελική σελίδα Contact: αποτύπωμα + 4 πλακίδια με ένα κινούμενο περίγραμμα (26 Δεκ)
import re,gen_live as g,gen_tiles as t
CSS='''/* ΣΤΟΙΧΕΙΑ ΕΠΙΚΟΙΝΩΝΙΑΣ: 4 ΣΕ ΜΙΑ ΣΕΙΡΑ, ΕΝΑ ΚΙΝΟΥΜΕΝΟ ΠΕΡΙΓΡΑΜΜΑ (26 DEC) */
.fp .x4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px;margin:40px 0 0;padding:0;width:min(calc(87.5vw - 104px - min(100svh - max(96px,14svh) - 9svh,820px)*.644),760px)}
.fp .x4 a{display:block;color:#f7f6f3;-webkit-tap-highlight-color:transparent}
.fp .x4 s{position:relative;display:grid;place-items:center;box-sizing:border-box;width:min(100%,124px);aspect-ratio:1;margin:0 0 16px;text-decoration:none;transition:transform .5s cubic-bezier(.2,.8,.2,1)}
.fp .x4 b{display:grid;margin:0;font-size:18px;font-weight:400;line-height:1.35;letter-spacing:-.01em;color:#f7f6f3}
.fp .x4 b::after{content:attr(data-t);height:0;overflow:hidden;visibility:hidden;font-weight:600}
.fp .x4 em{display:block;margin:4px 0 0;font-size:12.5px;font-style:normal;font-weight:300;line-height:1.4;letter-spacing:0;color:#a3a29d;white-space:nowrap}
.fp .x4 .rg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.fp .x4 .ic{position:relative;display:block;width:36%;height:36%;overflow:visible}
.fp .x4 .k0{animation:fpR 7s ease-in-out infinite alternate}
@keyframes fpR{to{stroke-dashoffset:-46px}}
.fp .x4 a:active s{transform:scale(.94)}
.fp .x4 a:focus-visible{outline:1px solid rgba(236,235,231,.6);outline-offset:8px;border-radius:3px}
@media(hover:hover){.fp .x4 a:hover s{transform:scale(1.06)}.fp .x4 a:hover b{font-weight:600}}
@media(max-width:1300px) and (min-width:768px){.fp .x4 em{display:none}.fp .x4 b{font-size:15px}}
@media(max-width:767px),(orientation:portrait){.fp .x4{width:100%;margin-top:28px;gap:12px}.fp .x4 em{display:none}.fp .x4 b{justify-items:center;font-size:13.5px;letter-spacing:-.015em}.fp .x4 s{margin:0 auto 10px}.fp .x4 .rg{stroke-width:1.9}.fp .tx{bottom:26px}}
@media(max-width:767px) and (max-height:759px){.fp .q{top:72px;--qt:translateX(50%) scale(.66)}}
@media(min-width:600px) and (orientation:portrait){.fp .x4 b{font-size:17px}.fp .tx{bottom:64px}}
@media(orientation:landscape) and (max-height:560px){.fp .x4{margin-top:18px;width:46vw}.fp .x4 s{width:min(100%,56px);margin-bottom:6px}.fp .x4 b{font-size:13px}.fp .x4 em{display:none}}
'''
def page(l):
    p=g.page(l);i=p.index('<div class="b3">');j=p.index('</div></div></div></div></div>',i)
    p=p[:i]+t.V3(l)+p[j+6:]
    p=re.sub(r'\.fp \.(b3|dt)[^{}]*\{[^{}]*\}','',p)      # τα παλιά κουμπιά
    k=p.index('/* μόλις τον ακουμπήσεις */');return p[:k]+CSS+p[k:]
if __name__=='__main__':
    for l in g.CID:
        o=page(l);open(f'live/new-{l}.html','w').write(o);print(l,len(o),o.count('{')==o.count('}'),'@media(hover:hover){}' in o)
        s=open(f"live/{'contact' if l=='en' else 'el-contact'}.html").read()
        i=s.index('<meta name="theme-color" content="#0B0B0B"><style>',s.index('<main'));j=s.index('</dl></div>',i)+11
        open(f'live/prev-{l}.html','w').write(s[:i]+o+s[j:])
