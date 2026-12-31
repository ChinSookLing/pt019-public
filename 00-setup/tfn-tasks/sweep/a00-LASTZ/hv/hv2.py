import random
from math import gcd
def goodint(N,V,a,D): return all(N*min(a*w%D,D-a*w%D)>=D for w in V)
random.seed(33); tot=bad=0; tries=0
while tot<3000 and tries<200000:
    tries+=1
    N=random.randint(6,40); q=random.randint(N+1,3*N//2); ell=q-N
    H=random.randint(2,500); hi=(N-ell)*H//ell
    if hi<H+q: continue
    s=random.randint(0,ell-1); h=random.randint(0,(ell-1-s)//2)
    def pick(lo,up):
        for _ in range(50):
            v=random.randint(lo,up)
            if gcd(v,q)==1: return v
        return None
    V=[pick(1,H-1) for _ in range(s)]+[pick(hi+1,hi+10**9) for _ in range(h)]
    while len(V)<N-1: V.append(pick(H,hi))
    if None in V: continue
    tot+=1
    D=N*H*q
    if not any(goodint(N,V,N*H*a+ell,D) for a in range(1,q)): bad+=1; print('FAIL',N,q,H,V)
print(f'sec3 (3) targeted tables {tot} (s+2h<ell by construction), fail {bad}')
