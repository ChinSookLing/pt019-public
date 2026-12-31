from fractions import Fraction as F
from math import gcd, ceil
from itertools import combinations
def d(x): x=x%1; return min(x,1-x)
def cdiv(a,b): return -(-a//b)
cases=fails=0
for N in range(4,10):
  q=N-1
  for V in combinations(range(1,19),q):
    for w in V:
      B=[u for u in V if u!=w]
      for m in range(2,40):
        if gcd(m,w)!=1: continue
        Dm=[u for u in B if u%m]
        lhs=cdiv(2*m,N)+sum(2*gcd(u,m)*cdiv(2*m,gcd(u,m)*N) for u in Dm)
        if lhs>=m: continue
        Den=N*(N-1)*m*2
        for a in range(0,Den,7):
          s=F(a,Den)
          if not all(d(u*s)>=F(1,N-1) for u in B): continue
          cases+=1
          ok=any(d(w*(s+F(k,m)))>=F(1,N) and all(d(u*(s+F(k,m)))>=F(1,N) and d(u*(s-F(k,m)))>=F(1,N) for u in B) for k in range(m))
          if not ok: fails+=1; print("FAIL",N,V,w,m,s)
    if cases>60000: break
  if cases>60000: break
print("cases",cases,"fails",fails)
