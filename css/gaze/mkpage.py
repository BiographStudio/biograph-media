import re,sys
B=(sys.argv[1] if len(sys.argv)>1 else '')
def block(l):
    f=open(f'/root/w/gz/film-{l}.html').read(); s=open(f'/root/w/gz/scope-{l}.css').read()
    x=open('/root/w/gz/page.css').read().replace('NN','21' if l=='en' else '10')
    o,lb=('/el-ai-productions','Ελληνικά') if l=='en' else ('/ai-productions','English')
    k='<div class="st gzV">';assert f.count(k)==1;f=f.replace(k,k+f'<a class="lgx" href="{o}">{lb}</a>')
    return f'<div class="bgp bgp-ai" lang="{l}">\n<style>/* ΜΕΝΟΥ ΤΗΣ ΣΕΛΙΔΑΣ (αντίγραφο των κανόνων του Capabilities) */\n{s}\n{x}</style>\n{f}\n</div>'
if __name__=='__main__':
    for l,p in(('en',''),('el','el-')):
        h=open(f'/root/w/pg-{p}ai-productions.html').read()
        i=h.find('sqs-code-container"');i=h.find('\n>',i)+2
        j=h.find('<style class="transform-vars">',i)
        b=block(l);open(f'/root/w/gz/page-{l}.html','w').write(b)
        open(f'/root/w/gz/p-{l}.html','w').write(h[:i]+b+'</div></div></div>\n'+h[j:]);print(l,len(b),j-i)
