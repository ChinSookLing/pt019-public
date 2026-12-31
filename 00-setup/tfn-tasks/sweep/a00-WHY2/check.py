from lift import *
from random import Random
if not __debug__:raise RuntimeError('Run without -O')
r=Random(270122)
def brute(N,w,a,d):
    b=w*a%d
    return int(N*min(b,d-b)<d)
def sums():
    for _ in range(5000):
        N=r.randrange(2,18);D=r.randrange(1,75);g=r.randrange(1,38)
        w=r.randrange(1,300);a=r.randrange(0,D);n=r.randrange(g+1)
        assert row_j(N,D,a,g,w,n)==sum(brute(N,w,a+D*j,D*g) for j in range(n))
        assert row_a(N,D,g,w,a)==sum(brute(N,w,b+D*j,D*g) for b in range(a) for j in range(g))
        diff=row_a(N,D,g,w,a+1)-row_a(N,D,g,w,a)
        h=gcd(w,g);p=g//h
        assert diff<=h*((2*p+N-1)//N)
    print('Two direct counts, ceiling bound: 5000 PASS')
def joint():
    adv=None;via=None
    for _ in range(1800):
        N=r.randrange(4,14);g=r.randrange(1,14);D=r.randrange(2,24)
        W=[r.randrange(1,90) for _ in range(r.randrange(1,N))]
        T=terms(N,W,True)
        for x in range(D*g):
            fc=sum(s*brute(n,w,x,D*g) for s,n,w in T)
            assert int(any(brute(N,w,x,D*g) for w in W))<=fc
        a=r.randrange(1,D)
        true=sum(sum(s*brute(n,w,i,D*g) for s,n,w in T) for i in range(D*g) if i%D<a)
        assert true==bill_a(T,D,g,a)
    print('Overlap cases: 1800 PASS')
def examples():
    for n in (5,6,7,8,11,13,26,43,44,45,80,121,142):
        U=[1+2*j for j in range(n//2)]
        W=[1+i*n for i in range(n-1-len(U))]
        V=[n*u for u in U]+W
        y=automatic(n,V); assert y and d3(n,V,y)
    print('Exact halves: 13 PASS')
    # A bounded core with very large additional speeds.
    n=7;G=10**100+1
    U=[1,2,3];W=[G+1,2*G+1,3*G+1]
    y=attach(n,G,U,W,F(1,4))
    print('Large g',G,'time',y)
    assert y
    for N in range(4,20):
        k=N//2
        for _ in range(40):
            U=[r.randrange(1,10**12) for _ in range(k)]
            W=[1+N*r.randrange(1,10**12) for _ in range(N-1-k)]
            V=[N*u for u in U]+W
            t=automatic(N,V); assert t and d3(N,V,t)
    print('Unbounded-form tests: 640 PASS')
    for N in range(5,16):
        for _ in range(5000):
            g=r.randrange(2,12)
            U=[1,2]; W=sorted(set(r.randrange(1,45) for _ in range(N-3)))
            if len(W)!=N-3 or any(w%g==0 for w in W) or gcd(g,*W)!=1:continue
            t=F(1,3)
            if attach(N,g,U,W,t,n=3,credit=False) is not None:continue
            y=attach(N,g,U,W,t,n=3)
            if y is not None:
                print('Credit example',N,g,U,W,t,y)
                return
    raise AssertionError
sums();joint();examples()
