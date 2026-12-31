from fractions import Fraction as F
from math import gcd,lcm
from random import Random
from collections import Counter
import sys
sys.path.insert(0,'src')
import gates15 as g
rng=Random(151617)
c=Counter()
def good(v,t,n):
    r=(v*t)%1
    return F(1,n)<=r<=1-F(1,n)
def check_grid(V,s,P):
    n=len(V)+1
    rows=[sum(not good(v,s+F(k,P),n) for v in V) for k in range(P)]
    t,total,steps=g.shifts(V,s,P)
    assert total==sum(rows)
    assert (t is not None)==(total<P)
    if t is not None:
        assert all(good(v,t,n) for v in V)
        assert (t-s)*P%1==0
    for v in V:
        k=rng.randrange(P+1)
        assert g.veto_prefix(v,n,s,P,k)==sum(not good(v,s+F(j,P),n) for j in range(k))
        c['prefix']+=1
    c['grid']+=1
    c['overcount_miss']+=int(total>=P and 0 in rows)
for _ in range(12000):
    k=rng.randrange(0,100); m=rng.randrange(1,200); a=rng.randrange(-10000,10001); b=rng.randrange(-10000,10001)
    assert g.floor_sum(k,m,a,b)==sum((a*j+b)//m for j in range(k))
    c['floor_sum']+=1
for _ in range(2000):
    n=rng.randrange(2,21); V=[rng.choice((-1,1))*rng.randrange(1,1000) for j in range(n-1)]
    check_grid(V,F(rng.randrange(-200,201),rng.randrange(1,101)),rng.randrange(1,81))
for n in range(15,101):
    for b in sorted({0,1,((n-1)//2-2)//2,(n-1)//2-2}):
        L=lcm(*range(1,n+1)); C=n**3*L*37; M=8*C*L; W=n*M;x=9*M//8+1;y=x+1
        V=tuple(range(1,b+1))+tuple(sorted(M//i for i in range(3,n-1-b)))+(x,y,W)
        assert len(V)==n-1
        s=F(2*n*n+1,n*W)
        assert [v for v in V if not good(v,s,n)]==list(range(1,b+1))
        P=gcd(W,*V[b:-3]); assert P%C==0
        if b:
            # independently count open arc lattice points on each translated orbit
            total=0
            for v in V:
                E=P//gcd(P,v); center=-v*s*E; rad=F(E,n)
                lo=center-rad; hi=center+rad
                count=-((-hi.numerator)//hi.denominator)-1-lo.numerator//lo.denominator
                total+=count*(P//E)
            t,tally,steps=g.shifts(V,s,P)
            assert total==tally<P and all(good(v,t,n) for v in V)
        c['family_intermediate']+=1
# exact threshold equality at N=15, and all N through 10000
for n in range(15,10001):
    assert F(4)*(2*n+F(1,n))/(3*n-4)<=3-F(1,n)
    c['constant']+=1
# R16 release example: exhaustive 13 grid verification
M=360360; V=(1,)+tuple(M//i for i in range(13,2,-1))+(405405,405406,16*M)
s=F(57,10250240)
assert gcd(V[-1],*V[1:-3])==1
assert gcd(V[-1],*(v for v in V[1:-3] if v!=27720))==13
rows=[sum(not good(v,s+F(k,13),16) for v in V) for k in range(13)]
assert sum(rows)==4 and rows[1]==0
print('release13 votes',rows)
# R17 simple overlap correction and proof of strict endpoint counts
assert [sum(not good(v,F(k,4),4) for v in (1,2,3)) for k in range(4)]==[3,0,1,0]
print(sorted(c.items()))
