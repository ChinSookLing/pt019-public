from fractions import Fraction as F
from math import ceil
import random
def fd(x): x=x-(x.numerator//x.denominator); return min(x,1-x)
def safe(t,V,N): return all(N*fd(v*t)>=1 for v in V)
def walk(V,N):
    th=F(1,N); m=len(V); l=[F(0)]*(m+1)
    for j in range(m,1,-1): l[j-1]=2*th/V[j-1]+2*l[j]
    if any(l[j]>(1-2*th)/V[j-1] for j in range(1,m+1)): return None
    x=th/V[0]
    for j in range(2,m+1):
        v=V[j-1]; A=x; k=ceil(v*(A+l[j])-(1-th)); x=max(A,(k+th)/v)
    return x
print('124',walk([1,2,4],4),safe(walk([1,2,4],4),[1,2,4],4))
random.seed(1);bad=0;cnt=0
for N in range(3,11):
    for _ in range(400):
        m=N-1; V=[random.randint(1,5)]
        for i in range(m-1): V.append(V[-1]*2+random.randint(0,6))
        x=walk(V,N); cnt+=1
        if x is None or not safe(x,V,N): bad+=1
print('ratio>=2 random',cnt,'bad',bad)
# N=8 prefix safe set via fine exact candidate endpoints
C=[1,2,3,4,5,7];N=8
pts=sorted({F(k,N*v) for v in C for k in range(0,N*v+1)})
segs=[]
for a,b in zip(pts,pts[1:]):
    if safe((a+b)/2,C,N): segs.append((a,b))
iso=[p for p in pts if safe(p,C,N) and not any(a<=p<=b for a,b in segs)]
print('segs',segs[:6],'iso',iso,'maxlen',max(b-a for a,b in segs))
print('1/8 full', safe(F(1,8),C+[17],8))
