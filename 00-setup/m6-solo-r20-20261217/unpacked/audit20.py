"""Bounded brute force as TEST only; does not implement the construction."""
import random,math
from fractions import Fraction as F
from gate20 import solve,unit,fresh
from cert20 import verify,loads,dumps
from math import gcd
if not __debug__: raise RuntimeError
rng=random.Random(20261217)
def exists(V,A,d):
    n=len(V)+1;q=len(set(A))+1
    # First child-safe point of each possible lap cell is on a left edge.
    if d is None: candidates=(F(q*j+1,q*a) for a in set(A) for j in range(a))
    else: candidates=(F(k,d) for k in range(1,d) if gcd(k,d)==1)
    for s in candidates:
        if any(q*min((a*s)%1,(-a*s)%1)<1 for a in A):continue
        J=[int(a*s) for a in A]
        L=max(F(n*j+1,n*v) for j,v in zip(J,V))
        if all(1<=n*(v*L-j)<=n-1 for v,j in zip(V,J)):return True
    return False

st=fresh();ct=bad=0
for _ in range(10000):
    D=rng.randrange(1,5000);h=rng.randrange(-2000,2000);w=rng.randrange(-100,101)
    lo=rng.randrange(-100,101);hi=lo+rng.randrange(-1,45)
    target=F(rng.randrange(-400,401),rng.randrange(1,10))
    val,cert=unit(h,w,D,lo,hi,target,st)
    direct=min((k for k in range(lo,hi+1) if gcd(h+w*k,D)==1),
               key=lambda k:(abs(k-target),k),default=None)
    assert val==direct,(D,h,w,lo,hi,target,val,direct)
    ct+=1;bad+=int(val is None)
print("unit controls",ct,"empty",bad,"refines",st['refines'],"maxblocks",st['blocks'],flush=True)

def tags(cert,counts):
    kind=cert[0]
    counts[kind]=counts.get(kind,0)+1
    if kind=='split':
        for c in cert[-1].values():tags(c,counts)
    if kind=='line' and cert[1]:counts['line_sieve']=counts.get('line_sieve',0)+1
count={};tag={};allct=0
for n,trials in [(2,30),(3,85),(4,70),(5,20),(6,3)]:
    for i in range(trials):
        V=sorted(rng.choices(range(1,30),k=n-1))
        if i%2:A=[(2*v+V[0])//(2*V[0]) for v in V]
        else:A=rng.choices(range(1,12),k=n-1)
        for d in (None,rng.randrange(2,31)):
            ans=solve(V,A,d)
            assert verify(V,A,d,loads(dumps(ans)))
            yes=exists(V,A,d)
            assert yes==('t' in ans),(V,A,d,ans)
            if not yes:tags(ans['empty'],tag)
            key=('free' if d is None else 'fixed','yes' if yes else 'empty')
            count[key]=count.get(key,0)+1
            allct+=1
    print('through N',n,'total',allct,'results',count,flush=True)
print('empty proof nodes',tag)

