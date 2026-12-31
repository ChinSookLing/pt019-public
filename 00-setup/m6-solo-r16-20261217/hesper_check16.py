from math import gcd, lcm
from fractions import Fraction as F
from functools import reduce
def ok(N,V,t):
    a,D=t.numerator,t.denominator
    return all(N*min(a*v%D,(-a*v)%D)>=D for v in V), min(min(a*v%D,(-a*v)%D) for v in V)*N==D
M=360360;N=16;W=N*M;x,y=405405,405406
H=[M//j for j in range(3,14)]
s0=F(2*N*N+1,N*W); assert s0==F(57,10250240)
# §2 table: release u, P_u, count safe k
for b in (1,6006):
  print("b=",b)
  for u in H:
    keep=[h for h in H if h!=u]+[W]
    P=reduce(gcd,keep)
    good=[k for k in range(P) if ok(N,[b,x,y,W]+H,(s0+F(k,P))%1)[0]]
    print(M//u,P,len(good),good[:2])
V6=[6006,x,y,W]+H
t=s0+F(1,5); print(t, ok(N,V6,t), F(410021,2050048)==t)
print(ok(N,[1,x,y,W]+H,F(5125177,10250240)))
# 15^m family m=2
m=2;N=15**m//3;M=lcm(*range(1,N+1));W=N*M;x=9*M//8;y=x+1;b=M//15**m
H=[M//j for j in range(3,N-2)];s0=F(2*N*N+1,N*W)
V=[b,x,y,W]+H
print("fam s0 fails:",[v==b for v in V if not ok(N,[v],s0)[0]])
nu=0;MM=M
while MM%5==0: MM//=5;nu+=1
P=5**(nu-m+1);t=s0+F(1,P)
print("fam m=2",P,ok(N,V,t)[0],"moved",sum(1 for j in range(3,N-2) if (F(M//j)*F(1,P)).denominator!=1))
# R17 seed
N=30;M=15*lcm(*range(1,25));W=30*M;x=9*M//8+1;y=x+1
V=[3,5,10,20]+[M//j for j in range(3,25)]+[x,y,W]
print("R17",len(V)==N-1, ok(N,V,F(4818805993801,72282089880000)))
