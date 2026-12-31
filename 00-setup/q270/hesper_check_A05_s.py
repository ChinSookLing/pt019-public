from fractions import Fraction as F
from math import gcd
def d(x): x=x%1; return min(x,1-x)
bad=0;tot=0
for N in range(4,30):
  q=N-1
  for w in range(1,q+1):
    if gcd(w,N)!=1 or 2*w>=N: continue
    a=pow(w,-1,N); s=F(a,N)-F(1,q*N*(N-w)); tot+=1
    ok=all(d(u*s)>=F(1,N-1) for u in range(1,q+1) if u!=w)
    if not ok: bad+=1; print("fail",N,w,[ (u,d(u*s)) for u in range(1,q+1) if u!=w and d(u*s)<F(1,N-1)][:3])
print("tot",tot,"bad",bad)
