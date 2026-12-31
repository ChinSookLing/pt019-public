"""Checks directed symbolic instances without population-wide searches."""
from math import gcd
from fractions import Fraction as F

def fold(x):
    y=x%1
    return min(y,1-y)

def label(N,a,m,y):
    d=N-a
    assert N>2*a and 2<=m and m*a<N and 2*y>m*a and 4*y<3*m*a
    assert gcd(2*d,y)==1
    j=pow(y,-1,2*d)
    lam=F(7,6)
    t=(j-lam/(N*m))/(2*d)
    assert 0<t<1 and fold(2*m*d*t)==lam/N
    return j,t

def direct(N,a,m,y,other=()):
    j,t=label(N,a,m,y)
    holes={2*(N-a)}|{2*(N-i) for i,b in other}
    V=(set(range(2,2*N,2))-holes)|{2*m*(N-a)}|{2*b*(N-i) for i,b in other}
    assert len(V)==N-1
    f=min(fold(v*t) for v in V)
    blocked=[v for v in sorted(V) if N*fold(v*t)<=1]
    print('N',N,'a,m,y,j',a,m,y,j,'t',t,'min',f,'blocked',blocked)
    return blocked

def huge():
    # The integer ranges below are checked by inequalities only, never expanded.
    K=10**221
    d=2**4097
    N=d+K
    y=K+1
    assert N>2**4096 and N>=50_000_000*K and K>10**220
    j,t=label(N,K,2,y)
    assert 3<=j<=2*d-3 and fold(t)>F(1,N)
    assert 2*K<N and 4*d>2*N and d+y>N
    # Retained even u=2r, 2<=r<d. For residue 1 only r=y.
    lam=F(7,6)
    assert lam*y<2*K and lam*(d-1)<2*N
    assert (j*y)%d==1
    # Other 4(N-i), 1<=i<K. If blocked H<=2 and
    # H*y == 2(K-i) mod d. Both sides are in [0,d).
    assert 2*y<d and 2*(K-1)<d and gcd(y,2)==1 and K-1<y
    # H=0,1,2 cannot work by positivity, parity and size respectively.
    assert 0<2 and y%2 and 2*(K-1)<2*y
    # Number of rows, unmarked holes and parity.
    assert 1+(d-2)+K==N-1 and d>N//2 and K<N//2
    print('symbolic K=10^221, d=2^4097, N=d+K, t=(j-7/(12N))/(2d)')
    print('bit lengths j, reduced denominator',j.bit_length(),t.denominator.bit_length())

def tight():
    N=60+2
    # Replace d=60 by 120 in the half-scale standard list. P=4.
    V=[2*r for r in range(1,N) if r!=60]+[240]
    assert min(fold(F(v,2*N)) for v in V)==F(1,N)
    # Every possible non-flat maximum below 1/2 is at a pair crossing.
    # No half-peak can give a larger value: 2 and 4 cannot both be half.
    cand={F(i,u+v) for u in V for v in V if u<v for i in range(1,(u+v)//2+1)}
    for t in cand:
        assert any(fold(v*t)<=F(1,N) for v in V)
    print('tight N=62, crossing times up to reflection',len(cand),'M=1/62')
    for B in [1,124,123456789,2*N*10**28,252]:
        t=F(1,2*N)
        if B%2:t+=F(1,2) if fold(B*t)<F(1,4) else 0
        elif B%(2*N)==0:t-=F(1,(N+1)*B)
        assert all(fold(v*t)>=F(1,N+1) for v in V+[B])
    print('tight, add-one checks 5 OK')
def in_scope():
    # Tight example within (L). The contiguous range of speeds is symbolic.
    d=60_000_000
    N=d+2
    assert d%6==0 and N>=50_000_000 and 4*d>2*N
    assert 2+(d-1)==N-1 and 4<N and 4+2<=N
    assert fold(F(4*d,2*N))==F(4,N)
    assert all(gcd(y,d)>1 or (y==1 and 4<=y+d<N) for y in (1,2,3))
    print('in scope N',N,'d',d,'tight family local checks OK')

if __name__=='__main__':
    assert direct(64,29,2,37)==[]
    assert direct(1009,15,3,27,[(6,3)])==[6018]
    assert direct(1009,15,3,29,[(6,3)])==[]
    huge()
    tight()
    in_scope()
