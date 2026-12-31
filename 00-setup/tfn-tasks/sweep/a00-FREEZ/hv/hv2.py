# §2 (2): if lambda<N and E<=eta(N-lambda) then C∪W has a D3 time inside I (check via endpoint family, Y4)
import random
from fractions import Fraction as F
from math import gcd
def ok(N,w,t): x=(w*t)%1; return N*min(x,1-x)>=1
def good(N,V,t): return all(ok(N,w,t) for w in V)
random.seed(5)
tot=bad=0
for it in range(40000):
    N=random.randint(5,14); n=random.randint(2,N-1); k=random.randint(1,3)
    C=sorted(set(random.randint(1,6) for _ in range(k)))
    t0=None
    for d in range(2,60):
        for a in range(1,d):
            if gcd(a,d)==1 and good(n,C,F(a,d)): t0=F(a,d);break
        if t0:break
    if not t0: continue
    B=max(C); eta=F(N-n,n*N*B)
    W=sorted(random.sample(range(B+1,4000),random.randint(1,(N-1)//2)))
    lam=0;E=F(0)
    for i,w in enumerate(W):
        s=max([gcd(v,w) for v in W[:i]],default=0)
        lam+=2*(1-F(s,w)); E+=F(1+(s>0),w)
    if not(lam<N and E<=eta*(N-lam)): continue
    tot+=1
    V=C+W; lo,hi=t0-eta,t0+eta
    E2=[F(N*q+1,N*w) for w in V for q in range(int(lo*w)-1,int(hi*w)+2)]
    cand=[lo]+[e for e in E2 if lo<=e<=hi]
    if not any(good(N,V,c) for c in cand): bad+=1; print('FAIL',N,n,C,t0,W)
print(f'sec2 (2) random: tables meeting (2) {tot}, no D3 time in I {bad}')
