from fractions import Fraction as F
import random
def d(x): x%=1; return min(x,1-x)
def maxsafe_exists(V,th):
    # union of forbidden open arcs on [0,1/2]; safe set nonempty?
    iv=[]
    for v in V:
        for k in range(v//2+2):
            iv.append((F(k,v)-th/v, F(k,v)+th/v))
    iv.sort(); cur=F(0)
    for a,b in iv:
        if a>cur: return True
        cur=max(cur,b)
        if cur>=F(1,2): return False
    return cur<F(1,2)
def tight(V,N):
    th=F(1,N); return maxsafe_exists(V,th)
print("2: N=5 60(1,3,4,7) at 1/300 safe:",all(d(v*F(1,300))>=F(1,5) for v in [60,180,240,420]), "strict exists:",maxsafe_exists([1,3,4,7],F(1,5)+F(1,10**6)))
T=840; V=[1,2,3,5,T,2*T,T+2]; t=F(1,8)+F(1,4*T); print("3.2 t safe strict:",min(d(v*t) for v in V)-F(1,8))
V=[v for v in range(1,101) if v not in (40,42)]+[123]; t=F(80401,3200000); print("5 TEST margin:",min(d(v*t) for v in V)-F(1,100))
random.seed(5); bad=0; n=0
for _ in range(400):
    N=random.randint(32,44); top=3*N//2
    W=set(random.sample([x for x in range(1,top+1) if x!=N], N-2))|{N}
    n+=1
    if not maxsafe_exists(sorted(W),F(1,N)+F(1,8*N*N)): bad+=1; print("FAIL",N,sorted(W))
print("4.1 single-scale random:",n,"bad",bad)
random.seed(9); bad=0
for _ in range(300):
    N=random.randint(32,44); no=random.randint(1,4)
    O=random.sample([x for x in range(1,N//2-2) if x%2],no)
    W=random.sample(range(1,3*N//2+1),N-1-no)
    V=sorted(set([2*w for w in W]+O))
    if not maxsafe_exists(V,F(1,N)+F(1,8*N*N)): bad+=1; print("FAIL",N,V)
print("4.1 two-parity random: 300 bad",bad)
