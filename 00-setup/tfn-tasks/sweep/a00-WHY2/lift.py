"""Exact integer selection for a specified core and optional overlap credits.
run N g U W with Python functions. Inputs U and W are positive speeds.
The original list consists of g*U and W, in any order.
"""
from math import gcd, lcm
from fractions import Fraction as F

def floors(n,m,a,b):
    # Sum floor((a*i+b)/m), 0 <= i < n. Supports signed b.
    assert n>=0 and m>0
    ans=0
    while True:
        qa,a=divmod(a,m); qb,b=divmod(b,m)
        ans+=qa*(n*(n-1)//2)+qb*n
        n,b=divmod(a*n+b,m)
        if not n:return ans
        m,a=a,m

def count(n,m,a,b,c):
    """Count (a*i+b)%m < c on [0,n)."""
    return floors(n,m,a,b)-floors(n,m,a,b-c)

def d3(N,V,t):
    a,D=t.numerator,t.denominator
    return 0<a<D and all(N*min((w*a)%D,(-w*a)%D)>=D for w in V)

def terms(N,W,credit):
    T=[];prev=[]
    for w in sorted(W):
        T.append((1,N,w))
        if credit and prev:
            f=max(gcd(v,w) for v in prev)
            T.append((-1,N*(w//f),f))
        prev.append(w)
    return T

def row_j(N,D,a,g,w,n):
    # frequency of bad shifts j in [0,n) at fixed a
    M=D*g
    return count(n,N*M,N*D*w,N*a*w+M-1,2*M-1)

def row_a(N,D,g,w,n):
    # total bad shifts for a=0..n-1, j=0..g-1
    h=gcd(g,w); p=g//h; u=w//h
    S=N*D; C=2*D*p-1
    q,c=divmod(C,S)
    return h*(q*n+count(n,S,N*u,D*p-1,c))

def bill_j(T,D,a,g,n):
    return sum(s*row_j(N,D,a,g,w,n) for s,N,w in T)
def bill_a(T,D,g,n):
    return sum(s*row_a(N,D,g,w,n) for s,N,w in T)

def select(f,lo,hi,cap):
    assert lo<hi
    left,right=f(lo),f(hi)
    if right-left>=cap*(hi-lo):return None
    while hi>lo+1:
        mid=(lo+hi)//2; z=f(mid)
        if z-left<cap*(mid-lo): hi,right=mid,z
        else:lo,left=mid,z
    return lo

def base(N,U):
    # A core of at most N/2 rows. This does not scan the grid.
    assert U and 2*len(U)<=N and min(U)>0
    g=N*lcm(*U)
    T=terms(N,U,False)
    y=select(lambda j:bill_j(T,1,0,g,j),0,g,1)
    assert y is not None
    t=F(y,g);assert d3(N,U,t)
    return t

def attach(N,g,U,W,t,n=None,credit=True):
    """Input must include a certified core t for U at threshold 1/n."""
    if n is None:n=N
    assert U and 2<=n<=N and g>=1 and d3(n,U,t) and min([*U,*W])>0
    eta=F(N-n,n*N*max(U))
    D=lcm(t.denominator,eta.denominator)
    A=int(t*D); L=int(eta*D); T=terms(N,W,credit)
    a=select(lambda b:bill_a(T,D,g,b),A-L,A+L+1,g)
    if a is None:return None
    j=select(lambda b:bill_j(T,D,a,g,b),0,g,1)
    assert j is not None
    y=F(a+D*j,D*g)
    assert d3(N,[g*u for u in U]+list(W),y)
    return y

def automatic(N,V):
    """Cheap dispatch for the proved g=N branch (including negative speeds)."""
    assert N>=2 and len(V)==N-1 and all(V)
    V=list(map(abs,V))
    U=[v//N for v in V if v%N==0]; W=[v for v in V if v%N]
    if 0<2*len(U)<=N and 2*len(W)<N and all(gcd(N,w)==1 for w in W):
        return attach(N,N,U,W,base(N,U),credit=False)
    return None

if __name__=='__main__':
    import sys
    n=int(sys.argv[1]); t=automatic(n,list(map(int,sys.argv[2:])))
    print('OPEN for this branch' if t is None else t)
