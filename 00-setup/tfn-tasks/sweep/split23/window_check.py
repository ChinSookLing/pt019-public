# A03 check: for t=a/q, gcd(a,q)=1, N<q<=2N: row w unsafe iff a*w mod q in {0,1,q-1}.
# Claimed dichotomy: window kills table at q iff (no row divisible by q) and
# |{±w^{-1} mod q : gcd(w,q)=1}| < phi(q).
import random, math
def safe(w,a,q,N): r=a*w%q; return N*min(r,q-r)>=q
def kill_direct(W,q,N): return any(all(safe(w,a,q,N) for w in W) for a in range(1,q) if math.gcd(a,q)==1)
def kill_crit(W,q,N):
    if any(w%q==0 for w in W): return False
    units=[a for a in range(1,q) if math.gcd(a,q)==1]
    bad=set()
    for w in W:
        if math.gcd(w,q)==1:
            inv=pow(w,-1,q); bad|={inv,(-inv)%q}
    return len(bad)<len(units)
random.seed(1); mism=0; tests=0; surv=0
for _ in range(20000):
    N=random.randint(4,14); W=[random.randint(1,random.choice([50,500,10**6])) for _ in range(N-1)]
    if math.gcd(*W)!=1: continue
    s=False
    for q in range(N+1,2*N+1):
        tests+=1
        if kill_direct(W,q,N)!=kill_crit(W,q,N): mism+=1
        s|=kill_crit(W,q,N)
    surv+= (not s)
print('tests',tests,'mismatch',mism,'tables surviving whole window',surv)
