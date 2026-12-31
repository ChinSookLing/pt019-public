from fractions import Fraction as F
import random
def nd(x): x%=1; return min(x,1-x)
def isp(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
random.seed(7); n=bad=0
for N in range(3,60):
    for P in [q for q in range(N+1,2*N) if isp(q)]:
        for it in range(200):
            V=[random.randint(1,10**8) for _ in range(N-1)]
            if any(v%P==0 for v in V): continue
            cls={min(v%P,P-v%P) for v in V}
            if len(cls)>=(P-1)//2: continue
            c=next(c for c in range(1,(P+1)//2) if c not in cls)
            a=pow(c,-1,P); t=F(a,P); n+=1
            if not all(N*nd(v*t)>=1 for v in V): bad+=1
print('Y17 random',n,'fail',bad)
