from fractions import Fraction as F
import random
random.seed(7)
def ok(V,N,t): return all(min((v*t)%1,1-(v*t)%1)>=F(1,N) for v in V)
tested=0;bad=0
for trial in range(200000):
    N=random.randint(8,40); B=(6*N-2)//5
    k=random.randint(1,N-1)
    W=sorted(random.sample(range(1,B+1),min(k,B)))
    if any(all(w%q for w in W) for q in range(2,N+1)): continue
    miss=[a for a in range(1,N//2+1) if a not in W]
    if not miss: bad+=1; print("no missing a",N,W); continue
    a=miss[0]; s=(1+F(1,2*N))/a
    tested+=1
    if not ok(W,N,s%1): bad+=1; print("FAIL",N,W,a)
print("5.7 tested",tested,"bad",bad)
