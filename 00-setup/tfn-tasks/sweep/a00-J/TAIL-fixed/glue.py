"""PT019, exact projections, no imports outside Python's standard library."""
from fractions import Fraction as F
from math import gcd, lcm, floor, ceil
from itertools import combinations
from collections import Counter
from ast import literal_eval
import csv
def inputs():
    with open('w1_table.csv',encoding='utf-8') as f:
        return sorted(literal_eval(row['V']) for row in csv.DictReader(f))
def phase(v,x): return min(v*x%1,(-v*x)%1)
def safe(V,x,N):return all(phase(v,x)>=F(1,N) for v in V)
def band(V,n,N):
    z=F(1,N)
    return max((j+z)/v for j,v in zip(n,V)),min((j+1-z)/v for j,v in zip(n,V))
def parts(l,r,v,N):
    z=F(1,N)
    for k in range(ceil(v*l-1+z),floor(v*r-z)+1):
        yield max(l,(k+z)/v),min(r,(k+1-z)/v)
def cells(C,N):
    I=[(F(0),F(1))]
    for v in sorted(set(C)):
        I=[J for l,r in I for J in parts(l,r,v,N)]
    for l,r in I:
        n=tuple(floor(v*l) for v in C)
        assert band(C,n,N)==(l,r)
        yield n,l,r
def guard(T,N):
    if not T:return 1
    width=max(r-l for l,r in T)
    if not width:return lcm(*(l.denominator for l,r in T))
    return next((d for d in range(1,ceil(F(2,N)/width))
        if all(not list(parts(l,r,d,N)) for l,r in T)),None)
def dual(T,w,N):
    for b in range(1,w):
        live=[J for l,r in T for J in parts(l,r,b,N)]
        d=guard(live,N)
        if d:return b,d
def fastest(V):
    C=V[:-1]; N=len(V)+1
    for n,l,r in cells(C,N-1):
        a,b=band(C,n,N)
        if list(parts(a,b,V[-1],N)):return True
    return False
def interval(l,r,y,g,h,N):
    z=F(1,N)
    L=max(l,(h-1+2*z)/g);R=min(r,(h+1-2*z)/g)
    if L>R:return
    p=ceil(max(y*L,(y+g)*L-h)-1+z);q=floor(min(y*R,(y+g)*R-h)-z)
    if p>q:return
    x=max(L,(p+z)/y,(p+h+z)/(y+g))
    assert x<=R and safe((y,y+g),x,N)
    assert (floor(y*x),floor((y+g)*x))==(p,p+h)
    return p,q,x
def records(V):
    m=len(V); N=m+1; C=V[:-2]; w,v=V[-2:]; g=v-w
    assert v<3*w
    Y=sorted(set(C)|{s-g for s in C if s>g})
    out={}; BB=[]; TT=[]
    for n,L,R in cells(C,N):
        if L>F(1,2):continue
        a,b=band(C,n,m)
        group={}
        if a<=b:
            for h in range(ceil(g*a-1+F(2,m)),floor(g*b+1-F(2,m))+1):
                K=interval(L,R,w,g,h,N)
                if not K:continue
                for y in Y:
                    J=interval(a,b,y,g,h,m)
                    if not J:continue
                    group[h,y]=(J,K)
                    t=K[-1];u=J[-1];q=J[0]-K[0];W=C+(y,y+g)
                    assert safe(V,t,N) and safe(W,u,m) and len(set(W))<m
                    assert all(floor(d*u)==floor(e*t)+q*f for d,e,f in zip(W,V,(0,)*len(C)+(1,1)))
        if group:out[n]=group
        else:
            TT.append((L,R))
            if a<=b:BB.append((a,b))
    return out,BB,TT
def independent(V):
    # Direct definition of G. The last coordinates differ by a common integer.
    C=V[:-2];w,v=V[-2:];g=v-w; m=len(V); N=m+1
    sols=set()
    for y in range(1,max(C)+1):
        W=C+(y,y+g)
        if len(set(W))==len(W):continue
        for n,a,b in cells(W,m):
            L,R=band(C,n[:-2],N)
            if L>F(1,2):continue
            for k in range(floor(w*L),floor(w*R)+1):
                z=n[-2]-k
                l,r=band(V,n[:-2]+(k,n[-1]-z),N)
                if l<=r:sols.add((n[:-2],n[-1]-n[-2],y))
    return sols
def cover(T,N,r):
    # Complete finite test if 2*r<N, including all guard speeds.
    if not T:return ()
    if r==0:return None
    if r==1:
        d=guard(T,N)
        return None if d is None else (d,)
    width=max(b-a for a,b in T)
    if width==0:return (lcm(*(a.denominator for a,b in T)),)
    assert 2*r<N
    for d in range(1,floor(2*r/((N-2*r)*width))+1):
        new=[P for l,u in T for P in parts(l,u,d,N)]
        if new==T:continue
        tail=cover(new,N,r-1)
        if tail is not None:return (d,)+tail
    return None
def lex(T,N,r,w):
    for b in range(1,w):
        live=[J for l,u in T for J in parts(l,u,b,N)]
        tail=cover(live,N,r-1)
        if tail is not None:return (b,)+tail
    return None
def enumerate_block(V,k):
    # Direct structural test by matching all shifted child records h to a parent.
    m=len(V); N=m+1; C=V[:-k]; S=V[-k:]; w=min(S)
    assert max(S)<3*w and C
    D=tuple(a-w for a in S)
    Y=sorted({c-d for c in C for d in D if c>d})
    anchor={}
    for y in Y:
        W=C+tuple(y+d for d in D)
        for n,l,r in cells(W,m):
            p=n[:-k];h=tuple(i-n[-k] for i in n[-k:])
            anchor.setdefault(p,{})[h,y]=(n[-k],l)
    G={};TT=[];BB=[]
    for p,l,r in cells(C,N):
        if l>F(1,2):continue
        a,b=band(C,p,m)
        for (h,y),(q,u) in anchor.get(p,{}).items():
            for j in range(ceil(w*l-1+F(1,N)),floor(w*r-F(1,N))+1):
                n=p+tuple(j+z for z in h)
                L,R=band(V,n,N)
                if L>R:continue
                W=C+tuple(y+d for d in D)
                assert safe(V,L,N) and safe(W,u,m)
                assert all(floor(v*L)+e*(q-j)==floor(z*u) for v,z,e in zip(V,W,(0,)*len(C)+(1,)*k))
                G.setdefault(p,{})[h,y]=(u,L,q-j)
                break
        if p not in G:
            TT.append((l,r))
            if a<=b:BB.append((a,b))
    return G,BB,TT
