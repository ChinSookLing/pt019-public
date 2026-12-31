"""PT019-SWEEP-SIFT. Targeted integer or exact rational checks only."""
from fractions import Fraction as Q
from math import gcd,prod

def primes(bound):
    ans=[]
    for x in range(2,bound+1):
        if all(x%p for p in ans if p*p<=x):
            ans.append(x)
    return ans

def fdist(x):
    y=x%1
    return min(y,1-y)

def bad(w,t,n):
    r=(w*t.numerator)%t.denominator
    return n*min(r,t.denominator-r)<=t.denominator

def cum(x,n):
    b=Q(1,n)
    i=x//1
    r=x-i
    return 2*i*b+min(r,b)+max(0,r-1+b)

def mass(w,x,y,n):
    return (cum(w*y,n)-cum(w*x,n))/(w*(y-x))

def sieve_demo():
    d=10**12+1
    a,m=40000,2
    n=d+a
    v=m*d
    K,U=65536,8192
    pairs=[(a,m),(17000,2),(13001,3),(11003,4),(5001,7),(997,25),(81,127),(6,10001)]
    G=[b*(n-ap) for ap,b in pairs]
    P=max(ap*b for ap,b in pairs)
    assert P==m*a and P<8*K and 64*K<=n and 32*K*U<=n
    assert len(set(ap for ap,b in pairs))==len(G)
    assert all(ap<6*K and b>=2 for ap,b in pairs)
    S=[s for s in range(P//2+1,5*P//8+1) if gcd(s,d*primeprod)==1]
    assert len(S)==930 and S[:2]==[40009,40013]
    extra=[n,v+S[0],n*v]
    Vhi=G+extra
    missing={ap for ap,b in pairs}|{47000,48000,49000}
    assert len(missing)==len(set(Vhi))==len(Vhi)
    assert all(w>=n and (w%d or w>=v) for w in Vhi)
    rem=[w for (ap,b),w in zip(pairs,G) if b>U]+extra
    assert len(S)>20*(len(extra)+Q(P,U))
    print('local example only: N,d,P,K,U',n,d,P,K,U)
    print('removed N-a for a in',sorted(missing),'added',Vhi)
    print('s count',len(S),'residual bound',20*(len(extra)+Q(P,U)))
    def t(s,L):
        assert gcd(d,s)==1
        j=-pow(s,-1,d)%d
        assert (s*j+1)%d==0
        return Q(j,d)+L/(n*v)
    top=1+Q(K,2*n)
    mid=1+Q(K,4*n)
    # Certify the whole range 1..N-1 except d, without enumerating it.
    assert n-1<2*d and (n-1)*top<v
    assert all(a<s and s*top<P and d+s>n for s in S+[46000])
    for s,L,expected in [(46000,mid,[1]),(S[0],Q(1),[0,9,10]),(S[0],mid,[9]),(S[1],mid,[])]:
        time=t(s,L)
        obs=[i for i,w in enumerate(Vhi) if bad(w,time,n)]
        print('s',s,'lambda',L,'weak misses',obs,'t',time)
        assert obs==expected
    # Check the complete closed shift band for every bounded competing multiplier.
    tot=[0 for w in rem]
    for s in S:
        lo=t(s,Q(1));hi=t(s,top)
        for (ap,b),w in zip(pairs[1:],G[1:]):
            if b<=U:
                assert gcd(b,s)==1
                assert mass(w,lo,hi,n)==0 and not bad(w,lo,n) and not bad(w,hi,n)
        for i,w in enumerate(rem):
            tot[i]+=mass(w,lo,hi,n)
    print('residual mass sums',list(map(str,tot)))
    assert max(tot)<=20
    # Omission of the factor sieve. The competing small row with a'=17000, b=2 blocks.
    assert 46000==2*(a-17000) and gcd(46000,d)==1
    assert mass(G[1],t(46000,Q(1)),t(46000,top),n)==1

def jump_demo():
    n=1000003
    a,m,s=10,2,17
    ap,b=2,17
    d=n-a
    j=-pow(s,-1,d)%d
    w=b*(n-ap)
    t=Q(j,d)+Q(1,n*m*d)
    r=(a-ap)*b//s
    assert fdist(w*t)<Q(1,n)
    assert r*s==b*(a-ap) and b%s==0 and a*m<b*ap<s*a*m
    assert n*m*r-w==n*(b//s)*(m*(a-ap)-s)+b*ap
    print('prime jump N,s,t,r,Z,P_a,P_other',n,s,t,r,m*(a-ap)-s,m*a,b*ap)

def tight(n,pairs):
    # Verify all hypotheses of the tight family without expanding [1,N-1].
    assert len({a for a,m in pairs})==len(pairs)
    assert n%2==0
    for a,m in pairs:
        d=n-a
        assert a>=2 and m>=2 and a%2==0 and d>m*a and 2*d>n
        assert d%prod(primes(m*a))==0
        assert all(gcd(d,s)>1 for s in range(2,m*a+1))
        assert n*fdist(Q(m*d,n))>=1
    print('tight family',n,pairs,'P',max(a*m for a,m in pairs))
    assert len({m*(n-a) for a,m in pairs})==len(pairs)

def peak_test(n,pairs):
    # A peak of the lower envelope is a half-integer phase or a crossing of opposite slopes.
    V=sorted((set(range(1,n))-{n-a for a,m in pairs})|{m*(n-a) for a,m in pairs})
    assert len(V)==n-1
    D={v+w for v in V for w in V}
    best=Q(0)
    for q in D:
        for j in range(1,q//2+1):
            r=min(min(j*v%q,-j*v%q) for v in V)
            best=max(best,Q(r,q))
    assert best==Q(1,n)
    print('independent peak check',n,best)

def constants():
    factor=lambda p:1+((Q(p,p-1))**8-1)/p
    assert factor(3)<10 and factor(5)<2 and factor(7)<Q(3,2)
    assert 10*(Q(11,10)**8-1)<12
    assert 2**27>1600*2**14
    assert 2**18*16>=2**22
    assert 120*24*14**2 < 2**20
    print('rational constants OK')

if __name__=='__main__':
    constants()
    primeprod=prod(primes(8192))
    sieve_demo()
    jump_demo()
    tight(32,[(2,3)])
    peak_test(32,[(2,3)])
    tight(510518,[(2,2),(8,2)])
    tight(prod(primes(100))+2,[(2,50)])
    print('TEST OK')
