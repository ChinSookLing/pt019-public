"""DOUBLE. Exact integer checks of the claims in the accompanying note."""
from math import gcd, lcm
from fractions import Fraction as F

def level(n, v, t):
    a,d=t.as_integer_ratio()
    return n*min((v*a)%d,(-v*a)%d)-d

def guard(n,B,C,t,s,strict=False):
    k=len(B)
    assert len(C)+k==n-1
    assert gcd(*C)==1
    D=s.denominator
    for y in B:
        for r in range(1,k):
            z=(s.numerator*y*r)%D
            assert n*min(z,D-z)>=(3 if r%2 else 2)*D
    tags=[t+i*s for i in range(k)]+[2*t+(k-1)*s]
    lost=[]
    for a in tags:
        assert all(level(n,v,a)>=int(strict) for v in C)
        lost.append([v for v in B if level(n,v,a)<0])
    assert all(len(x)==1 for x in lost[:-1]) and lost[-1]==[]
    assert sorted(sum(lost[:-1],[]))==sorted(B)
    e=min(level(n,v,tags[-1]) for v in B+C)
    assert e>0 if strict else e==0
    return lost,tags

def standard():
    count=0
    for n in range(7,402,2):
        a=pow(n-2,-1,4*n)
        B=[n-2,n-6]
        C=[v for v in range(1,n) if v not in B]
        lost,times=guard(n,B,C,F(a,4*n),F(1,2))
        assert lost==[[n-2],[n-6],[]]
        assert times[-1].denominator==n
        count+=1
        if n==7: print('AP n=7:',[str(t%1) for t in times],lost)
    print('AP odd from 7 to 401:',count)

def split():
    total=tagcount=0
    for n in [7,8,9,10,13,14,16,20,31,32,43,60,61,81,100,160,240]:
        L=100*n**3*lcm(*range(1,2*n+1))
        for k in sorted({2,4,6,2*((n-1)//6)}):
            if 3*k>=n:continue
            B=[L+2*i for i in range(k)]
            C=[1,n*L]+[k*L+2*k*i+1 for i in range(n-k-3)]
            assert len(set(C+B))==n-1 and all(L%q==0 for q in range(1,2*n+1))
            assert all(min(y for y in B+C if y%d==0)==L for d in range(2,n))
            assert all((n*L*(F(1,d)+F(1,n*L)))%1==0 for d in range(2,n))
            t=F(1,2*k)+F(1,3*k*n*L)
            lost,T=guard(n,B,C,t,F(1,k*L),True)
            assert lost[:-1]==[[B[(-j)%k]] for j in range(k)]
            total+=1
            tagcount+=len(T)
    print('GCD=1 family:',total,'cases,',tagcount,'times')

def lift():
    sets=hits=0
    for p,a,e in [(2,1,1),(2,2,1),(2,3,2),(2,4,3),(3,1,1),(3,2,2),(5,1,2)]:
        q=p**a
        n=q*(1+p**e)
        tags=[(r,j) for r in range(e+1) for j in range(q) if not r or j%p]
        assert len(tags)==q+e*(q-q//p)
        for y in range(1,q):
            # Check pair residue obstruction directly, including nonunits.
            g=gcd(q,y)
            for r,j in tags:
                assert sum(y*(j-u)%q==0 for s,u in tags if s==r)<=g
                for s,u in tags:
                    if r<s: assert y*(u-p**(s-r)*j)%q!=0
            sets+=1
            for m in range(2*n):
                t=F(m,2*n)
                bad=[(r,j) for r,j in tags if level(n,y,(p**r*t+j)/q)<0]
                assert len({r for r,j in bad})<=1 and len(bad)<=g
                hits+=1
    print('Prime-power shift orders:',sets,'row and phase checks:',hits)

if __name__=='__main__':
    standard()
    split()
    lift()
    print('DOUBLE CHECKS OK')
