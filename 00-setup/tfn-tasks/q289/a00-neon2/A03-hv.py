from fractions import Fraction as F
import random
def strict(V,th):
    iv=[]
    for v in V:
        for k in range(v//2+2): iv.append((F(k,v)-th/v, F(k,v)+th/v))
    iv.sort(); cur=F(0)
    for a,b in iv:
        if a>cur: return True
        cur=max(cur,b)
        if cur>=F(1,2): return False
    return cur<F(1,2)
random.seed(8); n=bad=0
for _ in range(500):
    N=random.randint(32,48)
    miss=set(x for x in (2,3,4,6) if random.random()<0.4)
    low=[x for x in range(1,N//2+1) if x not in miss]
    rest=N-1-len(low)-1
    pool=[x for x in range(N//2+1,2*N) if x!=N]
    V=sorted(set(low+[N]+random.sample(pool,rest)))
    n+=1
    if not strict(V,F(1,N)): bad+=1; print("FAIL",N,sorted(miss),V)
print("thm random",n,"bad",bad)
random.seed(9); n=bad=0
for _ in range(400):
    N=random.randint(32,46)
    miss=set(random.choice([(),(3,),(2,3),(4,),(2,6),(6,)]))
    low=[x for x in range(1,N//2+1) if x not in miss]
    room=N-2-len(low)
    D=[x for x in range(N//2+1,N)]
    keepD=random.sample(D,random.randint(0,len(D)))
    hi=[2*d for d in D if d not in keepD and 2*d<2*N]
    V=set(low)|{N}|set(keepD)|set(hi)
    extra=[x for x in range(N+1,2*N) if x not in V]
    while len(V)>N-1:
        V.discard(random.choice(sorted(V-{N}-set(low))))
    k=N-1-len(V)
    V|=set(random.sample(extra,min(k,len(extra))))
    n+=1
    if not strict(sorted(V),F(1,N)): bad+=1; print("FAIL",N,sorted(miss),sorted(V))
print("thm structured",n,"bad",bad)
