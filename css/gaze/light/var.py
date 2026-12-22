# προσομοίωση iPhone: με μπάρα (664: lvh=113%) και χωρίς (750: svh=88.5%)
import re,sys
for f in sys.argv[1:]:
    h=open(f+'.html').read()
    open(f+'-A.html','w').write(re.sub(r'([\d.]+)lvh',lambda m:f'{float(m[1])*1.1295:.3f}vh',h))
    open(f+'-B.html','w').write(re.sub(r'([\d.]+)svh',lambda m:f'{float(m[1])*.8853:.3f}vh',h).replace('lvh','vh'))
