"""No solver imports. Reads saved witnesses, checks threshold on original speeds."""
import json
from fractions import Fraction as F
from math import ceil,gcd
if not __debug__:raise RuntimeError

def good(V,a,d):
    n=len(V)+1
    return 0<a<d and all(d<=n*((a*w)%d) and n*((a*w)%d)<=(n-1)*d for w in V)
cases=json.load(open('cases22.json'))
assert len(cases)==7
nchecked=0
for i,row in enumerate(cases):
    V=row['V'];n=len(V)+1;t=F(row['t']);a=t.numerator;d=t.denominator
    assert good(V,a,d) and row['exact']==(i<6)
    if row['exact']:
        # Earliest t must start a safe arc. Direct endpoints below t, controls only.
        L=F(1,n*min(V));assert t>=L
        assert any((n*w*t-1)%n==0 for w in V)
        for w in V:
            for k in range(ceil(w*L-F(1,n)),ceil(w*t-F(1,n))):
                assert not good(V,n*k+1,n*w)
                nchecked+=1
    else:
        g=row['grid'];q=g['q'];D=g['D'];z=F(1,2)+F(q,D)
        assert D==g['M']*V[2] and g['singles']>=g['M']+1>g['cost']
        assert good(V,z.numerator,z.denominator) and F(1,2)<=t<=z
        assert all((v*z)//1==(v*t)//1 for v in V)
        print('rescue residuals',[(w*a)%d for w in V],'denom',d)
print('cases',len(cases),'earliest',6,'strictly earlier endpoints rejected',nchecked)
family=json.load(open('family22.json'))
assert len(family)==33
for n,h,r,a,d,it,c,j in family:
    K=32*n**3*2**h
    V=[1]+[K+i if i<n-2-r else K*2**(i-(n-2-r)+3)+i%2 for i in range(n-2)]
    assert r==(n-5)//2 and good(V,a,d) and d<=n*max(V)
    assert 0<=F(a,d)-F(1,2)<=F(4*n,K)
    assert it<=j+1
    assert not good(V,0,d)
print('family integer certificates',len(family))

