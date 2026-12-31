from bridge23 import *
import json
from random import Random
from collections import Counter
for x in json.load(open('cases23.json')):
    t,k,log=prefix(x['V'])
    a,status=combined(x['V'])
    assert a==t and k=='exact'
    if x["i"] in (119,176):assert t=={119:F(3155667481,25215321600),176:F(594985974407217,4754228000000000)}[x["i"]]
    print(x['i'],status,t)
    if x['i']==119:print(log)
rng=Random(2301)
hist=Counter()
example=None
for n in [7,8,9,10,12]:
    for i in range(100):
        V=(1,*sorted(rng.randrange(10**5,10**6)*10**rng.randrange(0,10) for _ in range(n-2)))
        t,k,log=prefix(V)
        hist[k]+=1
        if t:assert all(safe(n,w,t) for w in V)
        elif example is None:example=V
print('prefix only',hist,example)
for n in range(6,33):
    for m in [n*n,2**128]:
        K=n*(n-2)*m
        V=(*range(1,n-4),n-1,K+1,K+2,K+n)
        assert len(V)==n-1 and prefix(V)[1]=='OPEN'
        assert all(safe(n,w,F(1,n-2)) for w in V)
print('prefix obstruction 54 PASS')
