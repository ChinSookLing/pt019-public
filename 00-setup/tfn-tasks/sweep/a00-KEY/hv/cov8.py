import sys,itertools; sys.path.insert(0,'../PT019-KEY-BPRIME-A00'); import reader
from fractions import Fraction as F
from math import floor
def fold(t): f=t%1; return min(f,1-f)
for N,P in [(3,5),(8,13)]:
  M=P-N; pool=[v for v in range(1,3*M) if v!=P]; n=bad=0
  for V in itertools.combinations(pool,N-1):
    n+=1
    for sd in (False,True):
      r=reader.bprime(N,list(V),P,sd); t=r[1]
      if any(N*fold(t*v)<1 for v in V): bad+=1
      if sd:
        w,x=r[2],r[3]
        if any((N-1)*fold(x*v)<1 or floor(x*v)!=floor(t*v) for v in V if v!=w): bad+=1
  print(N,P,"tables",n,"bad",bad)
