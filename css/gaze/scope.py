import re
# κρατά μόνο τους κανόνες του Custom CSS που ανήκουν στο Capabilities και τους γράφει για τη νέα σελίδα
SRC=open('/root/w/custom357.css').read()
def split(s,c=','):
    o=[];d=0;b=''
    for x in s:
        if x in '([':d+=1
        if x in ')]':d-=1
        if x==c and d==0:o.append(b);b=''
        else:b+=x
    return o+[b]
def blocks(s):
    i=0;n=len(s)
    while i<n:
        j=s.find('{',i)
        if j<0:return
        d=1;k=j+1
        while d and k<n:
            if s[k]=='{':d+=1
            elif s[k]=='}':d-=1
            k+=1
        pre=s[i:j]
        pre=re.sub(r'/\*.*?\*/','',pre,flags=re.S); pre=pre.split(';')[-1].strip()
        yield pre,s[j+1:k-1]; i=k
def scope(old,new,s=SRC):
    out=''
    for p,b in blocks(s):
        if p.startswith(('@media','@supports')):
            r=scope(old,new,b)
            if r:out+=p+'{'+r+'}'
        elif p.startswith('@'):continue
        elif old in p and '--b1' not in b and 'view-timeline' not in b and 'cover calc' not in b:
            sel=[x for x in split(p) if old in x]
            sel=[re.sub(r':is\([^)]*'+old+r'[^)]*\)','#collection-'+new,x) if ':is(' in x else x.replace(old,new) for x in sel]
            out+=','.join(sel)+'{'+b+'}'
    return out
IDS={'en':('6af30969bf602e6c7fe88f35','6b2a7bcf760b4d16c2ae67f4'),'el':('6b113e0940807b6e701ed915','6b2a7b82d99b3176bd1d06ee')}
if __name__=='__main__':
    for l,(a,b) in IDS.items():
        r=scope(a,b);open(f'/root/w/gz/scope-{l}.css','w').write(r);print(l,len(r));print(r[:700])
