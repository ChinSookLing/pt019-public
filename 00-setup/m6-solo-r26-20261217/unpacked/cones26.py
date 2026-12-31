"""Exact counts of bounded integer systems, small dimension. No grid loop."""
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache as cache
from math import gcd,lcm,factorial
from linear import dot,trans,inv,mult
from lll20 import lll
if not __debug__:raise RuntimeError('assertions required')
def sign(x):return (x>0)-(x<0)
def lead(row):return next(sign(x) for x in row if x)
def primitive(w):
    g=gcd(*w)
    return tuple(x//g for x in w)
def ray(v):
    d=lcm(*(x.denominator for x in v))
    return primitive(tuple(int(x*d) for x in v))
@cache(120000)
def det(A):
    if len(A)==1:return A[0][0]
    return sum((-1)**i*x*det(tuple(r[:i]+r[i+1:] for r in A[1:])) for i,x in enumerate(A[0]) if x)
@cache(30000)
def split(R):
    # R is tuple of columns
    d=len(R);D=abs(det(R))
    assert D
    A=inv(trans(R))
    if D==1:return tuple(tuple(int(x) for x in row) for row in A),()
    B=tuple(tuple(int(x*D) for x in row) for row in A)
    # Cheap centered unit candidates. Use LLL for large index.
    if D>2**(d*(d-1)//4+1):
        w=lll(B)[0][0]
        z=mult(B,w)
    else:
        z=min((v for v in (tuple((x+D//2)%D-D//2 for x in c) for c in trans(B)) if any(v)),key=lambda v:sum(x*x for x in v))
        w=tuple(x//D for x in mult(trans(R),z))
    if lead(z)<0:w=tuple(-x for x in w);z=tuple(-x for x in z)
    w=primitive(w)
    out=[]
    for i,x in enumerate(z):
        if not x:continue
        Q=R[:i]+(w,)+R[i+1:]
        assert 0<abs(det(Q))<D
        out.append((sign(x),Q))
    return None,tuple(out)
@cache(512)
def bases(A):
    d=len(A[0]);out=[]
    for idx in combinations(range(len(A)),d):
        M=tuple(A[i] for i in idx)
        if not det(M):continue
        V=inv(M);cols=trans(V)
        R=tuple(ray(tuple(-x for x in col)) for col in cols)
        den=lcm(*(x.denominator for row in V for x in row))
        P=tuple(tuple(int(x*den) for x in row) for row in V)
        checks=[]
        for j,r in enumerate(A):
            if j in idx:continue
            c=mult(trans(P),r)
            # residual den*eps_j - c*eps_idx
            first=min([(j,den)]+[(k,-x) for k,x in zip(idx,c) if x])
            checks.append((j,c,first[1]>0))
        out.append((idx,den,P,R,checks))
    return out
def product(a,b,d):
    return [sum(a[j]*b[i-j] for j in range(i+1)) for i in range(d+1)]
@cache(30000)
def weight(R,c):
    d=len(c);poly=[F(1)]+[F(0)]*d
    for r in R:
        m=dot(c,r);assert m
        # inverse of (1-exp(mz))/z
        u=[F(-m**(j+1),factorial(j+1)) for j in range(d+1)]
        h=[1/u[0]]
        for i in range(1,d+1):
            h.append(-sum(u[j]*h[i-j] for j in range(1,i+1))/u[0])
        poly=product(poly,h,d)
    return tuple(poly[d-i]/factorial(i) for i in range(d+1))
@cache(1500)
def leaves(R,P):
    d=len(R);out=[];stack=[(1,R)]
    while stack:
        s,Q=stack.pop()
        B,ch=split(Q)
        if ch:stack.extend((s*f,Y) for f,Y in ch)
        else:
            H=tuple(mult(trans(P),row) for row in B)
            out.append((s,Q,H,tuple(int(lead(row)>0) for row in H)))
    return out
def count(A,b,stats=None):
    """Precondition: bounded polytope, all integer entries."""
    d=len(A[0]);active=[]
    for idx,den,P,R,checks in bases(tuple(A)):
        y=tuple(b[i] for i in idx)
        for j,h,tie in checks:
            val=den*b[j]-dot(h,y)
            if val<0 or (not val and not tie):break
        else:active.append((den,y,leaves(R,P)))
    if not active:return 0
    if stats is not None:
        stats['vertices']=stats.get('vertices',0)+len(active)
        stats['leaves']=stats.get('leaves',0)+sum(len(o) for _,_,o in active)
    for k in range(1,1+(d-1)*d*sum(len(o) for _,_,o in active)+1):
        c=tuple(k**i for i in range(d))
        if all(dot(c,r) for _,_,o in active for _,R,_,_ in o for r in R):break
    else:raise AssertionError
    ans=F(0)
    for den,y,out in active:
        for s,R,H,plus in out:
            t=0
            for h,e,r in zip(H,plus,R):
                a=dot(h,y)
                t+=dot(c,r)*((a+den-1+e)//den)
            ans+=s*sum(v*t**i for i,v in enumerate(weight(R,c)))
    assert ans.denominator==1 and ans>=0
    return int(ans)
