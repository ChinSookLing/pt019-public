"""Finite upper bounds for ARCS (9),(16) from SWEEP-SPLIT, N=10."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
N=10
def units(n):
    return [i for i in range(n) if gcd(i, n) == 1]  # U_1={0}


def fold(a, d):
    return min(a % d, -a % d)


def factors(n):
    f = {}
    i = 2
    while i*i <= n:
        while n % i == 0:
            f[i] = f.get(i, 0) + 1
            n //= i
        i += 1
    if n > 1:
        f[n] = 1
    return f


def divisors(n):
    ds = [1]
    for p, e in factors(n).items():
        ds += [x*p**j for x in ds for j in range(1, e+1)]
    return ds


def cost(V,P):
    by={}
    low=min((v for v in V if v%P==0),default=None)
    for v in V:
        if v%P:
            by.setdefault(fold(v,P),[]).append(v if v%P<=(-v)%P else -v)
    return sum(min(F(1), F(2,N)+F(gcd(r,P),P)+
                   (F(max(g)-min(g),N*low) if low else 0)) for r,g in by.items())
def table16(V):
    end=2*V[N//2-1]
    prices=[(cost(V,P),P) for P in range(2,end+1)]
    # Cost is capped at one separately for each class, never capped for their sum.
    print(" (16) last P",end,"min",min(prices)[0],"at",min(prices)[1])
    assert min(prices)[0]>=1
    return min(prices)
def arc_top(h):
    u,W=min(h),max(h)
    L=F(0)
    for q in range(1,(N+1)//2):
        r=0
        while True:
            length=F(N*(r+1)-q,N*W)-F(N*r+q,N*u)
            if length<=0: break
            L+=2*len(units(q))*length/q
            r+=1
    return L
def table9(V):
    # Enlarge to the tightest possible actual band and include all q<N/2.
    # For nonempty arcs J>=2, hence a lower bound on the outside cost.
    r=[]
    for size in range(5,10):
        for H in combinations(V,size):
            for G in divisors(gcd(*H)):
                L=arc_top([v//G for v in H])
                charge=F(2,N)*sum(min(1,F(2*gcd(v,G),v)) for v in V if v not in H)
                assert L==0 or L<=charge
                r.append((L,charge,H,G))
    print(" (9) pairs H,G",len(r),"L upper max",max(r)[0])
    return max(r)[0]
