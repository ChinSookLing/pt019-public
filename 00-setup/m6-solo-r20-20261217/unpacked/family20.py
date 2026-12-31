"""Analytic family controls and live R19 integration. Exhaustive checks only in this TEST."""
from forge20 import forge,models,odd,old
from fractions import Fraction as F
from math import gcd
if not __debug__:raise RuntimeError
def direct(V,t):
    a,b=t.numerator,t.denominator
    return 0<a<b and all(1<=v*t%1*(1+len(V))<=len(V) for v in V)
def full(V):
    n=len(V)+1
    A,O=models(V)
    assert A==tuple(range(1,n))
    assert direct(O,F(1,2))
    assert direct(V,odd(V)) and direct(V,F(1,2*V[0]))
    assert gcd(*V)==1
    checks=0
    for b in range(1,n):
        if gcd(b,n)>1:continue
        j=[i*b//n for i in A]
        t=max(F(n*x+1,n*v) for x,v in zip(j,V))
        assert not all(1<=n*(v*t-x)<=n-1 for v,x in zip(V,j))
        checks+=1
    return checks
pairs=sets=0
for n in range(6,111,2):
    for u,c in [(5,2),(7,3),(101,39),(2**256+1,(2**256+1)*2//5)]:
        V=[u]+[i*u+(1 if i%2 else -c) for i in range(2,n)]
        pairs+=full(V);sets+=1
for u in range(4,122,2):
    pairs+=full([u,3*u//2,3*u+1]);sets+=1
print("round-template obstructions",sets,"unit children excluded",pairs,"direct and odd lifts",sets)
U=(12782735067,52956711763,74098394437,96015415931,118158868381,129859329600)
assert old(U)[0] is None
t,name,_=forge(U)
assert name=='round' and direct(U,t)
print('R19 old None, R20',name,t)
for V in ([5,17,20,24],[-3],[-100,200,-300,300],[1,3,16],[-3*v for v in U]+[3*U[0]]):
    t,name,_=forge(V)
    assert direct(V,t)
    print('integration',len(V)+1,name,t)
assert direct([5,17,20,24],F(2,15))
print('double miss direct 2/15')

