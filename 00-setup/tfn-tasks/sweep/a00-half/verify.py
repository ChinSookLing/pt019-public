"""PT-019 HALF. Exact targeted checks. No enumeration of velocity lists."""
from fractions import Fraction as F
from math import gcd,isqrt,prod

def fold(t):
    r=t%1
    return min(r,1-r)

def T(x):
    return 0 if not x else x-T(x//2)

def Fodd(s):
    a=s
    while a%2==0:
        a//=2
    v=F(1)
    k=3
    while k*k<=a:
        if a%k==0:
            v*=F(k-1,k)
            while a%k==0:a//=k
        k+=2
    if a>1:v*=F(a-1,a)
    return v

def constants():
    for inv,ex in [(10000,62),(50_000_000,413)]:
        # (10^92)*(15 sqrt(ell/N))^192 * N/ell
        assert 10**(92+ex)*15**192 < inv**95
        print('N/ell >=',inv,'unmarked/ell < 10^(-%d)'%ex)
    # Costs for rho<=1/100, N>=10000.
    r=F(1,100)
    assert r*(2+2*F(10000,9999)*(1+2/r))<5
    assert r*(2+2*F(10000,9999)*9)<5
    assert 8*r+14<15 and 4*r+9<10
    assert r*(1+F(10000,9999)*(1+1/r))<F(11,10)
    assert F(1,2)+r+F(11,10)<2
    assert F(1,450)-F(1,600)-F(1,10000)>F(1,2500)
    assert F(2,100)*F(46,100)-F(2,7000)-F(1,5000)>F(8,1000)
    assert 2*5000**2<=50_000_000
    # Primes up to 1024 with the full integer tail.
    ps=[n for n in range(17,1025) if all(n%k for k in range(2,isqrt(n)+1))]
    val=sum(F(1,p*p) for p in ps)+F(1,1024)
    assert val<F(22,1000)
    f=prod(F(p-1,p) for p in (2,3,5,7,11,13))
    assert f==F(5760,30030)
    N=50_000_000
    assert (N<2**26 and F(26*7,10)<19)
    # At N=50 million, 1+ln N<20. (1+ln N)/N decreases.
    lo=f/50*(1-F(22,80))-F(64,N)*(1+F(25,2)*20)
    assert lo>F(1,450)
    assert 7000**2<N
    assert F(23,100)*F(23,25)>F(21,100)+F(2,7000)
    assert F(133,200)+F(1,3)+F(1,450)>1+F(1,10000)
    assert F(29,N)+F(2,N)<F(1,10000)
    print('tail ppm <=',int(val*10**6)+1,'qualifying q/N count in ppm >=',int(lo*10**6))
    assert F(29,N)+F(1,10000)*(1+F(1,10**62))<F(1,9000)

def odd_examples():
    for N in (5,7,25,101):
        m=(N-1)//2
        xs=[F(j,N+1) for j in range(N+1) if gcd(j,m+1)==1]
        for a in [1,2]:
            vs=list(range(a,a+N-1))
            for x in xs:
                assert min(fold(v*x) for v in vs if not v%2)==F(1,m+1)
                for t in (x,x+F(1,2)):
                    assert any(fold(v*t)<F(1,N) for v in vs if v%2)
            t=F(1,N) if a==1 else F(1,N+2)
            assert min(fold(t*v) for v in vs)==(F(1,N) if a==1 else F(2,N+2))
        print('odd N',N,'all',len(xs),'even-optimal times blocked in both families')
    assert [s for s in range(2,10) if 24%s==0 and (24//s)*(10-s)<20]==[6,8]
    assert T(4)==3
    print('N=10 v=24 two marks on 6,8')
    r=1009
    N,s,b=21*r,10*r,180*r
    assert N>=10000 and N<3*s and 2*s<N and s%4==2 and s%3
    phi=s*Fodd(s)/2
    assert phi==4*(r-1) and phi**2>4*N
    assert b%8==4 and 18*r%4==2
    assert all(2<=q<N and b%q==0 and b//q*(N-q)<2*N for q in (2*s,18*r))
    print('expanded marks',b,'on',2*s,18*r,'v%8=',b%8)

def stripe():
    N=2**26
    s=32_212_262
    p=s//2
    assert p%2 and gcd(p,30030)==1 and Fodd(p)>F(23,25) and F(46,100)<F(s,N)<F(1,2)
    e=T(N//2)
    o=N-2-e
    h=o-N//2
    U=N+2*h-1
    assert 200*o>=133*N and 100*h<=21*N
    assert N-1==o+e+1
    assert s*2<=N and 4*s>N and 2*s>N//2 and N//4<s<=N//2
    # Kept evens <=N in every other dyadic band, so s is missing.
    # All low speeds <=U. A low nonmultiple can only fail at residue 1.
    lam=F(17,32)
    assert 2*lam>1 and 2*lam<N-1
    assert s+lam*U<2*N
    assert 1+3*s>U and lam*(1+2*s)<N-s
    a=32*N-17
    D=32*N*s
    x=F(a,D)
    assert F(1,N)<x<F(1,2)
    huge=D*10**150+1
    assert huge>2*N and fold(huge*x)==x
    assert fold(p*(x+F(1,2)))==F(17,64*N)<F(1,N)
    assert F(1,N)<fold(2*s*x)
    print('stripe',N,'e,o,h',e,o,h,'q',s,'strict time',x,'opposite blocker',p)
    # Concentration variant: keep odd 1 and p, increase h to 0.215N rounded up.
    hh=(215*N+999)//1000
    assert 21*N<100*hh and 100*(2*hh-2)<=44*N
    assert hh>h and 2<o-hh<N//2 and p<2*(o-hh)
    print("concentrated h",hh,"span",2*hh-2)
    # Old divisor quotas, verified symbolically by the proof in the report.
    for d in (1,2,3,8,137,991,N//3):
        X=(N-1)//d
        low=T(N//d) if d%2==0 else (N//d+1)//2+T(N//(2*d))
        assert low>=T(X)

if __name__=='__main__':
    constants()
    odd_examples()
    stripe()
