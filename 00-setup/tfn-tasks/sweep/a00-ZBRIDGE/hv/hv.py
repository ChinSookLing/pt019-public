# A03 independent checks for ZBRIDGE: Realized <-> not Win on random lists (brute force), and §8 rows
from fractions import Fraction as F
from math import floor
import random, itertools
def fold(x): x%=1; return min(x,1-x)
def win(N,V):
    # earliest safe in (0,1/2]: candidates left ends (Nk+1)/(Nv)
    cands=sorted({F(N*k+1,N*v) for v in V for k in range(v) if F(N*k+1,N*v)<=F(1,2)})
    for t in cands:
        if all(fold(v*t)>=F(1,N) for v in V): return t
    return None
def realized(N,V):
    # §2 right-end walk with restarts; returns True if reaches finish (covering)
    m=len(V); start=[(i,0) for i in range(m)]
    seen=set(); cur=(min(range(m),key=lambda i:V[i]),0)
    for _ in range(10**5):
        i,k=cur
        if V[i]<=2*k: return True
        r=F(N*k+1,N*V[i])
        blockers=[(j,l) for j in range(m) for l in range(V[j]+1) if F(N*l-1,N*V[j])<r<F(N*l+1,N*V[j])]
        if not blockers: return False
        j,l=max(blockers,key=lambda p:F(N*p[1]+1,N*V[p[0]]))
        cur=(j,l)
    raise Exception
random.seed(1); bad=0; n=0
for N in range(3,8):
    for _ in range(150):
        V=[random.randint(1,25) for _ in range(N-1)]
        w=win(N,V); r=realized(N,V); n+=1
        if (w is None)!=r: bad+=1; print('mismatch',N,V,w,r)
print('random lists',n,'Realized<->not Win mismatches',bad)
for N,V in [(2,[1]),(4,[1,2,3]),(4,[12,13,14])]:
    print('§8',N,V,'earliest safe',win(N,V))
print('1/26 safe for (12,13,14)?',all(fold(v*F(1,26))>=F(1,4) for v in (12,13,14)))
