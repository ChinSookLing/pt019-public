import random, json, sys
from math import gcd
from functools import reduce
from hv import CFG, verify
P2={8:(367,379),9:(383,389),10:(269,367)}
def forced2(N,n,seed):
    R=random.Random(seed); p1,q=P2[N]; T=CFG[N]['T']; out=[]
    while len(out)<n:
        D=R.choice(T); c=R.randint(1,q-1); t=[]
        for idx,d in enumerate(D):
            base=(c*d)%q
            if idx==0:
                # CRT: x ≡ base mod q, x ≡ 0 mod p1
                x=next(x for x in range(p1,p1*q+1,p1) if x%q==base)
            else: x=base
            x=x+p1*q*R.randint(-10**6,10**6)
            if x==0 or (idx>0 and x%p1==0): x+=p1*q
            if idx>0 and x%p1==0: x+=q
            t.append(x*R.choice([1,-1]))
        R.shuffle(t)
        if reduce(gcd,map(abs,t))!=1 or 0 in t: continue
        out.append(t)
    return out
for N in (8,9,10):
    print(json.dumps(verify(N,forced2(N,5000,N),f'forced at 2nd prime {P2[N][1]} (row0 divisible by {P2[N][0]})'),default=str))
