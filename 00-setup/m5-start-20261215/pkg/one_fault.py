"""PT-019 · Experimental local repair. Pure integer and rational arithmetic.
A return value of None is a local MISS only. No claim about the conjecture.
"""
from fractions import Fraction as F
from math import gcd

def speeds(V):
    v = tuple(V)
    if not v or any(type(x) is not int or not x for x in v):
        raise ValueError("expected one or more nonzero integer speeds")
    return tuple(map(abs, v))

def distance(x):
    return min(x % 1, (-x) % 1)

def valid(W,t):
    a,d=t.numerator,t.denominator
    return 0<a<d and all((len(W)+1)*min(a*w%d, -a*w%d)>=d for w in W)

def mass(W,t):
    # Integral from 0 to t of the count of distances strictly below 1/n.
    n=len(W)
    ans=F(0)
    for w in W:
        z=w*t
        q=z//1
        u=n*(z-q)
        ans+=(2*q+min(1,u)+max(0,u-(n-1)))*F(1,n*w)
    return ans

def near(V):
    W=speeds(V)
    n=len(W)
    if n==1: return F(1,2*W[0])
    if n==2: return F(1,2*W[0])
    m=max(W)
    L,R=F(1,n*m),F(1,2)
    A=mass(W,L)
    # Keep a subinterval whose mean bad count is strictly below 2.
    while (R-L)*n*m*m >= 1:
        H=(L+R)/2
        C=mass(W,H)
        if C-A < 2*(H-L):
            R=H
        else:
            L,A=H,C
    # At most one distinct interior boundary. Find it by two floors per speed.
    cuts={L,R}
    for w in W:
        for sign in (-1,1):
            q=(w*L-F(sign,n))//1+1
            t=F(n*q+sign,n*w)
            if L<t<R: cuts.add(t)
    if len(cuts)>3:
        raise ArithmeticError("boundary separation")
    cuts=sorted(cuts)
    for l,r in zip(cuts,cuts[1:]):
        t=(l+r)/2
        if sum(n*distance(w*t)<=1 for w in W)<=1:
            return t
    raise ArithmeticError("mean invariant")

def repair(V,t):
    """Try continuous repair, then a translation locking all other phases."""
    W=speeds(V)
    if not isinstance(t,(int,F)): raise TypeError("use Fraction")
    t=F(t)%1
    N=len(W)+1
    if N==2: return 'single', F(1,2*W[0])
    bad=[i for i,w in enumerate(W) if N*distance(w*t)<1]
    if not bad: return 'already',t
    if len(bad)>1: raise ValueError("more than one unsafe speed")
    j=bad[0]
    b=W[j]
    h=(b*t+F(1,2))//1
    others=W[:j]+W[j+1:]
    L=max(F(N*((w*t)//1)+1,N*w) for w in others)
    R=min(F(N*((w*t)//1)+N-1,N*w) for w in others)
    for z in (F(N*h-1,N*b), F(N*h+1,N*b)):
        if L<=z<=R:
            if not valid(W,z): raise ArithmeticError("local check")
            return 'slide',z
    g=gcd(*others)
    c=gcd(g,b)
    m=g//c
    if m>1:
        # Place the last phase nearest 1/2 in its m-point coset.
        a=(m*(F(1,2)-(b*t)%1)+F(1,2))//1
        k=(a*pow(b//c,-1,m))%m
        z=(t+F(k,g))%1
        if valid(W,z): return 'jump',z
    return 'MISS',None

if __name__=='__main__':
    V=(1,3,4)
    print('continuous obstruction', V, F(1,8), repair(V,F(1,8)))
    print('another valid time', F(5,12),valid(V,F(5,12)))
    for V in ((1,3,4),(2,3,4,5,6,7,16),(-1,2,4,8,16,32,64)):
        t=near(V)
        print(V,t,repair(V,t))
