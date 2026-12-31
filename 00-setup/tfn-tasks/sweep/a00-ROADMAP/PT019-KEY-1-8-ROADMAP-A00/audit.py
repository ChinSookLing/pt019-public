"""Three fixed tests only. Exact rational arithmetic. Python >= 3.9."""
from fractions import Fraction as F
from math import gcd

N,p=6,11
cases = (
    ('A',(288,298,1224,1435,3568), F(5845,21408), 2),
    ('B',(288,397,1015,1743,3370), F(2857,10458), 2),
    ('C',(299,408,1092,1710,3887), F(6373,23322), 3),
)
def bad(v,t):
    d=t.denominator
    return N*min(v*t.numerator%d,(-v*t.numerator)%d)<d
def direct(A,t):
    return 0<t<1 and all(not bad(v,t) for v in A)
def holes(v,L,R):
    for h in range(int(v*L),int(v*R)+2):
        a,b=F(N*h-1,N*v),F(N*h+1,N*v)
        if a<R and b>L:
            yield a,b,v,h
def first(A,L,R):
    # Strict open intervals. Touching alone never erases an equality point.
    cover=sorted(e for v in A for e in holes(v,L,R))
    x=L
    for a,b,v,h in cover:
        if a<x<b:x=b
    return None if x>R else x
def test(key,A,expected,hops):
    M=A[-1];u=A[2];a=pow(M,-1,p)
    assert gcd(*A)==1 and [v%p for v in A]==[2,1,3,5,4] and a==3
    assert (N-1)*u>M
    j=a*M//p
    def win(i):
        return F(N*i+1,N*M),F(N*i+N-1,N*M)
    L,R=win(j)
    assert L==F(a,p)+F(N-1,N*p*M)
    assert first((u,),L,R) is None and not bad(u,win(j+1)[1])
    small=next((F(b,d) for d in range(2,13) for b in range(1,d) if direct(A,F(b,d))),None)
    assert small==(F(1,10) if key=='A' else None)
    print(key,A,'anchor',j,'small <= 12',small)
    t=L
    for i in range(hops+1):
        vs=[v for v in A if bad(v,t)]
        print(' step',i,t,'bad',vs)
        if not vs:break
        t=max(F(N*int(v*t+F(1,2))+1,N*v) for v in vs)
    assert i==hops and not vs and t==expected and direct(A,t)
    assert all(first(A,*win(k)) is None for k in range(j,int(M*t)))
    assert first(A,*win(int(M*t)))==t
    if key=='C':
        assert first((1092,1710),L,win(j+1)[1]) is None
    print(' first safe window index from anchor',int(M*t),'D3 folded',
          [min(v*t.numerator%t.denominator,(-v*t.numerator)%t.denominator) for v in A])
if __name__=='__main__':
    if not __debug__: raise SystemExit('Enable assertions')
    for case in cases:test(*case)
    print('PASS: 3 records, no universal claim')
