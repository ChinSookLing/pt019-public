"""PT-019 M5 trial. None is a local MISS. Standard library only."""
from math import gcd
from gate_reference import bad, inputs, accept

def window(N,s,w):
    # Use the necessary condition 1/N <= s*t <= s-1/N.
    x=N*s
    return ((w-s+x-1)//x, ((x-1)*w-s)//x+1)

def middle(N,e,w,l,r):
    # Exclude exactly the open interval with center 1/2 for the slowest even speed.
    div=2*N*e
    a=((N*e-2)*w-2*e)//div+1
    b=((N*e+2)*w-2*e+div-1)//div
    return ((l,min(a,r)),(max(b,l),r))

def gate5(V,enhanced=True):
    V=tuple(V)
    N,W=inputs(V)
    g=gcd(*W)
    U=sorted({v//g for v in W})
    def cert(w,k,mode):
        a,D=N*k+1,N*w*g
        if not accept(V,a,D):raise ArithmeticError('certificate')
        return (a,D,w,k,mode)
    def descend(w,l,r,s,mode):
        while r-l>1:
            mid=(l+r)//2
            left=bad(N,U,w,l,mid)
            if left*(r-l)<s*(mid-l):
                r,s=mid,left
            else:
                l,s=mid,s-left
        if s==0:return cert(w,l,mode)
        return None
    deferred=[]
    for w in U:
        l,r=window(N,U[0],w)
        if l>=r:continue
        s=bad(N,U,w,l,r)
        if s<r-l:
            ans=descend(w,l,r,s,'bound')
            if ans is None:raise ArithmeticError('density invariant')
            return ans
        if r-l==1:continue
        mid=(l+r)//2
        left=bad(N,U,w,l,mid)
        if left*(r-l)<s*(mid-l):
            r,s=mid,left
        else:
            l,s=mid,s-left
        if s<r-l:
            ans=descend(w,l,r,s,'half')
            if ans is None:raise ArithmeticError('half invariant')
            return ans
        deferred.append((w,l,r,s))
    if enhanced:
        e=next((v for v in U if v%2==0),None)
        if e is None:
            if not accept(V,1,2*g):raise ArithmeticError('odd')
            return (1,2*g,None,None,'odd')
        for w in U:
            for l,r in middle(N,e,w,*window(N,U[0],w)):
                if l>=r:continue
                s=bad(N,U,w,l,r)
                if s<r-l:
                    ans=descend(w,l,r,s,'middle')
                    if ans is None:raise ArithmeticError('middle invariant')
                    return ans
    for entry in deferred:
        ans=descend(*entry,'choice')
        if ans:return ans
    return None
