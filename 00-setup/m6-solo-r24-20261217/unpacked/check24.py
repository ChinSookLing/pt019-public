"""Separate finite controls only."""
from fractions import Fraction as F
from random import Random
from math import ceil
rng=Random(2301)
answers={(7,56):F(6333801931,44336600000),(7,67):F(120911501,846380500),
(9,21):F(121053000000493,1089477000000000),(9,47):F(347450,3127041),
(9,81):F(8915390555707,80238510000000),(9,89):F(157179183505553,1414600200000000)}
for n in [7,8,9]:
    for i in range(100):
        V=(1,*sorted(rng.randrange(10**5,10**6)*10**rng.randrange(0,10) for _ in range(n-2)))
        if (n,i) not in answers:continue
        t=answers[n,i]
        assert all(1<=n*(t*v%1)<=n-1 for v in V)
        s=F(1,n)
        for j in range(100):
            B=[v for v in V if not 1<=n*(s*v%1)<=n-1]
            if not B:break
            v=min(B)
            s=F(n*ceil(v*s-F(1,n))+1,n*v)
        assert s<=t
        print(n,i,V,t,'jumps',j,'first',s,'equal',s==t)
for K in [1000,10000,100000,1000000,10**100]:
    V=(1,K-6,K-3,K)
    t=F(5*ceil(F(7*K-36,30))+6,5*K)
    assert all(1<=5*(t*v%1)<=4 for v in V)
print('5 trap witnesses PASS')
