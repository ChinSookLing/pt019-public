from bridge23 import *
from random import Random
from collections import Counter
import json
rng=Random(23)
hist=Counter()
cases=[]
for i in range(200):
    V=(1,840,*sorted(rng.randrange(10**6,10**7)*10**rng.randrange(2,9) for _ in range(5)))
    a,e,q,*_=first(V)
    if a:
        hist['first']+=1
        continue
    if forge(V)[0]:
        hist['lift']+=1
        continue
    rows=list(trials(V,q))
    t=rows[-1].get('t') if rows else None
    hist['bridge' if t else 'OPEN']+=1
    cases.append(dict(i=i,V=V,q=q,rows=rows))
    assert solve(V)[0]==t
print(hist)
print('first success',next((x['i'] for x in cases if x['rows'] and 't' in x['rows'][-1]),None))
print('first OPEN',next(((x['i'],x['V']) for x in cases if not x['rows'] or 't' not in x['rows'][-1]),None))
json.dump(cases,open('cases23.json','w'),default=str,indent=1)
for n in range(4,11):
    for i in range(100):
        V=[rng.choice([-1,1])*rng.randrange(1,101) for _ in range(n-3)]+[rng.randrange(101,201),rng.randrange(201,401)]
        s=F(rng.randrange(501),1000)
        R=min(F(1,2),s+F(n,sorted(map(abs,V))[-3]))
        t,e,*_=first(V,L=s,R=R,A=1)
        c={s}|{F(n*k+1,n*w) for w in map(abs,V) for k in range(w) if s<=F(n*k+1,n*w)<=R}
        assert e and t==min((x for x in c if all(safe(n,w,x) for w in V)),default=None)
print('short windows 700 PASS')
