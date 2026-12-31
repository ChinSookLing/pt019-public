"""Compare analytic first answers with actual single-interval jumps on small K."""
from gate21 import forge,closed,hard,window
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import json
if not __debug__:raise RuntimeError

def raw(n,B):
    # TEST ONLY. Slowest violated runner's next boundary.
    t=F(1,n); steps=0
    while True:
        for v in B:
            a=t.numerator*v;d=t.denominator
            q,r=divmod(a,d)
            if n*r<d or n*r>(n-1)*d:
                t=F(n*(q+int(n*r>(n-1)*d))+1,n*v)
                steps+=1;break
        else:return t,steps

def entry(n,K,check_walk):
    s,b=hard(n,K)
    t=closed(n,K)
    f,kind,meta=forge(s+b)
    assert f==t and kind=='order' and meta[1]==1
    a=b[0]; E=K-int(n%2==0)-a
    lower=ceil(F(a,2*E))
    if check_walk:
        u,steps=raw(n,b)
        assert u==t and steps>=lower
    else:steps=None
    aa,dd=t.numerator,t.denominator
    margin=min(n*min(v*aa%dd,-v*aa%dd)-dd for v in s+b)
    assert margin>=0
    return [n,K,aa,dd,meta[2],lower,steps]
rows=[]
for n in range(5,51):
    for c in (3*n,5*n+1,19*n+2):
        rows.append(entry(n,n*c,True))
for n in (5,6,9,12):
    for q in (100,1000,10000):
        r=entry(n,n*q,True);rows.append(r)
        print('N K',n,r[1],'lower',r[-2],'actual',r[-1],'first',F(r[2],r[3]))
print('walk comparisons',len(rows))
for n in (5,6,7,8,21,40,101,200):
    for e in (64,512,4096):
        r=entry(n,n*2**e,False)
        rows.append(r)
        if e==4096:print('N',n,'K bits',r[1].bit_length(),'step lower bits',r[-2].bit_length(),'slabs 1')
print('closed vs order',len(rows))
Path('hard21.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')

