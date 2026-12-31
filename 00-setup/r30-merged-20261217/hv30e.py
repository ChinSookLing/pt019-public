from fractions import Fraction as F
def nm(x): x%=1; return min(x,1-x)
def safe(V,t,N): return all(nm(v*t)>=F(1,N) for v in V)
# CE1: V=(20,30,40,50,1,49,48) N=8: s=1/10 for X; t_k=(s+k)/10 all fail; with H=10 s=1/8, k=2 -> t=17/80
V=(20,30,40,50,1,49,48);N=8
print("CE1 all k fail at s=1/10:",[safe(V,(F(1,10)+k)/10,N) for k in range(10)])
X6=(2,3,4,5,10); print("child6 s=1/8 ok:",safe(X6,F(1,8),6))
t=F(17,80); print("t=17/80 safe:",safe(V,t,N),[ (v*80*17)%80 for v in V], "first k:",[k for k in range(10) if safe(V,(F(1,8)+k)/10,N)][:1])
# CE2 V=(10,30,40,50,1,11,6) H=2: child (1,3,4,5,2) N'=6 answers 1/6,5/6; blocked distinct cells
V=(10,30,40,50,1,11,6)
for s in (F(1,6),F(5,6)):
  bl=[k for k in range(10) if not safe(V,(s+k)/10,8)]; print("CE2 s",s,"blocked",len(bl),bl,"ok k",[k for k in range(10) if k not in bl])
# Examples
V=(12,96,138,150,35,133,139); print("Ex1 t=1/42",safe(V,F(1,42),8), "child",safe((2,16,23,25,30),F(1,7),5))
V=(40,110,160,300,37,73,42); print("Ex2 t=1/90",safe(V,F(1,90),8), "child",safe((4,11,16,30,22),F(1,9),6))
# G3b bound p=3,N=8: (p+1)/(p(3p-1)) vs 1/(2p)
p=3;N=8;print("G3b eq",F(p+1,p*(3*p-1)),F(1,2*p))
# G4 condition p=3 N=8
print("G4",(p-1)*(4*p-N)*(N-p+1),2*N*p, "bound",F(2*(p-1),2*p)*(F(2*p,N)-F(1,2)), F(1,N-p+1))
# step lemma brute: for odd p<=15, h<=p-2, sets I (consecutive) mapped by unit u: which steps give same set
ok=True
for p in range(3,16,2):
  for h in range(2,p-1):
    I=frozenset(range(h))
    for u in range(1,p):
      import math
      if math.gcd(u,p)!=1: continue
      S=frozenset((u*i)%p for i in I)
      steps=[w for w in range(1,p) if math.gcd(w,p)==1 and any(frozenset((c+w*i)%p for i in range(h))==S for c in range(p))]
      if sorted(steps)!=sorted({u%p,(-u)%p}): ok=False;print("step fail",p,h,u,steps)
print("step-uniqueness (consecutive, odd p<=15):",ok)
