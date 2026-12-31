from fractions import Fraction as F
import random
def exists(V,th,strict=False):
    iv=[]
    for v in V:
        for k in range(v//2+2): iv.append((F(k,v)-th/v, F(k,v)+th/v))
    iv.sort(); cur=F(0)
    for a,b in iv:
        if a>cur if strict else a>=cur: return True
        cur=max(cur,b)
        if cur>=F(1,2): return False
    return True
def K(N): return (N+1)//2 if N%2 else (N//2+1 if N%4==0 else N//2+2)
random.seed(11); tested=bad=0
for _ in range(4000):
    N=random.randint(11,16); n=random.randint(N-3,N-1)
    a=sorted(random.sample(range(1,N),n)) if n<N-1 else list(range(1,N))
    T=random.randint(2*N,6*N); c=[random.randint(-2,2) for _ in a]
    V=[ai*T+ci for ai,ci in zip(a,c)]
    if len(set(V))<len(V) or min(V)<=0: continue
    G=max(abs(F(V[i]*a[j],V[j])-a[i]) for i in range(n) for j in range(n))
    if K(N)*G>1: continue
    tested+=1
    # safe (closed) exists: use strict=False semantics: endpoints touching allowed -> exists if gap length>=0 ... approximate with threshold slightly below? use exact: safe iff some point not in open arcs
    if not exists(V,F(1,N)): bad+=1; print("FAIL",N,V,a)
print("8 tested",tested,"bad",bad)
