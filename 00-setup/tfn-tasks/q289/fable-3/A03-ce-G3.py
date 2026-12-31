from fractions import Fraction as F
from math import gcd, lcm
from functools import reduce
def d(x): x%=1; return min(x,1-x)
def safe(V,N,t): return all(d(v*t)>=F(1,N) for v in V)
def lattice(V,N):
    for Q in range(2,2*N+1):
        for k in range(1,Q):
            if gcd(k,Q)==1 and safe(V,N,F(k,Q)): return (k,Q)
def G3(V,N):
    for Q in range(2,2*N+1):
        Fr=[v for v in V if v%Q==0]; S=[v for v in V if v%Q]
        if not Fr: continue
        g=reduce(gcd,Fr)
        for k in range(1,Q):
            if gcd(k,Q)!=1: continue
            p=[F((v*k)%Q,Q) for v in S]
            if any(x<F(1,N) or x>1-F(1,N) for x in p): continue
            Lp=min((1-F(1,N)-x)/v for x,v in zip(p,S)); Lm=min((x-F(1,N))/v for x,v in zip(p,S))
            if 2*g*max(Lp,Lm)>=1: return (k,Q)
found=[]
for N in range(8,15):
    T=lcm(*range(1,2*N+1))
    base=list(range(1,N-2))
    for a in range(1,4):
      for b in range(1,2*N):
        V=base+[T,a*T+b]
        if len(set(V))!=N-1: continue
        if lattice(V,N) or G3(V,N): continue
        found.append((N,a,b))
print(len(found),found[:10])
