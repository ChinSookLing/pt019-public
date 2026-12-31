from fractions import Fraction as Fr
from math import gcd, lcm, ceil
def dist(x): x=x-(x.numerator//x.denominator); return min(x,1-x)
def safe(V,t,N): return all(N*dist(v*t)>=1 for v in V)
# 1) direct exit for missing-one family
bad=0;cnt=0
for N in range(4,121):
  for h in range(2,N//2+1):
    V=[v for v in range(1,N+1) if v!=h]; m=-(-N//h)+1; D=h*m+1
    cnt+=1; bad+= not safe(V,Fr(m,D),N)
print("direct exit",cnt,"bad",bad)
# 2) strict split criterion brute force (small N): existence of t safe for V with F part passing f+1 threshold
def split_ok(V,N,P):
  F=[v for v in V if v%P==0]; f=len(F)
  if not(0<f<N-1): return None
  # candidate t: safe times are rational; search denominators up to bound
  for Dn in range(1,4*N*P+1):
    for a in range(1,Dn):
      if gcd(a,Dn)!=1: continue
      t=Fr(a,Dn)
      if safe(V,t,N) and all((f+1)*dist(Fr(v,P)*(P*t))>=1 for v in F): return True
  return False
mism=0;tot=0
for N in range(4,13):
  for h in range(2,N//2+1):
    V=[v for v in range(1,N+1) if v!=h]
    for P in range(2,N+1):
      r=split_ok(V,N,P)
      if r is None: continue
      q=N//P; D=P*(q+1); pred = D>N+h and gcd(h,D)==1
      tot+=1
      if r!=pred: mism+=1; print("mismatch",N,h,P,r,pred)
print("criterion",tot,"mismatch",mism)
# 3) table counterexamples p=3
for N,U,s in [(29,[38,40,41,43],Fr(31,78)),(36,[10,11,13,14,16],Fr(4,13))]:
  b=s.denominator; F=[3*(1+b*j) for j in range(N-1-len(U))]
  V=U+F; f=len(F)
  subok=all((f+1)*dist(Fr(v,3)*s)>=1 for v in F)
  blocked=[[v for v in U if N*dist(v*(s+k)/3)<1] for k in range(3)]
  allsafe=[safe(V,(s+k)/3,N) for k in range(3)]
  print("table",N,"sub",subok,"blockers",blocked,"any k safe",any(allsafe))
# 4) p=3 prime family
p=3;z=3;B=p*(p-1)-1;N=2*p*B;m=(p-1)**2;D=N-m;M=lcm(*range(1,N+1))**z
F=[p*i for i in range(1,D-1)]+[p*M]; Y=[D*(M+i) for i in range(2,B+3) if i%p]
V=F+Y; s=Fr(M+1,D*M); f=len(F)
print("fam p=3 N",N,"count",len(V)==N-1,"sub",all((f+1)*dist(Fr(v,p)*s)>=1 for v in F),"safe k:",[k for k in range(p) if safe(V,(s+k)/p,N)])
# 5) (1,3,16)
print("1,3,16 17/32",safe([1,3,16],Fr(17,32),4),[ (17*v)%32 for v in (1,3,16)])
print("N=4j 3/(6j+1)",all(safe([v for v in range(1,4*j+1) if v!=2*j],Fr(3,6*j+1),4*j) for j in range(1,30)))
print("(1,3,4):",safe([1,3,4],Fr(5,12),4),safe([1,3,4],Fr(3,7),4))
