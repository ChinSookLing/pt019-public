from fractions import Fraction as F
from math import gcd, ceil
def ok(V,t,N):
    for v in V:
        x=(t*v)%1; 
        if N*min(x,1-x)<1: return False
    return t%1!=0
def s1(V,N):
    u,W=min(V),max(V)
    if W<=(N-1)*u: return F(1,N*u)
    b=min(v for v in V if 2*v>(N-1)*u)
    if N>=3 and 2*(W-b)<=(N-3)*u:
        k=(W+u-1)//(N*u); return max(F(1,N*u),F(N*k+1,N*b))
    return None
V=(2,3,6,100,102,104); t=s1(V,7); print("ex1",t,ok(V,t,7),[ (v*t.numerator)%t.denominator for v in V])
# brute §1 random
import random,itertools
bad=cnt=0
for N in range(3,11):
  for _ in range(4000):
    u=random.randint(1,12); n=N-1
    g1=[u]+[random.randint(u,u+((N-3)*u)//2) for _ in range(random.randint(0,n-1))]
    base=random.randint((N-1)*u+1,(N-1)*u+500)
    g2=[random.randint(base,base+((N-3)*u)//2) for _ in range(n-len(g1))]
    V=sorted(set(g1+g2))
    if len(V)!=n: continue
    t=s1(V,N)
    if t is None: continue
    cnt+=1; bad+= not ok(V,t,N)
print("s1 random",cnt,"bad",bad)
N=7
V1=(16799331057,68604770761,72324690439,90556396247,111820987657,129859329600)
t=F(15,782746913599); print("6.1",ok(V1,t,N))
V2=(12782735067,52956711763,74098394437,96015415931,118158868381,129859329600)
A=(1,4,6,8,9,10)
for b in range(1,7):
    j=[(a*b)//7 for a in A]
    L=max(F(N*ji+1,N*v) for ji,v in zip(j,V2)); R=min(F(N*ji+N-1,N*v) for ji,v in zip(j,V2))
    print("6.2",b,L,R,L<=R, ok(V2,L,N) if L<=R else "")
print("5/19",ok(V2,F(5,19),N),[v*5%19 for v in V2])
print("A round",[round(F(v,V2[0])) for v in V2],[round(F(v,V1[0])) for v in V1])
