"""Rational checks for the sparse rank tests and exact time readout.
Python 3.12, no external dependencies. This file does not expand Fourier products.
"""
from math import factorial,comb,isqrt
from fractions import Fraction as F
from itertools import product
from decide import decide

def par(N,half=False):
    assert N>=4
    if half:
        d=2
        while factorial(d+1)<32*N:d+=2
        return N//2+1,d,128*N*N*(1+isqrt(N-1)),F(1,32*N*N),F(1,8*N)
    return (2*N+2)//3,4,1024*N,F(1,128*N),F(1,128)

def bon(m,d,p):
    return sum(comb(m,j)*(-p)**j for j in range(min(d,m)+1))

def check_bounds(N,half):
    m,d,M,eta,gamma=par(N,half)
    r=N-1-m;p=F(2,N)
    assert r>=0 and p/2+eta<F(1,2)
    mean=bon(m,d+1,p)-r*p*bon(m-1,d,p)
    loss=N*eta+3/(16*M*M*eta**2)
    a=F(1) if half else F(4,3)
    e=a**(d+2)/factorial(d+2)+r*p*a**(d+1)/factorial(d+1)
    # elementary lower bound for the ideal average, without large powers
    bound=(F(1,4*N) if half else F(1,20))-e
    assert 0<gamma<bound-loss<=mean-loss
    return d+1

def indicator_checks():
    # pointwise Bonferroni signs for all patterns, including omitted pivots
    cases=0
    for m in range(1,9):
        for d in (2,4,6,8):
            for vv in product((0,1),repeat=m+2):
                k=sum(vv[:m])
                def poly(j,k):
                    return sum((-1)**i*comb(k,i) for i in range(j+1))
                q=poly(d+1,k)-vv[m]*poly(d,k-vv[0])-vv[m+1]*poly(d,k-vv[m-1])
                assert q<=int(sum(vv)==0)
                cases+=1
    return cases

def kernel_checks():
    for M in range(2,101):
        h=range(1-M,M)
        val=lambda j:max(0,M-abs(j))
        c0=sum(val(j)**2 for j in h)
        c1=sum(val(j)*val(j+1) for j in h)
        assert 3*c0==M*(2*M*M+1) and c0-c1==M
        assert F(c0-c1,8*c0)<F(3,16*M*M)

def family(N):
    # 1,2,3 span rank 2 in the short-relation subspace.
    # The other speeds have separate high digits. The exact rank follows by
    # reducing any relation modulo B, then repeatedly dividing by B.
    m,d,M,eta,gamma=par(N)
    H=2*M-2
    B=1+H*(N+6)
    tail=tuple(range(N//2+1,N+1))
    tail+=(1,)*(N-4-len(tail))
    u=(1,2,3)+tuple(c*B**i for i,c in enumerate(tail,1))
    assert 6*H<B and N*H<B and len(u)==N-1 and N-3>=m
    assert all(any(x%h==0 for x in u) for h in range(2,N+1))
    t,negative,stats=decide(u)
    assert t and negative is None
    a,b=t.as_integer_ratio()
    rem=min(min(a*v%b,(-a*v)%b) for v in u)
    assert 0<a<b and N*rem>=b
    return (N,B,u[-1].bit_length(),a,b,rem)

def core_checks():
    # Small deterministic part of the infinite family only.
    for ell in range(13,26):
        N=2**ell
        s=64+12*ell
        H=2048*N-2
        assert 8*s<N-1-(2*N+2)//3
        assert (1<<s)//N > 5*(2*H)**5*N**4
        assert (N+1)//2 < N-1-8*s
    # Within the dyadic core one set of eight disjoint pairs has enough spread.
    for r in range(1,5001):
        x=F(1,32)+F(15*r,32*5000)
        d=1 if x>=F(1,8) else 4
        def dist(z):return min(z%1,(-z)%1)
        assert dist(d*x)>=F(1,8)
        assert sum(dist(i*x) for i in range(1,17))>=1

if __name__=='__main__':
    kernel_checks()
    print('kernel identities M=2..100')
    print('pointwise patterns',indicator_checks())
    for half in (False,True):
        vals=[check_bounds(N,half) for N in range(4,4097)]
        print('half' if half else 'two thirds','bounds',len(vals),'orders',sorted(set(vals)))
    core_checks()
    print('core size/choices 13 dyadic cases, core distances 5000 rational points')
    for N in (9,10,12,16):
        print('N,B,maxbits,a,D,min',*family(N))
