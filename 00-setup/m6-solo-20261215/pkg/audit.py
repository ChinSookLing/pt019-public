"""Only this audit file enumerates boundary candidates for small inputs."""
from decide import decide
from check_no import check,dump,load
from random import Random
from collections import Counter
from itertools import combinations_with_replacement as comb
from fractions import Fraction as F
from math import gcd
def yes(V,p,q,a,b):
    return 0<a<b and all(b*p<=q*((v*a)%b)<=(q-p)*b for v in V)
def direct(V,p,q):
    return any(yes(V,p,q,q*j+p,q*abs(v)) for v in V for j in range(abs(v)))
def test(label,items):
    counts=Counter()
    mx=[0,0]
    for V,p,q in items:
        t,no,r=decide(V,p,q)
        assert (t is not None)==direct(V,p,q),(V,p,q,t)
        if t is not None:
            assert yes(V,p,q,t.numerator,t.denominator) and no is None
            counts['witness']+=1
        else:
            assert no is not None and check(V,p,q,load(dump(no)))
            counts['no']+=1
        mx=[max(mx[0],r['nodes']),max(mx[1],r['maxwidth'])]
    print(label,dict(counts),mx,flush=True)
def trials(n):
    r=Random(619)
    for i in range(n):
        m=r.randrange(1,7)
        V=tuple(r.choice((-1,1))*r.randint(1,24) for j in range(m))
        q=r.randint(2,14);p=r.randint(1,q//2)
        yield V,p,q
if __name__=='__main__':
    test('small',((V,1,len(V)+1) for n in range(1,7) for V in comb(range(1,8),n)))
    test('mixed',trials(600))
    V=(1,2,3,4,5)
    for p,q in [(1,6),(167,1000)]:
        t,no,st=decide(V,p,q)
        print(V,p,q,t,st)
        if no:
            assert check(V,p,q,load(dump(no)))
            open('negative.json','w').write(dump(no)+'\n')
