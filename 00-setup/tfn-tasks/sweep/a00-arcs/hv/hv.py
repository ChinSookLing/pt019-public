from fractions import Fraction as Fr
from math import gcd,ceil
def nd(x): x=x%1; return min(x,1-x)
V10=[3,6,10,11,13,14,16,17,81]; x=Fr(2,15)
print("10:",[int(nd(v*x)*15) for v in V10],min(nd(v*x) for v in V10))
t=392;B=49*t;V50=[392+i for i in range(1,49) if i!=7]+[7,B]; print("50 len",len(V50),min(nd(v*Fr(1,64)) for v in V50))
def passing(V,K,N): return sum(1 for j in range(1,K) if gcd(j,K)==1 and min(nd(v*Fr(j,K)) for v in V)>=Fr(1,N))
print("K15 pass",passing(V10,15,10),"K64 pass",passing(V50,64,50))
# section 6 (8)
N=50;u=393;Wm=440;s=Wm-u;Q=23
def phi(n): return sum(1 for k in range(1,n+1) if gcd(k,n)==1)
J=0;L=Fr(0)
for q in range(1,Q+1):
  nq=max(0,ceil(Fr(N*u-(u+Wm)*q,N*s)))
  J+=2*phi(q)*nq
  L+=Fr(2,N*u*Wm)*Fr(phi(q),q)*(nq*(N*u-(u+Wm)*q)-N*s*Fr(nq*(nq-1),2))
print("J",J,"L",L, L==Fr(1296090799802,12055380962625))
Sp=L-Fr(1,25)*(1+L+Fr(1118,19208)); print("S+",Sp,Sp==Fr(8391662298476377,137833189006012500),float(Sp))
print("K+",ceil(B*Sp/(1-Fr(2,N))), float(B*Sp/(1-Fr(2,N))))
# direct safe measure of V50 at 1/50 (closed-interval intersection)
import itertools
segs=[(Fr(0),Fr(1))]
for v in V50:
  iv=[(Fr(k*N+1,N*v),Fr((k+1)*N-1,N*v)) for k in range(v)]
  out=[];i=0
  for (a,b) in segs:
    # intersect with iv list
    lo=int(a*v);
    for k in range(max(0,lo-1),min(v,int(b*v)+2)):
      c,d=iv[k]; L2=max(a,c);R2=min(b,d)
      if L2<R2: out.append((L2,R2))
  segs=out
tot=sum(b-a for a,b in segs); print("components",len(segs),"measure",float(tot))
