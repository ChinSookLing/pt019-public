from fractions import Fraction as F
from math import prod,gcd
primerange=lambda a,b:[p for p in range(a,b) if all(p%q for q in range(2,int(p**.5)+1))]
P=list(primerange(31,240)); print(len(P), 280*prod(P)>38**56, 38**7)
def fold(z,D): z%=D; return min(z,D-z)
def ok(v,a,D,N,strict=False):
    return all((N*fold(a*x,D)>D) if strict else (N*fold(a*x,D)>=D) for x in v)
v=(1,2,3,4,5,7,8,12)
print('9*31 strict any:',any(ok(v,a,279,9,True) for a in range(1,279)), 'weak any:',any(ok(v,a,279,9) for a in range(1,279)))
print('148/837',ok(v,148,837,9,True), min(9*fold(148*x,837)-837 for x in v))
for v,t in [((38,76,114,152,190,266,304,381),F(92,837)),((1,2,3,4,5,6,7,6704),F(298,2511)),((1,3,6,9,12,15,18,21),F(3,8)),((1,2,3,4,5,6,7,8),F(1,9))]:
    a,D=t.numerator,t.denominator; print(v[-1],t,min(9*fold(a*x,D)-D for x in v), min(F(fold(a*x,D),D) for x in v)>=F(80,717))
print(F(80,717)-F(1,9), F(1,336)-F(1,558)>F(1,2151), F(1,480)-F(1,482))
# 80/717 vs best non-AP brute small
import itertools
