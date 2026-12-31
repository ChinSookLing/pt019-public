"""Denominator spectrum: finite-domain tests with always-exact directions."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import gcd
from gate20 import spectrum,extend,interval
from cert20 import verify
from audit_helpers20 import exact
from collections import Counter
if not __debug__:raise RuntimeError

def case(V,A):
    res=spectrum(V,A);kind=res['kind']
    assert verify(V,A,None,res['free'])
    if 'dyadic' in res:assert verify(V,A,res['D'],res['dyadic'])
    status,small=exact(V,A)
    assert status==kind,(V,A,res,status)
    if status=='finite':
        q=len(set(A))+1
        for d in small:
            assert d%q==0
            assert any(gcd(x,y)%(d//q)==0 and ((x+y)//gcd(x,y))%q==0 for x in A for y in A)
    if status=='cofinite':
        p=res.get('dyadic',res['free'])
        l,h=interval(A,p['J'])
        q=len(set(A))+1
        base=49*q*q*max(A)**4
        for d in (base,base+1,base+2,2**521*3**105*5**32):
            s=extend(V,A,p,d)
            assert s and s.denominator==d and l<=s<=h
    return kind,res.get('D',0),sorted(small) if kind=='finite' else []
for v,a in [([4,6,13],[1,2,3]),([1,2],[1,2]),([1,5],[1,5]),([4,6,13],[1,1,3]),([3,6],[3,6])]:
    print(v,a,case(v,a))
counts=Counter()
for a in combinations_with_replacement(range(1,7),2):
    for v in [[1,2],[2,5],[4,7],[2,13],[1,9]]:
        kind,D,_=case(v,a)
        counts[kind]+=1
        if kind=='cofinite' and D:counts['second_needed']+=1
print('spectrum controls',dict(counts))

V=[12782735067,52956711763,74098394437,96015415931,118158868381,129859329600]
A=[1,4,6,8,9,10]
print("cofinite via dyadic",case([1,7],[1,5]),flush=True)
from gate20 import solve
r=spectrum(V,A)
assert r['kind']=='cofinite' and r['D']==2048 and verify(V,A,2048,r['dyadic'])
print('R19 spectrum',r['kind'],r['free']['s'],interval(A,r['free']['J']),r['dyadic']['s'],interval(A,r['dyadic']['J']),flush=True)
p=solve(V,A,7)
assert interval(A,p['J'])==(F(4,7),F(41,70))
for d in [240100,240101,10**1000,2**4096,6**400]:
    u=extend(V,A,p,d)
    assert u.denominator==d and verify(V,A,d,dict(p,s=u))
    print('R19 same t',p['t'],'d bits',d.bit_length())

