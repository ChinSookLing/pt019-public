from gate24 import *
from random import Random
from itertools import product
from collections import Counter
from bridge23 import prefix
rng=Random(24)
def direct(n,V,s,R):
    if ok(n,V,s):return s
    return min((x for v in V for k in range(floor(s*v),floor(R*v)+1)
                if s<=(x:=F(n*k+1,n*v))<=R and ok(n,V,x)),default=None)
hist=Counter()
for n in range(6,23):
    for m in (n*n,n*n+1,2**256,2**2048):
        V=family(n,m)
        assert prefix(V)[1]=='OPEN'
        t,k=repair(V)
        s=F(n+1,n*(n-1))
        K=V[-1]-n
        b=F(ceil(s*K),K)
        assert t==direct(n,V,s,b)
        hist[k]+=1
print('family',hist)
for K in range(1000,1500,5):
    V=trap(K)
    assert direct(5,V,F(1,5),trap_time(K))==trap_time(K)
print('trap exact 100')
for K in (1000,10000,100000,1000000):
    V=trap(K);a=K-6;t=F(1,5);c=Counter();steps=0
    while t<F(21,100):
        b=release(5,V,t)
        w=(K,a,K-3)[steps%3]
        assert b==F(5*floor(w*t+F(1,2))+1,5*w)>t
        c[w]+=1
        t=b+F(5,a)
        assert t<trap_time(K)
        steps+=1
    print('trap',K,'rounds',steps,'a visits',c[a],'earliest',trap_time(K))
def brute(V):
    n,U=norm(V)
    cand=[]
    for sep in product((0,1),repeat=len(U)-1):
        j=len(U);T=F(0)
        for i in reversed([0]+[k+1 for k,b in enumerate(sep) if b]):
            L=charge(n,U[i:j],T)
            if L is None:break
            T+=L;j=i
        else:cand.append(T)
    return min(cand,default=None)
hist=Counter()
for n in range(3,11):
    for _ in range(50):
        V=tuple(rng.choice([-1,1])*rng.randrange(1,30)*10**rng.randrange(6) for i in range(n-1))
        z=plan(V)
        assert (z[0] if z else None)==brute(V)
        start=F(rng.randrange(-200,200),137)
        t,log=blocks(V,start)
        if z:
            assert ok(n,V,t) and t>=start
            hist['hit']+=1
        else:hist['OPEN']+=1
print('DP comparison',hist)
for n in range(6,68,2):
    k=n//2
    for K in (n**4,2**256+n**4):
        V=(*range(1,k),*range(K,K+k-1),2*n*K)
        t,log=blocks(V)
        assert t is not None and ok(n,V,t)
        if K==n**4:assert 2*K<n*(n-1)*horizon(n,k)*(k-1)
print('three blocks 62 PASS')
rng=Random(2301)
hist=Counter()
for n in [7,8,9,10,12]:
    for i in range(100):
        V=(1,*sorted(rng.randrange(10**5,10**6)*10**rng.randrange(0,10) for _ in range(n-2)))
        t,k,log=prefix(V)
        if k!='OPEN':continue
        a,c=repair(V)
        b,_=blocks(V)
        f,kind=forge(V)
        hist[(c,b is not None,kind)]+=1
        print('old',n,i,'repair',a,'blocks',b,'forge',f,kind)
        if f:assert ok(n,V,f)
print('old prefix OPEN',hist)
