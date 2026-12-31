from fractions import Fraction as F
from math import gcd
def d(x): f=x%1; return min(f,1-f)
def ok(t,V,N): return all(N*d(t*v)>=1 for v in V)
out=[]
# 1. §3 example
N=7;C=[7,42,1,50,99];pts=[F(x,49) for x in (8,15,22,29,36)]
iso=all(ok(p,C,N) and N*d(p*7)==1 and N*d(p*42)==1 and not ok(p,C,N-1) for p in pts)
out.append(("§3 five pts in Y, tight both sides, not in X",iso))
out.append(("b=26: 8/49 full ok",ok(F(8,49),C+[26],N)))
out.append(("b=49: five blocked",all(N*d(p*49)<1 for p in pts)))
out.append(("b=49: 64/343 ok",ok(F(64,343),C+[49],N)))
# isolation: tiny moves fail
e=F(1,10**9); out.append(("isolated (±eps fail)",all(not ok(p-e,C,N) and not ok(p+e,C,N) for p in pts)))
# (2) equivalence general
bad=0;cnt=0
for N in range(5,10):
  for m in (1,2,3):
    G=N*m;D=G*N;xs=[F(G+1+i*N,D) for i in range((N-2)*m)]
    Cg=[G,D-G,1,D+1,2*D-1]
    for x in xs:
      if not(ok(x,Cg,N) and N*d(x*G)==1): bad+=1
    for b in range(1,2*G*N+1):
      cnt+=1
      if all(N*d(b*x)<1 for x in xs)!=(b%D==0): bad+=1
out.append(("(2) equivalence N=5..9 m=1..3 b<=2GN cases",cnt,"bad",bad))
# 2. Sol
k=924;N=6;C=[1,30*k,60*k,294*k+1]
out.append(("Sol b=271703 3961/11880",ok(F(3961,11880),C+[271703],N)))
bad=0
for k in (1,2,3,7,924):
  C=[1,30*k,60*k,294*k+1];x0=F(30*k+7,90*k);y=F(30*k+5,90*k);xs=[F(30*k+7+30*i,90*k) for i in range(k+1)]
  for b in list(range(1,400))+[90*k,180*k,90*k*7]:
    cands=xs+[y]
    got=[t for t in cands if ok(t,C+[b],N)]
    if not got:
      if b%(90*k): bad+=1
      t=x0+F(1,6*b)
      if not ok(t,C+[b],N): bad+=1
out.append(("Sol procedure k in {1,2,3,7,924}, b<400 + multiples, bad",bad))
# 3. §5
N=5;C=[1,24,25]
out.append(("§5 b=26 7/10",ok(F(7,10),C+[26],N)))
bad=0
for b in range(1,3000):
  if not any(ok(t,C+[b],N) for t in (F(6,26),F(18,26),F(7,26))):
    if b%26 or not ok(F(18,26)+F(1,5*b),C+[b],N): bad+=1
out.append(("§5 tight_any b<3000 bad",bad))
# 4. §4.1 seven
N=7;C=[1,4,5,6,7];bad=0
for b in range(1,5000):
  if not any(ok(t,C+[b],N) for t in (F(4,13),F(7,13))):
    if b%13 or not ok(F(7,13)+F(1,7*b),C+[b],N): bad+=1
out.append(("§4.1 seven_short b<5000 bad",bad))
# 4.2 opus
C=[2,6,8,10,13];bad=0
for b in range(1,5000):
  if not any(ok(t,C+[b],N) for t in (F(3,14),F(6,14))):
    if b%14 or not ok(F(8,14)+F(1,7*b),C+[b],N): bad+=1
out.append(("§4.2 opus b<5000 bad",bad,"b=280 1121/1960",ok(F(1121,1960),C+[280],N)))
# 5. equality 1..N-1
bad=0
for N in range(3,12):
  V=list(range(1,N))
  sols=[F(a,D) for D in range(2,4*N) for a in range(1,D) if gcd(a,D)==1 and ok(F(a,D),V,N)]
  if any(s.denominator!=N for s in sols) or len(sols)!=sum(1 for a in range(1,N) if gcd(a,N)==1): bad+=1
out.append(("1..N-1 only a/N (den<4N) N=3..11 bad",bad))
for o in out: print(*o)
