from cycle import *
from holes import solve
from itertools import product
from random import Random
from lifts import split, safe
from fractions import Fraction as F
def prime_audit():
    cnt=Counter()
    for q in (11,13,17,19):
        n=(q-1)//2;N=n+1
        for p in (3,5):
            if 2*p>N:continue
            # Each folded class r is either divisible by p or 1 modulo p.
            for pat in product((0,1),repeat=n):
                if not any(pat):continue
                V=[r+q*((b-r)*pow(q,-1,p)%p) for r,b in enumerate(pat,1)]
                typ,t=choose(V,p)
                assert typ in ('cycle','shift')
                direct=any(ok(V,F(k,p*q)) for k in range(1,p*q) if k%q)
                assert bool(t)==direct
                m=sum(pat)
                if m < least(N,q,p,q)+p-2:assert t
                cnt[(p,typ)]+=1
    print('p=3,5 exhaustive binary patterns',sorted(cnt.items()),sum(cnt.values()))
def replay():
    cnt=Counter();total=0
    for line in open('narrow.txt'):
        if not line[0].isdigit():continue
        V=tuple(map(int,line.split()));N=len(V)+1
        if N<6 or sum(x%2 for x in V)!=2:continue
        total+=1
        X,_=split(V,2);q=2*N-1
        a=solve(V)
        if a:assert ok(V,a[1])
        b=choose(V)
        if b[1]:assert ok(V,b[1])
        cnt[(bool(a),b[0])]+=1
    print('old pool, dense relation available x 2N-1 path',total,sorted(cnt.items()))
def alternate():
    rand=Random(711);cnt=Counter()
    for N in range(6,32):
        for q in range(N+1,2*N):
            if q%2==0 or prime(q):continue
            for p in [2,3,5]:
                if 2*p>N or q%p==0:continue
                R=[i for i in range(1,(q+1)//2) if gcd(i,q)==1]
                d=next(i for i in range(2,q) if q%i==0)
                for _ in range(10):
                    V=[r+rand.randrange(0,30)*q for r in R]
                    V+=[p*d*(1+h*q) for h in range(N-1-len(R))]
                    typ,t=choose(V,p,q)
                    if typ=='divide':continue
                    assert typ in ('cycle','shift')
                    assert bool(t)==any(ok(V,F(k,p*q)) for k in range(1,p*q) if gcd(k,q)==1)
                    cnt[typ]+=1
    print('odd composite moduli, fixed seed',sorted(cnt.items()))
if __name__=='__main__':prime_audit();replay();alternate()
if __name__=='__main__':
    from relations import cells
    S=cells((2,3,5),6)
    assert S==[(F(1,12),F(1,6)),(F(7,30),F(5,18)),(F(13,18),F(23,30)),(F(5,6),F(11,12))]
    print('weighted obstruction',S,'bound',max(b for a,b in S if b<=F(1,2)))
    assert ok((1,4,5,6,10),F(4,11))
