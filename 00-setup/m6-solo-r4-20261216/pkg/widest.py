"""Pick exactly one interval from the smaller instance without using the omitted speed."""
from math import gcd,lcm
from fractions import Fraction as F
from decide import search, fresh, accept

def cell(u,f,q):
    return (max(F(q*a+1,q*x) for x,a in zip(u,f)),
            min(F(q*(a+1)-1,q*x) for x,a in zip(u,f)))

def choose(u):
    assert u and all(x>0 for x in u)
    d=len(u); n=d+1; N=n+1
    C=N*lcm(*u)
    unit=tuple(C//(N*x) for x in u)
    stats=fresh()
    def feasible(width,left):
        A=[]; b=[]
        def row(i,a,j,c,h):
            t=[0]*d;t[i]+=a;t[j]+=c
            g=gcd(*t)
            if g==0:
                if h<0:A.append(tuple(t));b.append(-1)
                return
            A.append(tuple(2*(e//g) for e in t));b.append(2*(h//g)+1)
        for i,x in enumerate(u):
            row(i,-1,i,0,0)
            row(i,1,i,0,min(x-1,(left-unit[i])//(N*unit[i])))
            for j,y in enumerate(u):
                # y*f_i - x*f_j <= x - ceil((x+y)/n) with the width condition added
                need=max((x+y+n-1)//n, ((x+y)*C+N*x*y*width+C*N-1)//(C*N))
                row(i,y,j,-x,x-need)
        return search(tuple(A),tuple(b),stats)[0]
    if feasible(0,C) is None:return None
    lo,hi=0,C+1
    while hi-lo>1:
        mid=(lo+hi)//2
        if feasible(mid,C) is None:hi=mid
        else:lo=mid
    w=lo
    lo,hi=-1,C
    while hi-lo>1:
        mid=(lo+hi)//2
        if feasible(w,mid) is None:lo=mid
        else:hi=mid
    f=feasible(w,hi)
    a,b=cell(u,f,n);L,R=cell(u,f,N)
    assert a<=b and L*C==hi and (R-L)*C==w
    return (a,b,L,R)

def lift(w,N,L,R):
    if accept([w],L,1,N):return L
    h=int(L*w+F(1,2))
    t=F(N*h+1,N*w)
    return t if t<=R else None

def select(V):
    if not V or any(type(v)!=int or not v for v in V):raise ValueError
    N=len(V)+1
    u=tuple(sorted(map(abs,V)))
    if N==2:return F(1,2*u[0])
    for j in reversed(range(len(u))):
        p=choose(u[:j]+u[j+1:])
        if p is None:continue
        t=lift(u[j],N,*p[2:])
        if t is not None:
            assert accept(V,t,1,N)
            return t
    return None
