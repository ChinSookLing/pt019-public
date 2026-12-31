"""PT-019 Q289 NEON2 | exact local checks. No exhaustive search over velocity inputs."""
from math import gcd,prod
from fractions import Fraction as Q
from itertools import combinations
if not __debug__: raise RuntimeError("assertions required")

def norm(x):
    return abs(x-round(x))
def F(V,t):
    return min(norm(v*t) for v in V)

N=32
A={2,3,4,6}
D={18,20,21,22,24,26,27,28,30}
W=(set(range(1,33))-(A|D))|{42,44,48,52,54,56,59,60,61}
V=W|{33,34,35}
assert len(W)==28 and len(V)==31 and gcd(*V)==1
assert all(any(v%q==0 for v in V) for q in range(2,33))
assert all(F(V,Q(1,b))==0 for b in D)
assert len({v for v in V if v>48 and v%6==0})==2
print("A00 completion",sorted(V))
for a in sorted(A):
    for j in range(1,a):
        if gcd(j,a)!=1:continue
        for h in (Q(1,64), Q(1,64)+Q(1,8*32**2)):
            t=(j+h)/a
            block=[v for v in V if norm(v*t)<Q(1,32)]
            assert block==[61 if a==2 or j==a-1 else 59]
            print("blocked",a,j,t,block,F(V,t))
assert F(V,Q(391,10752))==Q(65,1792)
assert F(V,Q(35,69))==Q(4,69)
pool=set(range(33,62))-W
assert {v for v in pool if norm(v*Q(391,10752))<Q(65,1792)}=={55}
assert F(W|pool,Q(35,69))==Q(4,69)
print("Neon witness",F(V,Q(391,10752)),"A00 uniform witness",F(W|pool,Q(35,69)))
pairs=[(42,17,-2,5),(60,61,-1,1),(54,11,-1,5),(48,19,2,-5),
       (56,5,1,-11),(52,35,-2,3),(12,13,-1,1),(34,33,1,-1),
       (32,31,1,-1),(10,9,1,-1),(44,15,-1,3),(59,29,1,-2),
       (16,7,-3,7),(8,25,-3,1),(14,23,5,-3)]
assert sorted(z for x,y,_,_ in pairs for z in (x,y))==sorted(V-{1})
assert all(a*x+b*y==1 and abs(a)+abs(b)<=12 for x,y,a,b in pairs)
assert all(v//5+v%5 <=16 for v in V)
print("15 disjoint pairs: OK")
assert gcd(39,12)==3
assert norm(11*(7+Q(1,66))/26)==Q(5,156)>Q(1,33)
assert Q(391,10752)>Q(65,1792) and Q(391,10752)<Q(7,192)
print("Odd-lift converse fails at (33,13,11)")

# Exact bounds in the paper. Here b is a prospective missing label, not a row count.
def phi(b):
    return sum(gcd(k,b)==1 for k in range(1,b+1))
for b in range(18,200,2):
    e0=(b+5)//6
    e1=(2*e0+2)//3
    if b%3==0:
        assert phi(b)>e0+1
    elif b==20:
        assert phi(b)>e1+1+3
    else:
        assert phi(b)>2*(e1+1)
for b in range(17,200):
    if b%2==0:
        if b%3:
            # Count odd co-owners in the widest anchored interval using event endpoints.
            for t in range(3*b//2+1,2*b):
                assert 2*sum(gcd(3*y,b)==1 for y in range(t//2+1,(2*t-1)//3+1))<=phi(b)
    else:
        for t in range(max(32,3*b//2+1),2*b):
            assert sum(gcd(6*b,x)==1 for x in range(2*t-b,3*t-2*b))>=2
print("Local arithmetic bounds b=17..199: OK")
C=Q(7,6)*Q(21,20)*Q(43,42)/(1-Q(1,110)-Q(1,20))
assert C==Q(3311,2484)<Q(4,3)
assert Q(300,8)-Q(11,2)>Q(300,18)+Q(8,3)+Q(4,3)*5
print("Euler product cap",C,"large N comparison OK")

def chain(n):
    q=next(q for q in range(n+4,n+8) if gcd(q,6)==1)
    pairs=[]
    for x in [q-3,q+3]:
        d=x//2
        if d%2:
            v=2*d-2 if 2*d>n+2 else 2*d+2
            assert v-d<2*(n-d)<=v and n<v and v+d<2*n-3 and 4*(v//4)==v
            assert gcd(v,d)==1 and v+2*d>=2*n
            d=v//2
        assert n<2*d<=n+10 and d%2==0
        v=2*d+1 if 2*d==n+1 else (2*d-3 if (n,d)==(34,22) else 2*d-1)
        assert v-d<2*(n-d)<=v and n<v and v+d<2*n-3 and gcd(v,d)==1 and v+2*d>=2*n
        pairs.append((x//2,d,v,v+d))
    return (q,pairs)
for n in [32,33,34,35,36,37,38,39,40,41,42,43,44,60,61,101,347,10000,10**35+1]:
    print("End cases",n,chain(n))
print("ALL OK")
