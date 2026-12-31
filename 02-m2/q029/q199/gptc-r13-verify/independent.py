from fractions import Fraction as F
from random import Random
from math import lcm
from collections import Counter
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'src'))
from lift13 import complete,read_cell

def intersect(A,B):
    out=[];i=j=0
    while i<len(A) and j<len(B):
        a,b=A[i];c,d=B[j];lo=max(a,c);hi=min(b,d)
        if lo<=hi:out.append((lo,hi))
        if b<d:i+=1
        else:j+=1
    return out

def arcs(N,v,L,R):
    return [(max(L,F(N*k+1,N*v)),min(R,F(N*k+N-1,N*v))) for k in range(int(v*L),int(v*R)+1) if max(L,F(N*k+1,N*v))<=min(R,F(N*k+N-1,N*v))]

def exact(N,V,L,R):
    out=[(L,R)]
    for v in V:out=intersect(out,arcs(N,v,L,R))
    return out

def good(N,V,t):return 0<t<1 and all(N*min(v*t%1,-v*t%1)>=1 for v in V)

def main():
    r=Random(131316);C=Counter()
    for _ in range(5000):
        m=r.randrange(0,9);N=max(3,2*m+r.randrange(1,7));V=tuple(r.randrange(1,81) for _ in range(m));d=r.randrange(3,100);i=r.randrange(1,d);j=r.randrange(i,d);L,R=F(i,d),F(j,d)
        ref=exact(N,V,L,R);t,stats,_=complete(N,V,L,R)
        assert bool(ref)==(t is not None)
        if t is not None:assert L<=t<=R and good(N,V,t)
        if N>=9 and m==3:assert stats[0]<=22
        C['intervals']+=1;C['yes' if ref else 'no']+=1;C['max_nodes']=max(C['max_nodes'],stats[0]);C['singleton']+=L==R
    print('independent closed interval intersections',sorted(C.items()))
    # Rational length envelopes at all breakpoints plus a quarter-grid.
    cnt=0
    for N in range(9,101):
        for j in range(0,12*N+1):
            ell=F(j,4);h,w=divmod(ell,N);B=2*h+min(w,2);Cc=2*h+min(w,1)+max(0,w-(N-1))
            assert B<=max(2,4*ell/(N+2)) and Cc<=1+2*ell/N
            assert B<=2*ell/N+2*(1-F(2,N)) and Cc<=2*ell/N+1-F(2,N)
            if ell<=N-1:assert Cc<=1
            else:assert Cc<=min(ell-(N-2),3*ell/(N+1))
            cnt+=1
    print('length envelopes',cnt)
    V=(10,12,15,20,30,60,67,74,600);L,R=F(31,100),F(63,200)
    assert not exact(10,V,L,R);assert good(10,V,F(1,7));assert read_cell(V,F(11,35))[0] is None
    print('ten-person counterexample',L,R,'alternate',F(1,7))
    for N,V,t in [(5,(6,30,34,35),F(33,85)),(9,(1,2,5,6,10,54,90,99),F(3026,13365))]:
        assert good(N,V,t);print('bridge witness',N,t)
    cnt=0
    for N in range(9,251):
        n=N-3;r=(N+1)//2
        for mult in (1,7,10**30+1):
            w=mult*lcm(*range(1,n));W=N*w;X=tuple(w//j for j in range(1,n));Y=(r*n*w//(n-1),W-1,W);V=X+Y;s=F(n-1,n*w);t=F(2*N-7,2*W)
            assert len(set(V))==N-1 and good(n,X,s) and good(N,V,t)
            assert all(N*min(v*t%1,-v*t%1)>1 for v in V)
            assert tuple(v for v in V if not any(z%(N*v)==0 for z in V))==Y
            cnt+=1
    print('analytic family independent checks',cnt)
if __name__=='__main__':main()
