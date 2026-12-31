from gate25 import *
from gate24 import plan
from random import Random
from collections import Counter
rng=Random(25)
for _ in range(5000):
    m=rng.randrange(2,80); n=rng.randrange(80)
    a,b=[rng.randrange(-500,501) for _ in range(2)]
    c=rng.randrange(1,m)
    z=[(a*i+b)//m for i in range(n)]
    assert moments(n,m,a,b)==(sum(z),sum(i*j for i,j in enumerate(z)),sum(map(C,z)))
    assert periodic(n,a,b,m,c)==sum(c*((a*i+b)//m)+min(c,(a*i+b)%m) for i in range(n))
print('moments and periodic 5000 PASS')
hist=Counter()
for i in range(1200):
    N=rng.randrange(2,10)
    V=tuple(rng.choice((-1,1))*rng.randrange(1,30) for _ in range(N-1))
    U=norm(V)[1]
    j=rng.randrange(1,len(U)+1)
    if i%2==0:j=max(1,len(U)-1)
    W=rng.sample(U,j)
    L=F(rng.randrange(40),40);R=F(rng.randrange(int(40*L),40),40)
    t,info=slab(V,W,L,R)
    end=info['end']
    cand={L}
    for v in U:
        for k in range(v):
            x=F(N*k+1,N*v)
            if L<=x<=end:cand.add(x)
    first=min((x for x in cand if ok(N,V,x)),default=None)
    if info['state']=='empty':assert first is None
    if info['state']=='first':assert first==t
    if t:assert first<=t<=end and t>=L and ok(N,V,t)
    if len(U)-j<=1:assert first==t
    hist[info['state']]+=1
print('slabs 1200',hist)
hist=Counter()
for i in range(600):
    n=rng.randrange(3,8);V=tuple(rng.sample(range(1,10),n-1))
    W=V[:rng.randrange(1,len(V))]
    L=F(rng.randrange(7),8);R=F(7,8)
    end,rows=bands(n,W,L,R)
    tail=sorted(set(V)-set(W))
    D,score=setup(n,V,tail,rows)
    a=rng.randrange(D);b=rng.randrange(a,D)
    if i%2==0:a,b=0,D-1
    pts=[q for q in range(max(a,ceil(L*D)),min(b,floor(end*D))+1)
          if all(n*min(v*q%D,-v*q%D)>=D for v in W)]
    votes=[sum(n*min(v*q%D,-v*q%D)<D for q in pts) for v in tail]
    assert score(a,b)==(len(pts),votes,len(pts)-sum(votes))
    hist['nonempty' if pts else 'empty']+=1
print('grid 600',hist)
for n in range(6,24,2):
    V=family(n);t,h=packet(V)
    assert t and ok(n,V,t) and plan(V) is None
    print(n,h['windows'],h['slack'],h['size'],h['steps'],t)
for n,b in [(6,256),(8,64),(12,32)]:
    V=family(n,2**b);t,h=packet(V)
    assert t and ok(n,V,t) and plan(V) is None
    print('large',n,b,h['windows'],h['steps'])
for n in range(6,24,2):
    V=family(n)
    t,h=packet(V,True)
    assert t and h['free']==0 and ok(n,V,t)
    print('whole',n,h['size'],h['slack'],t)
    K=V[1]
    for r in range(1,n//2-1):
        U=V[:-r]+tuple(rng.randrange(4*n**3*K,10**8*n**3*K) for _ in range(r))
        t,h=packet(U,True)
        assert t and h['free']==r and ok(n,U,t)
print('free tails 45 PASS')
for i in range(500):
    N=rng.randrange(4,10);n=rng.randrange(1,30)
    V=tuple(rng.sample(range(1,20),N-1))
    W=V[1:];T=F(rng.randrange(1,11),100)
    rows=[(n,F(1,50),F(1,200),F(1,50),F(1,200))]
    D,score=setup(N,V,W,rows,T)
    pts=[F(1+4*i,200) for i in range(n)]
    votes=[sum(not F(1,N)<=w*t%1<=1-F(1,N)-w*T for t in pts) for w in W]
    assert score(0,D-1)==(n,votes,n-sum(votes))
print('erosion 500 PASS')
for n in (6,8,10,12):
    V=family(n);K=V[1]
    t,h=packet(V,True)
    a=F(1,n);T=h['hold'];i=ceil(K*(a+F(1,3*n*n))+a)
    b=(i-a)/K-T
    rows=[(h['size'],F(1,K),b,F(1,K),b)]
    D,f=setup(n,V,V[n//2+1:],rows,T)
    assert f(0,D-1)==(h['size'],h['votes'],h['slack'])
    print('index',n,h['steps'],t)
t,h=packet(family(6,2**256),True)
print('large index',h['size'],h['steps'])
print('multi gap',slab((1,3,7),(1,),0,F(1,2)))
print('80000',slab((1000000,1000002,1000004,10),(1000000,1000002,1000004),F(1,5),F(6,25)))
rng=Random(24);hist=Counter()
for n in range(3,11):
    for i in range(50):
        V=tuple(rng.choice([-1,1])*rng.randrange(1,30)*10**rng.randrange(6) for _ in range(n-1))
        rng.randrange(-200,200)
        if plan(V) is not None:continue
        t,m=forge(V)
        if t:assert ok(n,V,t)
        hist[m]+=1
print('R24 plan misses',hist)
