from fractions import Fraction as F
from itertools import combinations
from math import gcd
from functools import reduce
def fd(x): x=x%1; return min(x,1-x)
def G(V,i,N):
  q=N-1; C=[v for v in V if v!=i]
  pts=set([F(0),F(1)])
  for v in V:
    for T in (q,N):
      for k in range(v+1):
        for e in (F(1,T),-F(1,T)):
          x=(k+e)/v
          if 0<=x<=1: pts.add(x)
  pts=sorted(pts)
  samp=[]
  for a,b in zip(pts,pts[1:]): samp+= [a,(a+b)/2]
  samp.append(pts[-1])
  # walk: relaxed components of child (C safe at 1/N, same winding = continuity of relaxed safety)
  comp_strong=False; comp_parent=False; ok=False
  for x in samp:
    if all(fd(v*x)>=F(1,N) for v in C):
      if all(fd(v*x)>=F(1,q) for v in C): comp_strong=True
      if fd(i*x)>=F(1,N): comp_parent=True
      if comp_strong and comp_parent: return True
    else:
      comp_strong=comp_parent=False
  return False
tot=bad=0
for N in range(4,8):
  q=N-1; M=(3*q)//2
  for V in combinations(range(1,M+1),q):
    if reduce(gcd,V)!=1: continue
    tot+=1
    if not any(G(V,i,N) for i in V): bad+=1; print("NO G",N,V)
print("N=4..7 inputs with 2max<=3q:",tot,"all-fail:",bad)
