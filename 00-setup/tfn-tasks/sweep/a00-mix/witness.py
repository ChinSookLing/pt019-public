"""Candidate reader and named checks for MIX. All tests are exact integers."""
from base.read import read, minfold, dyadic_count
from fractions import Fraction
from math import gcd

def mix(N,rows):
    # The bound and odd count apply to the supplied absolute values after
    # deduplication. If necessary divide by the gcd, and map time back.
    V={abs(x) for x in rows}
    assert 4<=N and 1<=len(V)<N and 0 not in V
    g=gcd(*V)
    for f in sorted({1,g,g//2 if g%2==0 else g}):
        W={v//f for v in V}
        if max(W)>2*N or 5*sum(v%2 for v in W)>N:continue
        eq=W==set(range(2,2*N,2))
        if eq:
            t,why=Fraction(1,2*N),'even progression'
        else:
            t,why=read(N,W,strict=True)
            assert N*minfold(W,t)>t.denominator
        assert t.denominator<=16*N**3
        a=t/f
        assert N*minfold(V,a)>=a.denominator+int(not eq)
        return a,why
    return None

if __name__=='__main__':
    for N in [10,11]:
        rows=set(range(2,2*N,2))-{4,12}|{15,13 if N==10 else 17}
        assert len(rows)==N-1
        a,why=mix(N,rows)
        u=Fraction(1,12) if N==11 else Fraction(5,12)
        assert N*minfold(rows,u)>u.denominator
        print('joint obstruction',N,a,why,'explicit',u,'min',Fraction(minfold(rows,u),u.denominator))
    for r in [4,5,16,64]:
        N=20*r
        S=range(N+4,N+16*r+5,4)
        z=N//2+1
        for m in (0,2*r,4*r):
            odds=set(range(1,2*m,2))|set(range(2*N-2*(4*r-m)+1,2*N,2))
            V=set(range(2,2*N+1,2))-set(S)|odds
            assert len(V)==N-1 and gcd(*V)==1 and max(V)==2*N
            assert sum(v%2 for v in V)==4*r and 8*len(odds)>N
            freq=[0]*(N+1)
            for d in range(1,N+1):
                freq[d]=sum(i in V for i in range(d,2*N+1,d))
                assert freq[d]>=dyadic_count(N//d)
            a=Fraction(z,N+4)
            assert N*minfold(V,a)>a.denominator
            b,why=mix(N,V)
            print('boundary',N,'low odds',m,'direct',a,'reader',b,why)
    assert mix(9,[-2,4,6,8,10,12,14,16])[0]==Fraction(1,18)
    assert mix(9,[-20,40,60,80,100,120,140,160])[0]==Fraction(1,180)
    assert mix(5,[1,2,3,4]) is None
    assert mix(12,[1,3,4,6,8,10,12,14,16,18,20]) is not None
    print('witness TEST OK')
