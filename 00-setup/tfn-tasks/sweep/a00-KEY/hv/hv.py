from fractions import Fraction as F
from math import gcd
import random, itertools
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
def ok(t,V,N):
    a,D=t.numerator,t.denominator
    return all(N*min(a*v%D,(-a*v)%D)>=D for v in V)
# 1. 2e<M under second-row height and A_e disjointness, all N up to 400
bad=0;cnt=0
for N in range(3,401):
  for P in range(N+1,2*N):
    if not(isprime(P) and 3*N<2*P<4*N): continue
    g=2*N-P;M=P-N;sets=[]
    for e in range(1,g+1,2):
      s={e,(P-e)//2}
      if 2*e<M: s.add(2*e)
      sets.append(s)
      # claim: P+e<3M implies 2e<M
      if P+e<3*M and not 2*e<M: bad+=1
    allel=[x for s in sets for x in s]
    if len(allel)!=len(set(allel)): bad+=1
    # folded classes distinct: elements < (P+1)/2 so each is its own class
    if any(x>(P-1)//2 for x in allel): bad+=1
    cnt+=1
print("1a pairs",cnt,"bad",bad)
# 1b B' random: tables of <N rows, v<3M, v!=P -> some time exists (brute Farey up to den 4N^2? use candidate denominators up to 3N*? ) use full Farey search small N
def anyt(V,N):
  L=max(V); 
  # safe set nonempty iff some t=a/D with D up to N*L works? check Farey den up to N*L
  for D in range(1,N*L+1):
    for a in range(1,D):
      if gcd(a,D)==1 and ok(F(a,D),V,N): return F(a,D)
  return None
random.seed(20261227);fails=0;tested=0
for _ in range(400):
  N=random.randint(4,12)
  Ps=[P for P in range(N+1,2*N) if isprime(P) and 3*N<2*P<4*N]
  if not Ps: continue
  P=random.choice(Ps);M=P-N
  pool=[v for v in range(1,3*M) if v!=P]
  k=random.randint(1,N-2)
  V=[random.choice(pool) for _ in range(k)]
  tested+=1
  if anyt(V,N) is None: fails+=1;print("FAIL",N,P,V)
print("1b B' random",tested,"fail",fails)
# 3. Sol family k=0
N=6;H=27720;h=H//10;Y=98*h+1;W=98*h+47;V=[1,H,2*H,Y,W]
print("Y,W",Y,W)
for q,s in [(3,1),(3,2),(4,1),(4,2),(4,3),(5,1),(5,2),(5,3),(5,4)]:
  t=F(s,q)+F(1,6*H); D=6*H;a=int(t*D)
  res=[(v,min(a*v%D,(-a*v)%D)) for v in V]
  bad=[(v,r) for v,r in res if r<10*h]
  print(q,s,"vetoers",bad)
t=F(H+1,4*H);print("fix",t,ok(t,V,6),[ (t*v)%1 for v in V])
