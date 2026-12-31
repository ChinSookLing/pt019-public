from fractions import Fraction as F
from math import lcm
import random
def d(x): x%=1; return min(x,1-x)
def ok(V,N,t): return all(d(v*t)>=F(1,N) for v in V)
# 3.1 with small surrogate T (only safety claim, any T>=? uses T multiple of N and >2(N)?)
N=16; T=lcm(*range(1,200))*N
print("3.1 safe:",ok(list(range(1,N-1))+[T],N,F(T+2,N*T)))
# §4 alt branch: T>=N(N-2) => a safe time exists in I
random.seed(3); bad=0
for _ in range(300):
    N=random.randint(4,30); T=random.randint(N*(N-2),N*(N-2)*50)
    V=list(range(1,N-1))+[T]; lo=F(1,N); hi=F(N-1,N*(N-2))
    # candidate times: endpoints of T's safe arcs within [lo,hi]
    cands=[lo,hi]+[F(k*N+s,N*T) for k in range(T+1) for s in (1,-1) if lo<=F(k*N+s,N*T)<=hi]
    if not any(ok(V,N,c) for c in cands): bad+=1
print("alt branch fails:",bad)
