"""PT019. Fixed retained records, arbitrary fastest completion. Python >=3.10, no packages."""
from fractions import Fraction as F
from itertools import combinations
from math import ceil, floor, gcd, lcm
from collections import Counter
from ast import literal_eval
import csv
def band(V,p,N):
    return (max(F(N*h+1,N*v) for v,h in zip(V,p)),
            min(F(N*(h+1)-1,N*v) for v,h in zip(V,p)))
def words(V,N):
    # Closed interval sweep in units of 1/(N*lcm), incl. singletons.
    Q=N*lcm(*V)
    pool=[(0,Q)]
    for v in sorted(set(V)):
        w=Q//v; h=w//N
        nxt=[]
        for x,y in pool:
            for i in range(x//w,y//w+1):
                l=max(x,i*w+h);r=min(y,(i+1)*w-h)
                if l<=r:nxt.append((l,r))
        pool=nxt
    for l,r in pool:
        n=tuple(v*l//Q for v in V)
        assert n==tuple(v*r//Q for v in V)
        assert (F(l,Q),F(r,Q))==band(V,n,N)
        yield n,F(l,Q),F(r,Q)
def old_pool(C):
    """Compute all B > max(C) failing P_B, not just the B in the source."""
    m=len(C)+1; N=m+1; h=F(1,N)
    old=[band(C,p,N) for p,_,_ in words(C,m)]
    assert old # explicit witness of Smaller for this test
    hi=min(ceil(2*h/(r-l))-1 for l,r in old)
    assert hi<m*max(C)
    return tuple(B for B in range(max(C)+1,hi+1)
                 if all(B*r-h<round(B*l)<B*l+h for l,r in old))
def letters(C):
    cuts=sorted({F(0),F(1,2)}|{F(2*j+1,2*v) for v in C for j in range(v//2)})
    for l,r in zip(cuts,cuts[1:]):
        yield tuple(floor(v*(l+r)/2+F(1,2)) for v in C)
def completion_range(C,A,B):
    lo=max(F(0),max(F(2*a-1,2*v) for a,v in zip(A,C)))
    hi=min(F(1,2),min(F(2*a+1,2*v) for a,v in zip(A,C)))
    assert lo<hi
    return range(floor(B*lo-F(1,2))+1,ceil(B*hi+F(1,2)))
def coeffs(C,A):
    P=set()
    for i,j in combinations(range(len(C)),2):
        c,d=A[i]-A[j],C[j]-C[i]
        g=gcd(c,d)
        if not c and not d: continue
        for z in (1,-1):
            r,s=z*c//g,z*d//g
            if s and all(r*v+s*a>0 for a,v in zip(A,C)):P.add((r,s))
    return sorted(P)
def blocks(V,A):
    C=V[:-1];B=V[-1];m=len(V);N=m+1
    R=completion_range(C,A,B)
    # Covers the entire retained direction, incl. merges only at the added row.
    D={}
    for a in R:
        for c,d in coeffs(V,A+(a,)):
            D.setdefault((c,d),[]).append(a)
    for (c,d),S in sorted(D.items()):
        U=tuple(c*v+d*e for v,e in zip(C,A))
        internal=len(set(U))<len(C)
        if internal:assert S==list(range(S[0],S[-1]+1))
        for n,u,v in words(U,m):
            y,z=sorted((d*u,d*v))
            # Union of floor/ceil of d*x over x in [u,v]. Necessary for existence.
            for b in range(floor(y),ceil(z)+1):
                p=tuple(k-a*b for k,a in zip(n,A))
                l,r=band(C,p,N)
                if l>r:continue
                s,t=band(C,p,m)
                yield (V,A,c,d,U,n,b,u,v,l,r,tuple(S),internal,s<=t)
def fmt(row):
    V,A,c,d,U,n,b,u,v,l,r,S,internal,old=row
    return f'{V} A={A} c,d={c},{d} U={U} n={n} b={b} J=[{u},{v}] I=[{l},{r}] a={S} internal={internal} old={old}'
def proofrow(row):
    V,A,c,d,U,n,b,u,v,l,r,S,internal,old=row
    B=V[-1];m=len(V);N=m+1;h=F(1,N);j=F(1,m)
    P=ceil(B*l-1+h);Q=floor(B*r-h)
    def w(a):return c*B+d*a
    def L(a):return w(a)*u-a*b-1+j
    def H(a):return w(a)*v-a*b-j
    G=[a for a in S if L(a)<=Q and H(a)>=P]
    brute=[(a,max(P,ceil(L(a)))) for a in S if max(P,ceil(L(a)))<=min(Q,floor(H(a)))]
    # Independent check of common integers against both bands, per completion.
    for a in S:
        A1=A+(a,)
        K=[]
        for k in range(P,Q+1):
            full=n+(k+b*a,)
            x,y=band(U+(w(a),),full,m)
            i,jj=band(V,tuple(z-b*f for z,f in zip(full,A1)),N)
            if x<=y and i<=jj:K.append(k)
        assert K==list(range(max(P,ceil(L(a))),min(Q,floor(H(a)))+1))
    def done(name,note=''):
        assert bool(brute)==(name=='OK')
        return name,f'P,Q={P},{Q} live={G} {note}'
    if P>Q:return done('parent')
    if not G:return done('cross')
    if not internal:
        assert all(w(a) in U for a in G)
        return done('OK','merge B')
    x,y=G[0],G[-1]; D=y-x
    assert G==list(range(x,y+1))
    assert m>=4
    lam=floor(d*u+F(1,2))
    lo=min(L(a)-(lam-b)*a for a in (x,y))
    hi=max(H(a)-(lam-b)*a for a in (x,y))
    if ceil(lo)<=floor(hi):
        z=ceil(lo)
        assert any(L(a)<=z+(lam-b)*a<=H(a) for a in G)
        return done('OK',f'lambda={lam} segment=[{lo},{hi}]')
    t=floor(lo)+1
    for a in G:
        assert t+lam*a-j<w(a)*u<=w(a)*v<t+lam*a+j
    assert m*max(w(x),w(y))*(v-u)<2
    if D:
        assert all(m*D*abs(d*f-lam)<2 for f in (u,v))
        assert m*D*abs(d*t-c*B*lam)<w(x)+w(y)
        q=abs(d)//gcd(d,lam)
        for vv,ww in zip(V[:-1],U):
            if vv%q==0:assert 2*ww>D*abs(d)
            if (vv-B)%q==0:assert not min(w(x),w(y))<=ww<=max(w(x),w(y))
        if B%q==0 and d*t==c*B*lam:
            assert all(ww>max(w(x),w(y)) for vv,ww in zip(V[:-1],U) if vv%q==0)
    return done('lock'+('+' if D else '0'),f'lambda={lam} h={t} segment=[{lo},{hi}]')
