from fractions import Fraction as F
from math import gcd, lcm,isqrt
from random import Random
from collections import Counter
rng=Random(1313)
c=Counter()
def audit(V,h):
    N=len(V)+1; X=V[:-3]; x,y,W=V[-3:]
    assert 5<=h<=N-3 and h!=6 and len(set(V))==N-1 and list(V)==sorted(V)
    assert 2*W>h*y and W<=N*x and W*(y-x)<=x*y
    assert all(u%h and any(A%(N*u)==0 for A in (x,y,W)) for u in X)
    if x%h and y%h:
        t=F(1,h)+(F(1,N*W) if W%h==0 else 0); branch='W' if W%h==0 else 'grid'
    else:
        r=1
        if x%h in (1,h-1) or y%h in (1,h-1):
            # Independently choose a coprime residue avoiding +/-1, not author's formula.
            r=next(j for j in range(2,h) if gcd(j,h)==1 and j not in (1,h-1))
        assert gcd(r,h)==1 and all((r*v)%h not in (1,h-1) for v in (x,y))
        sign=1 if 2*((W*r)%(N*h))<=N*h else -1
        t=F(r,h)+F(sign,N*x)
        frac=W*t-int(W*t)
        step=min(frac,1-frac)<F(1,N)
        if step:t+=F(2*sign,N*W)
        branch=('+' if sign==1 else '-')+str(int(step))
        if 2*((W*r)%(N*h))==N*h:c['tie']+=1
    assert 0<t<1
    distances=[min((v*t)%1,(-v*t)%1) for v in V]
    assert min(distances)>=F(1,N),(V,h,t)
    c[branch]+=1;c['total']+=1;c['equality']+=min(distances)==F(1,N)
# Generate all three anchors from independent multiples, rather than only W=N*M.
for _ in range(18000):
    N=rng.randrange(9,35); h=rng.choice([j for j in range(5,N-2) if j!=6]); M=rng.choice([60,120,180,360,420,840,1260,2520,5040]); W=N*M
    x=rng.randrange(M+1, max(M+2,2*W//h)); y=x+rng.randrange(1,max(2,x*x//W+1))
    if not (x<y<W and 2*W>h*y and W<=N*x and W*(y-x)<=x*y):continue
    U=set()
    for A in (x,y,W):
        if A%N:continue
        a=A//N
        for d in range(1,isqrt(a)+1):
            if a%d==0:U.update((d,a//d))
    U=sorted(u for u in U if u%h and u<x)
    if len(U)<N-4:continue
    V=tuple(sorted(rng.sample(U,N-4)))+(x,y,W);audit(V,h)
# Unbounded family with nontrivial multipliers, exact arithmetic.
for h in range(7,201):
    if any(h%d==0 for d in range(2,isqrt(h)+1)):continue
    N=h+3
    for mult in (1,2,10**80+1,10**120+3):
        if mult%h==0:continue
        M=lcm(*(j for j in range(2,N+1) if j!=h))*mult
        x=h*((7*M+6*h-1)//(6*h));y=x+1;W=N*M
        audit(tuple(range(1,h-1))+(M,x,y,W),h)
print(sorted(c.items()))
# Residue selection formula independent checks.
for h in range(5,10001):
    if h==6:continue
    r=2 if h%2 else h//2-(1 if h%4==0 else 2)
    assert gcd(r,h)==1 and 2<=r<=h-2
print('residue formula checks',9995)
