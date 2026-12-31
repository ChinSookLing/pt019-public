from gate27 import *
from random import Random
from math import lcm
from audit27 import intervals
rng=Random(27)
hist=Counter()
for n in range(3,23):
    for i in range(100):
        x=rng.randrange(2,n+1)
        w=x*rng.randrange(1,80)
        V=(w,*[rng.choice([-1,1])*rng.randrange(1,500) for _ in range(n-2)])
        t,mode,data=unitgate(V,x)
        hist[mode]+=1
        w=min(abs(v) for v in V if v%x==0)
        def valid(k):
            z=F(k,x)-F(1,n*w)
            return all(n*min(z*v%1,-z*v%1)>=1 for v in V)
        A=[k for k in range(1,x) if gcd(k,x)==1]
        good=[k for k in A if valid(k)]
        if mode=='fixed':assert not good
        else:
            h,R=data
            assert [k for k in A if all(k%d!=b for d,b in R)]==good
            assert h==len(A)-sum(k%d==b for k in A for d,b in R)
            assert (t is not None)==(h>0)
print('votes',hist)
for n in (5,7,11,13,17,19,23,29,31,37,41,43,47):
    w=lcm(*range(1,n+1));r=(n-3)//2
    V=(w,*[1+n*i for i in range(n-2-r)],*[w*2**(256+i)+i+1 for i in range(r)])
    t,mode,data=unitgate(V,n)
    assert t and all(any(v%d==0 for v in V) for d in range(2,n+1))
    assert all(n*(v*t%1)>1 for v in V)
    print('prime',n,r,data[0],t)
V=(1,12,23)
assert all(unitgate(V,x)[0] is None for x in [2,3,4])
print('miss',V,intervals(V))
for h in range(2,7):
    for m in range(2,5):
        x=lcm(*range(h,h*m+1))
        n=x+h
        if n<=500:assert replace(n,x,m*x)[1]=='units'
print('tight h=2..6 m=2..4 within n<=500 PASS')
