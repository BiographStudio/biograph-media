import re
A={'en':'live3-capabilities.html','el':'live3-el-capabilities.html'}
SEL=":is(#collection-6af30969bf602e6c7fe88f35,#collection-6b113e0940807b6e701ed915)"
def swap(h,l,t):
    i=h.find('<section class="how paper" id="how">'); assert h.count('<section class="how paper" id="how">')==1
    j=h.find('</section>',i)+len('</section>')
    return h[:i]+t+h[j:]
if __name__=='__main__':
    for l,f in A.items():
        h=open(f).read(); t=open(f'gz/cap-{l}.html').read()
        open(f'gz/int-{l}.html','w').write(swap(h,l,t)); print(l,len(h),len(t))
