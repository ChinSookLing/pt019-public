"""Separate sample across several N. No truth claim from sample frequency."""
from random import Random
from collections import Counter
from round2 import gate2
r=Random(259)
for N in (5,7,8,12,16,24):
    c=Counter()
    for i in range(100):
        V=tuple(sorted(r.sample(range(35,301),N-1)))
        a=gate2(V)
        if a:
            p,q=a[:2]
            assert 0<p<q and all(q<=N*(p*v%q)<=(N-1)*q for v in V)
            c[a[-1]]+=1
        else:c['MISS']+=1
    print(N,sum(c.values()),dict(sorted(c.items())))
