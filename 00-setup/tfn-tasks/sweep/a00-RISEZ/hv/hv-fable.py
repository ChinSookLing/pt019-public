from fractions import Fraction as F
import random
from math import gcd
def safe(N,V,t): return all(N*min((w*t)%1,1-(w*t)%1)>=1 for w in V)
def anysafe(N,V):
    pts=sorted({F(N*k+s,N*v) for v in V for k in range(0,v+1) for s in (1,-1) if 0<=F(N*k+s,N*v)<=1}|{F(0),F(1)})
    for a,b in zip(pts,pts[1:]):
        for p in (a,(a+b)/2,b):
            if safe(N,V,p): return True
    return False
def endpoint(N,V):
    E=sorted({F(N*k+1,N*w) for w in V for k in range(w)})
    for e in E:
        if safe(N,V,e): return e
random.seed(1227)
mis=0;tot=0;nosafe=0
for it in range(4000):
    N=random.randint(3,12); B=random.randint(N,3*N)
    V=sorted(set(random.randint(1,B) for _ in range(random.choice([N-1,N,N+1]))))
    s=anysafe(N,V); e=endpoint(N,V); tot+=1
    if s!=(e is not None): mis+=1; print('MISMATCH',N,V)
    if not s: nosafe+=1
print(f'Y4 random tables {tot}, no-safe {nosafe}, mismatch {mis}')
V71=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,17,24,25,26,27,28,30,31,32,34,35,36,37,38,39,40,41,42,46,47,66,79,83,86,87,88,89,90,91,94]
N=46
# left end of component containing 5/48: walk left in tiny steps via cut points
cuts=sorted({F(N*k+s,N*v) for v in V71 for k in range(v+1) for s in (1,-1)})
left=max(c for c in cuts if c<=F(5,48) and safe(N,V71,c) and all(safe(N,V71,(c+d)/2) for d in [min(x for x in cuts if x>c)]) and not safe(N,V71,(max(x for x in cuts if x<c)+c)/2))
print('7.1 smallest safe endpoint',endpoint(N,V71),'component of 5/48 left end',left,'is (Nk+1)/(Nw)?',[(w,(left*N*w-1)) for w in V71 if (left*N*w-1).denominator==1 and (left*N*w-1)%N==0][:3])
# Y5
fail=0;tested=0;fail1=0;t1=0
for it in range(3000):
    N=random.randint(5,10); g=random.randint(2,40)
    W=sorted(set(random.randint(1,2*N) for _ in range(random.randint(1,N-2))))
    tp=None
    E=sorted({F(N*k+1,N*w) for w in W for k in range(w)})
    for e in E:
        if safe(N,W,e): tp=e;break
    if tp is None: continue
    R=sorted(set(random.randint(1,200) for _ in range(random.randint(1,max(1,N//2-1)))))
    R=[r for r in R if r%g]  
    if not R: continue
    if not sum(gcd(r,g) for r in R)*N < g*(N-2*len(R)): continue
    V=R+[g*w for w in W]; tested+=1
    ok=any(safe(N,V,(tp+m)/g) for m in range(g))
    if not ok: fail+=1
    if len(R)==1: t1+=1; fail1+= (not ok)
print(f'Y5 tables meeting condition {tested}, fail {fail}; |R|=1 {t1} fail {fail1}')
