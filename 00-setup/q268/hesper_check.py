# Hesper check of Kimi Q268 gcd lemma: for small V with g_w ∤ w, every legal s (grid) admits t=s+k/g.
from fractions import Fraction as F
from math import gcd
from functools import reduce
from itertools import combinations
def d(x): x=x%1; return min(x,1-x)
fails=0;cases=0
for N in range(4,8):
  q=N-1
  for V in combinations(range(1,16),q):
    for w in V:
      B=[u for u in V if u!=w]; g=reduce(gcd,B)
      if w%g==0: continue
      D=2*N*(N-1)*max(V)
      for a in range(D):
        s=F(a,D)
        if all(d(u*s)>=F(1,N-1) for u in B):
          cases+=1
          if not any(d(w*(s+F(k,g)))>=F(1,N) for k in range(g)): fails+=1
print("cases",cases,"fails",fails)
