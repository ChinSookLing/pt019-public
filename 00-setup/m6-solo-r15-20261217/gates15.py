"""PT-019, A00, 2026-12-17. Exact sufficient rules. None means no certificate here.
These functions make no claim that every input is covered. No third-party packages.
"""
from fractions import Fraction as F
from math import gcd

def folded(v, a, d):
    return min(a*v % d, -a*v % d)

def safe(V, t):
    a, d = t.numerator, t.denominator
    return 0 < a < d and all((len(V)+1)*folded(v,a,d) >= d for v in V)

def order(v, D):
    return D//gcd(D,v)

def finish(V, t):
    t = t % 1
    if not safe(V,t):
        raise ArithmeticError("certificate failed")
    return t

def product_step(V, D):
    """Given one proposed D, preserve small effective orders and move W."""
    if not V or D<2 or any(type(v) is not int or v==0 for v in V):
        raise ValueError('nonempty nonzero integers, D >= 2')
    V=sorted(map(abs,V))
    n=len(V)+1
    W=V[-1]
    if W%D or not all(2<=order(v,D)<=n//2 for v in V[:-1]):
        return None
    return finish(V,F(1,D)+F(1,n*W))

def structure(V):
    """Only R13 second type, N>=15, missing the two R14 speeds."""
    if any(type(v) is not int or v==0 for v in V):
        raise ValueError('nonzero integer speeds')
    v=tuple(sorted(map(abs,V)))
    n=len(v)+1
    if n<15 or len(set(v))!=len(v):
        return None
    X=v[:-3]; x,y,W=v[-3:]
    if not (W*(y-x)<=x*y and (3*n-2)*x*y<2*W*(x+y)<4*(n-1)*x*y):
        return None
    if any(W%(n*z)==0 for z in (x,y)):
        return None
    if any(all(z%(n*u) for z in (x,y,W)) for u in X):
        return None
    if any(W in (n*u,2*n*u) for u in X):
        return None
    A=2*n*n+1
    fast=tuple(u for u in X if A*u>=W)
    slow=tuple(u for u in X if A*u<W)
    return v,F(A,n*W),fast,slow

def floor_sum(k, m, a, b):
    """Sum of floor((a*j+b)/m) for 0<=j<k. m>0. Signed a and b."""
    z=0
    while True:
        q,a=divmod(a,m)
        z+=q*(k*(k-1)//2)
        q,b=divmod(b,m)
        z+=q*k
        y=a*k+b
        if y<m:
            return z
        k,b=divmod(y,m)
        a,m=m,a

def veto_prefix(v,n,t,P,k):
    """Count failure occurrences, including repeated vetoes by different speeds."""
    a,d=t.numerator,t.denominator
    m=d*P
    h=(m-1)//n
    return (floor_sum(k,m,v*d,v*a*P+h)
            -floor_sum(k,m,v*d,v*a*P-h-1))

def shifts(V,t,P):
    """Generic gate. V may contain signs and repetitions. 1<=P. t is rational."""
    if not V or P<1 or any(type(v) is not int or v==0 for v in V):
        raise ValueError('invalid input')
    n=len(V)+1
    t=F(t)
    a,d=t.numerator,t.denominator
    fixed_bad=sum(n*folded(v,a,d)<d for v in V if v%P==0)
    mobile=[v for v in V if v%P]
    def count(k):
        return fixed_bad*k+sum(veto_prefix(v,n,t,P,k) for v in mobile)
    c=count(P)
    if c>=P:
        return None,c,0
    lo,hi,left,right=0,P,0,c
    steps=0
    while hi-lo>1:
        mid=(lo+hi)//2
        z=count(mid)
        if z-left<mid-lo:
            hi,right=mid,z
        else:
            lo,left=mid,z
        steps+=1
    if right!=left:
        raise ArithmeticError('vetoes still present')
    return finish(V,t+F(lo,P)),c,steps

def trial(V):
    data=structure(V)
    if data is None:
        return None
    v,s,H,B=data
    P=gcd(v[-1],*H)
    if not B:
        return finish(V,s),P,None,0  # direct certificate, no grid count
    t,c,z=shifts(V,s,P)
    return t,P,c,z

def select15(V):
    """Small deterministic menu. None is not an impossibility certificate."""
    v=tuple(V)
    if not v or any(type(u) is not int or u==0 for u in v):
        raise ValueError('nonempty list of nonzero integer speeds')
    g=gcd(*v)
    U=tuple(abs(u)//g for u in v)
    n=len(U)+1
    b=n//2
    for D in (15,b*(b-1)):
        if D>=2:
            t=product_step(U,D)
            if t is not None:
                return finish(v,t/g)
    r=trial(U)
    if r is not None and r[0] is not None:
        return finish(v,r[0]/g)
    return None
