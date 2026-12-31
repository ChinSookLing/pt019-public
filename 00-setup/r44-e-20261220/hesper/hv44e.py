from fractions import Fraction as F
from math import gcd, ceil
from functools import reduce
# 1) ceil inequality ceil(2az/T)/(az) <= ceil(2z/T)/z
bad=0
for T in range(3,30):
  for z in range(1,40):
    for a in range(1,30):
      if F(ceil(F(2*a*z,T)),a*z)>F(ceil(F(2*z,T)),z): bad+=1
print("R44-M ceil ineq violations",bad)
# 2) section 3.3 family, q=40, d=18 votes
q=40;N=q+1
V=[1,2,4,8,10,3,15,21]+[18*h for h in range(1,q-7)]
assert len(V)==q and len(set(V))==q
M=[v for v in V if v%18]
tot=sum(gcd(v,18)*ceil(F(2*(18//gcd(v,18)),q)) for v in M)
print("3.3 d=18 moving",len(M),"total votes",tot)
s=F(1,18*q)
def fd(x): x=x%1; return min(x,1-x)
found=[k for k in range(18) if all(fd(v*(s+F(k,18)))>=F(1,N) for v in V)]
print("3.3 strong k found",found[:3])
# 3) section 4.3 construction p=7,11,13; check t and E equality, all strong in parent
def inv(a,m): return pow(a,-1,m)
def crt(rs):
  x,Mo=0,1
  for r,m in rs:
    g=gcd(Mo,m); assert g==1
    t=((r-x)*inv(Mo,m))%m; x+=Mo*t; Mo*=m
  return x,Mo
from math import lcm
for p in (7,11,13):
  N=p-1;m=N//2;qq=p-2;k=(2-m)%p;c=inv(k,p);L=reduce(lcm,range(1,N+1))
  rl=[2]+[r for r in range(3,m+1) for _ in (0,1)]
  xs=[];P=1
  for r in rl:
    x,Mo=crt([(1,L*P),(r*c%p,p)])
    while x<=(xs[-1] if xs else 0): x+=Mo
    xs.append(x);P*=x
  E,Mo=crt([(0,L),(1,P),(c,p)])
  while E<=max(xs): E+=Mo
  y=m*E+1; V=xs+[E,y]
  assert len(V)==qq,(len(V),qq)
  sk=F(k,p); okS=all(fd(v*sk)>=F(1,qq) for v in V if v!=E)
  t=sk+F(1,N*p*E)
  okT=all(fd(v*t)>=F(1,N) for v in V)
  same=all(int(v*sk)==int(v*t) for v in V if v!=E)
  print("4.3 p",p,"q",qq,"s in S_E",okS,"t all parent-safe",okT,"same winding",same,"E at t",fd(E*t)==F(1,N))
