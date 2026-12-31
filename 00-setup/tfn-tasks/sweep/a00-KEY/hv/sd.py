import sys,random; sys.path.insert(0,'../PT019-KEY-BPRIME-A00')
import reader
from fractions import Fraction as F
from math import floor
def isprime(n): return n>1 and all(n%d for d in range(2,int(n**.5)+1))
def fold(t): f=t%1; return min(f,1-f)
random.seed(1227);tot=0;bad=0;none=0;eq=0
for N in range(4,40):
  P=2*N-1
  if not isprime(P): continue
  M=P-N; pool=[v for v in range(1,3*M) if v!=P]
  for _ in range(300):
    V=random.sample(pool,N-1); tot+=1
    r=reader.bprime(N,V,P,True)
    if r is None: none+=1; continue
    t=r[0] if isinstance(r[0],F) else r[1]
    # locate t, w, x in result
    flat=[]; 
    def walk(o):
      if isinstance(o,(tuple,list)):
        for z in o: walk(z)
      else: flat.append(o)
    walk(r)
    fr=[z for z in flat if isinstance(z,F)]
    if len(fr)<2: bad+=1; print("shape",r); continue
    t,x=fr[0],fr[-1]; w=[z for z in flat if isinstance(z,int) and z in V]
    w=w[-1]
    if any(N*fold(t*v)<1 for v in V): bad+=1;print("t",N,V,r);continue
    for v in V:
      if v==w: continue
      if (N-1)*fold(x*v)<1 or floor(x*v)!=floor(t*v): bad+=1;print("x",N,V,r);break
      if (N-1)*fold(x*v)==1: eq+=1
print("g=1 SD tables",tot,"bad",bad,"none",none,"equality hits",eq)
