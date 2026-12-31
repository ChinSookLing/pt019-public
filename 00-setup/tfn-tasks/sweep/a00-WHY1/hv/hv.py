from fractions import Fraction as F
from math import gcd
import random
def isp(n):
    if n<2: return False
    i=2
    while i*i<=n:
        if n%i==0: return False
        i+=1
    return True
out=[]
# 1 prime existence in (3N/2,2N]
miss=[N for N in range(2,20001) if not any(isp(p) for p in range(3*N//2+1,2*N+1) if 2*p>3*N)]
out.append(f'N in 2..20000 with no prime p, 3N<2p<=4N: {miss}')
# 2 label construction: veto sets subset of claim, claimed extras disjoint
def veto(N,w,a,D):  # strict veto
    r=a*w%D; return N*min(r,D-r)<D
bad=0;cnt=0
for N in list(range(2,80))+random.sample(range(80,400),25):
    ps=[p for p in range(3*N//2+1,2*N+1) if 2*p>3*N and isp(p)]
    for p in ps:
        used={}
        for d in range(1,N+1):
            a=next(a for a in range(1,p) if a*d%p==1); j=(a*d-1)//p
            if d<=2*N-p: t=(2*N*j+1,2*N*d); claim={d}
            elif d<p-N: t=(a,p); claim={d,p-d}
            else: t=(1,d); claim={d,2*d}
            V=[w for w in range(1,p) if veto(N,w,*t)]
            cnt+=1
            if not set(V)<=claim: bad+=1; print('claimfail',N,p,d,V,claim)
            for w in claim:
                if w<p:
                    if w in used: bad+=1; print('reuse',N,p,d,w,used[w])
                    used[w]=d
out.append(f'label check: {cnt} (N,p,d) labels, veto⊆claim & no reuse failures: {bad}')
# 3 random tables below p: solution exists among the N label times
fails=0;tot=0
random.seed(7)
for it in range(3000):
    N=random.randint(3,120); ps=[p for p in range(3*N//2+1,2*N+1) if 2*p>3*N and isp(p)]
    if not ps: continue
    p=max(ps); m=random.randint(1,N-1)
    V=[random.randint(1,p-1) for _ in range(m)]
    times=[]
    for d in range(1,N+1):
        a=next(a for a in range(1,p) if a*d%p==1); j=(a*d-1)//p
        times.append((2*N*j+1,2*N*d) if d<=2*N-p else (a,p) if d<p-N else (1,d))
    tot+=1
    if not any(all(not veto(N,w,*t) for w in V) for t in times): fails+=1; print('FAIL',N,p,V)
out.append(f'random tables (max<p): {tot}, no label time works: {fails}')
# 4 sharp: 1..N blocked (spot)
def anysafe(N,V):
    for w in V:
        for k in range(w):
            a,D=N*k+1,N*w
            if 2*a<=D and all(not veto(N,v,a,D) for v in V): return True
    return False
out.append('1..N blocked N=2..40: '+str(all(not anysafe(N,list(range(1,N+1))) for N in range(2,41))))
print('\n'.join(out))
