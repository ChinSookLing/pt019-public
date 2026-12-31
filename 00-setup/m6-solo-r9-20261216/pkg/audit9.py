"""Finite checks only. Exact rational comparisons. Use Python without -O."""
from transfer import *
from itertools import combinations, product
from collections import Counter
import sys
sys.path.insert(0,"r8src")
import merge8
from functools import lru_cache
from math import ceil
@lru_cache(None)
def child(V):
    ans=merge8.solve(V)
    assert ans and good(V,ans[0],len(V)+1)
    return ans[0]
def endpoints(V,rows):
    points={F(0)}
    for v,(l,r) in zip(V,rows):
        for e in l,r:
            for i in range(v):
                points.add((F(i,1)+e)/v%1)
    return next((t for t in sorted(points) if all(l<=v*t-((v*t-l)//1)<=r for v,(l,r) in zip(V,rows))), None)
def specs(A,B,a,b):
    N=len(A)+len(B)+1
    z=[v*a%1 for v in A]+[v*b%1 for v in B]
    d=[min(x,1-x)-F(1,N) for x in z]
    J=[(x-h,x+h) for x,h in zip(z,d)]
    cap=[2*scale(2*h,N-1)-1 for h in d]
    return J,cap
def sums(V,bounds):
    d={0:()}
    for u,h in zip(V,bounds):
        c={}
        for f,p in d.items():
            for k in range(-h,h+1):
                c[f+k*u]=p+(k,)
        d=c
    return d
def cross(A,B,a,b,cap):
    X=sums(A,cap[:len(A)])
    Y=sums(B,cap[len(A):])
    for f in X:
        if f and -f in Y and 4*norm(f*(a-b))>1:
            p=X[f]+Y[-f]
            assert all(abs(x)<=m for x,m in zip(p,cap)) and not sum(v*x for v,x in zip(A+B,p))
            return f,p
    raise ArithmeticError((A,B,a,b,cap))
def exactsmall():
    C=Counter();G=Counter();L=Counter()
    N=5
    for V in combinations(range(1,13),4):
        for i in (1,2):
            for A in combinations(V,i):
                if i==2 and A[0]!=V[0]:continue
                B=tuple(v for v in V if v not in A)
                a=child(A);b=child(B)
                J,cap=specs(A,B,a,b)
                witness= endpoints(A+B,J)
                t,_=joint(A,B,a,b)
                assert (t is None)==(witness is None)
                m=merge8.merge(A,a,B,b)
                if t is None:
                    cross(A,B,a,b,cap)
                C[i,m is not None,t is not None]+=1
                if i==1:
                    w=A[0]
                    _,_,_,d,z=demand(B,w,b)
                    h,x,_=guard(B,w,b)
                    if z>0:
                        ref=endpoints(B+A,[(-r,r) for r in d]+[(z,1-z)])
                        assert (h is None)==(ref is None)
                    if h is None:
                        assert t is None and z>0
                        k=rel(B,w,d)
                        assert k is not None
                        assert all(abs(c)<=widths(N) for c in k)
                        L[sum(abs(q) for q in k)>0]+=1
                    if h:assert good(V,h,N)
                    G[z>0,h is not None]+=1
                if V==(1,5,11,12):
                    print("anchor case A B sA sB R8pair R9joint R9guard",A,B,a,b,m,t,h if i==1 else '-')
    print("two-group N5 distinct <=12, key=(size A,R8pair hit,R9joint hit)",sorted(C.items()),'total',sum(C.values()))
    print("local joint empty, all have signed cross",sum(n for (i,p,q),n in C.items() if not q))
    print("one guard key=(started unsafe,extended)",sorted(G.items()),'total',sum(G.values()),'exact unit representations checked',sum(L.values()))
def kernel():
    count=0
    for m in range(1,151):
        T=lambda j:max(m-abs(j),0)
        C=[sum(T(k)*T(r-k) for k in range(1-m,m)) for r in range(2*m+2)]
        for r in range(2*m+1):
            d2=2*C[r]-C[abs(r-1)]-C[r+1]
            assert d2==2*T(r)-T(r+m)-T(r-m)
            assert m*m*d2<=3*C[r]
            if r<=m:
                assert 6*C[r]==4*m**3+2*m-6*m*r*r+3*(r**3-r)
            count+=1
    print("kernel sizes 1..150, nonnegative indices",count)
if __name__=='__main__':
    print('R8 full',merge8.solve((1,5,11,12)))
    V=(1,5,11,12)
    print('1/8 + 1/6',lift(V[1:],1,F(1,8),F(1,6)))
    assert not merge8.solve(V)
    exactsmall();kernel()
