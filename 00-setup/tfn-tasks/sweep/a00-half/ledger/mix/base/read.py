"""Integer witness reader for the two sufficient tests in BREAK.
Normalized DISTINCT positive speeds. Polynomial in the value N when V<=2N.
Use inside this bound only. Returning None says nothing about infeasibility.
"""
from math import gcd
from fractions import Fraction

def minfold(V,t):
    a,D=t.numerator,t.denominator
    return min(min(a*v%D, -a*v%D) for v in V)

def dyadic_count(x):
    a=0
    while x:
        a+=x-x//2
        x//=4
    return a

def read(N,V,strict=False):
    assert not strict or N>=4
    V=set(V)
    assert N>=2 and 0<len(V)<N and 1<=min(V) and max(V)<=2*N
    def take(a,D,why):
        t=Fraction(a,D)
        assert 0<t<1 and N*minfold(V,t)>=t.denominator+int(strict)
        return t,why
    def shift(d,j,k=2):
        if strict:
            return take(4*N*(k*N*j-1)-1,4*N*d*k*N,('open shift',d,j,k))
        return take(k*N*j-1,d*k*N,('shift',d,j,k))
    if N==2:
        return take(1,2*min(V),'two')
    if min(V)>=3:
        return take(1,3*N-int(strict),'min')
    for d in range(2,N+1):
        if d in V: continue
        if 3*d<=N and 2*d not in V:
            return shift(d,1,3)
        if 2*d not in V and 3*d not in V:
            if 2*d<=N: return shift(d,1,4)
            if not strict or d<N: return take(1,d,('no multiple',d))
    for s in range(2,2*N+1-int(strict),2):
        if s in V: continue
        if s>N:
            for r in range(1,s//2+1):
                if gcd(r,s)>1: continue
                if not any(v in V for u in (r,s-r) for v in range(u,2*N+1,s)):
                    return take(pow(r,-1,s),s,('unit',s,r))
        elif 2*s>N:
            for b in range(2*N-2*s+1,2*N-s+1):
                if b not in V and b+s not in V and gcd(b,s)==1:
                    return shift(s,pow(b,-1,s))
        else:
            for b in range(N-s//2+1,2*N-s+1):
                d=b+s
                if b in V or d in V or gcd(b,s)!=1: continue
                if b<=N:
                    return shift(b,pow(s,-1,b))
                if b+d<=3*N-int(strict):
                    return take(pow(b,-1,b+d),b+d,('sum',s,b,d))
                if d+s not in V:
                    return take(pow(s,-1,d),d,('right',s,b,d))
                if b-s not in V:
                    return take(pow(s,-1,b),b,('left',s,b,d))
    return None

def certify(N,V,strict=False):
    V=set(V)
    assert len(V)<=N-1
    e=sum(v%2==0 for v in V)
    o=len(V)-e
    assert (int(strict)<=o and 8*o<=N) or any(sum(v%a==0 for v in V)<dyadic_count((N-int(strict))//a)
                          for a in range(1,N+1))
    result=read(N,V,strict)
    assert result is not None
    return result

if __name__=='__main__':
    V={1,4,6,7,8,9,10,11,12,17,23}
    assert all(any(v%d==0 for v in V) for d in range(2,13))
    assert all(sum(v%d==0 for v in V)>=dyadic_count(12//d) for d in range(1,13))
    for t,blocked in [(Fraction(10,19),[17]),(Fraction(11,21),[23]),
                     (Fraction(19,40),[17,23]),(Fraction(13,28),[])]:
        a,D=t.numerator,t.denominator
        hits=[v for v in sorted(V) if 12*min(a*v%D,-a*v%D)<D]
        assert hits==blocked
        print('N=12',t,'hit',hits,'min',Fraction(minfold(V,t),D))
    # q=3N. The next residue gives equality, not a strict witness.
    V=set(range(1,12))-{2}|{15}
    t=Fraction(17,36)
    assert minfold(V,t)==3
    print('N=12 boundary',t,'min',Fraction(minfold(V,t),t.denominator))
    for m in (2,7,64,1024):
        n=8*m
        V=(set(range(2,2*n+1,2))-set(range(8*m+4,12*m+5,4)))|set(range(1,2*m,2))
        assert len(V)==n-1 and gcd(*V)==1 and max(V)==2*n
        assert all(q in V or 2*q in V for q in range(2,n+1))
        assert sum(v%2 for v in V)==m
        t=Fraction(4*m+1,8*m+4)
        assert n*minfold(V,t)>=t.denominator
        u,why=certify(n,V,strict=True)
        print('N',n,'odds',m,'direct',t,'reader',u,why)
    for m in (1,5,64):
        n=12*m
        V={2*s for s in range(n//2+2,n+1,2)}|set(range(1,18*m-2,2))
        assert len(V)==n-1 and max(V)==2*n
        assert sum(v%2==0 for v in V)==3*m<dyadic_count(n//2)
        u,why=certify(n,V,strict=True)
        print('N',n,'evens',3*m,'required',dyadic_count(n//2),'reader',u,why)

    for n,W in [(9,{1,2,3,4,5,6,7,8}),(12,{1,4,6,7,8,9,10,11,12,17,23}),
                (10,{2*j for j in range(1,10)})]:
        print('boundary CHECK',n,read(n,W),read(n,W,strict=True))
    # d=N is missing, 2N is not. A displacement turns the equality into a strict point.
    n=16
    W=set(range(2,33,2))-{16,20,24}|{1,3}
    assert len(W)==15
    print('open shift at missing N',certify(n,W,strict=True))
