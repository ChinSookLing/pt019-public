from fractions import Fraction as Fr
from math import gcd
from functools import reduce
import random
def fold(v,t): x=(v*t)%1; return min(x,1-x)
def mm(V,t): return min(fold(v,t) for v in V)
def strict(V,N,Dmax):
    for D in range(2,Dmax+1):
        for a in range(1,D//2+1):
            if gcd(a,D)==1 and mm(V,Fr(a,D))>Fr(1,N): return Fr(a,D)
    return None
# §6 family exact witness
for r in (4,5,8):
    N=20*r; dele={N+4+4*i for i in range(4*r+1)}; ev=[x for x in range(2,2*N+1,2) if x not in dele]
    pool=list(range(1,8*r,2))+list(range(32*r+1,40*r,2))
    for mix in (0,0.5,1):
        k=int(4*r*mix); odds=pool[:4*r-k][:4*r-k]
        odds=[x for x in range(1,8*r,2)][:4*r-k]+[x for x in range(32*r+1,40*r,2)][:k]
        V=ev+odds; s=N+4; z=s//2-1
        print('r',r,'mix',mix,'rows',len(V)==N-1,'o',len(odds)==N//5,'gcd1',reduce(gcd,V)==1,'z^2=1',z*z%s==1,'M at z/s >1/N',mm(V,Fr(z,s))>Fr(1,N),'all q|',all(any(v%q==0 for v in V) for q in range(2,N+1)))
# §5.2 15 vs 12, s=4 sequences
for N in (10,11):
    print(N,[[b for b in range(N-1,2*N+1) if b%4==c and 2*b>2*N-4] for c in (1,3)])
# random tests of (M1): N/8<o<=N/5
random.seed(7); tests=fails=0
for N in range(9,26):
    for _ in range(25):
        o=random.randint(N//8+1,N//5) if N//5>N//8 else None
        if not o: continue
        V=random.sample(range(1,2*N,2),o)+random.sample(range(2,2*N+1,2),N-1-o)
        tests+=1
        if strict(V,N,8*N) is None: fails+=1; print('NO strict ≤8N',N,sorted(V))
print('random M1 tests',tests,'no-witness',fails)
