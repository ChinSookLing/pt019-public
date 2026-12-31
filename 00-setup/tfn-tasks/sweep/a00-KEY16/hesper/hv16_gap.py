"""A03 informative (not a claim check): for the KEY-16 wall W(T), which other grids N*m pass?
Splits m coprime to N (outside T's divisors) vs m sharing a factor with N; and least passing denominator d."""
from math import gcd
def lcml(T):
    q=1
    for t in T: q=q*t//gcd(q,t)
    return q
def build(N,q):
    h=N//2; return [N,1]+[2*q*i for i in range(1,h-1)]+[N+2*q*j for j in range(1,h)]
def ok(N,W,k,d):
    return all(N*min(k*v%d,d-k*v%d)>=d for v in W)
def grid(N,W,d): return any(ok(N,W,k,d) for k in range(1,d))
for N,T in [(6,(5,7)),(6,(5,7,11,13)),(8,(3,5,7)),(8,(3,5,7,11)),(10,(3,7,9)),(12,(5,7,11))]:
    q=lcml(T); W=build(N,q)
    cop=[m for m in range(2,60) if gcd(m,N)==1 and q%m and grid(N,W,N*m)]
    sh=[m for m in range(2,60) if gcd(m,N)>1 and grid(N,W,N*m)]
    least=next(d for d in range(2,10**6) if grid(N,W,d))
    print(f"N={N} T={T} q={q}: coprime m<60 (not dividing q) passing N*m: {cop[:12]}; shared-factor m<60 passing: {sh[:12]}; least passing d={least}")
