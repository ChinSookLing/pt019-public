"""PT-019 R9. Boolean answers are about specified phase windows only."""
from fractions import Fraction as F
from math import gcd, lcm, isqrt
from decide import box, fresh
def norm(x):
    return min(x%1,(-x)%1)
def good(V,t,N):
    a,d=t.numerator,t.denominator
    return 0<a<d and all(N*min(a*x%d,-a*x%d)>=d for x in V)
def scale(d,n):
    # ceil(sqrt(n)/d), rational d>0
    a=d.numerator;b=d.denominator
    return 1+isqrt((n*b*b-1)//(a*a))
def widths(N):
    n=N-2
    return 2*scale(F(1,N*(N-1)),n)-2
def tube(V,intervals):
    # intervals allowed to cross zero; no wrapping case split
    assert len(V)==len(intervals)>0 and all(u>0 for u in V)
    assert all(l<=h and h-l<1 for l,h in intervals)
    D=lcm(*(x*t.denominator for x,row in zip(V,intervals) for t in row))
    lo=[int(l*D) for l,h in intervals];hi=[int(h*D) for l,h in intervals]
    stats=fresh()
    value,neg=box(V,D,lo,hi,stats)
    if value is None:return None,stats
    t=F(value[0],D)
    assert all(((v*t-l)%1)<=h-l for v,(l,h) in zip(V,intervals))
    return t,stats

def joint(A,B,a,b):
    A=tuple(map(abs,A));B=tuple(map(abs,B))
    assert A and B and good(A,a,len(A)+1) and good(B,b,len(B)+1)
    V=A+B;N=len(V)+1
    c=[v*a%1 for v in A]+[v*b%1 for v in B]
    radii=[norm(x)-F(1,N) for x in c]
    t,stats=tube(V,[(x-d,x+d) for x,d in zip(c,radii)])
    if t is not None:assert good(V,t,N)
    return t,stats

def demand(B,w,s):
    B=tuple(map(abs,B)); w=abs(w)
    N=len(B)+2
    assert N>=4 and w and good(B,s,N-1)
    d=tuple(norm(u*s)-F(1,N) for u in B)
    z=F(1,N)-norm(w*s)
    return B,w,N,d,z
def lift(B,w,s,x):
    B,w,N,d,z=demand(B,w,s)
    assert all(norm(u*x)<=r for u,r in zip(B,d)) and norm(w*x)>=z
    for t in ((s+x)%1,(s-x)%1):
        if good(B+(w,),t,N):return t
    raise ArithmeticError("no valid lift")
def guard(B,w,s):
    B,w,N,d,z=demand(B,w,s)
    if z<=0:
        assert good(B+(w,),s,N)
        return s,F(0),fresh()
    x,stats=tube(B+(w,),[(-r,r) for r in d]+[(z,1-z)])
    if x is None:return None,None,stats
    return lift(B,w,s,x),x,stats

def rel(B,w,d):
    # Exact bounded representation using the signed frequency box.
    # Retain one predecessor per sum. Exponential in the dimension.
    bounds=tuple(2*scale(x,len(B))-2 for x in d)
    assert all(x>0 for x in B)
    order=sorted(range(len(B)),key=lambda i: bounds[i])
    D={0:()}
    for i in order[:-1]:
        v=B[i];a=bounds[i]
        new={}
        for y,k in D.items():
            for j in range(-a,a+1):
                new.setdefault(y+j*v,k+(j,))
        D=new
    i=order[-1]
    for y,k in D.items():
        q,r=divmod(w-y,B[i])
        if not r and abs(q)<=bounds[i]:
            result=[0]*len(B)
            for ix,b in zip(order,k+(q,)):result[ix]=b
            assert sum(x*y for x,y in zip(B,result))==w
            return tuple(result)
    return None
