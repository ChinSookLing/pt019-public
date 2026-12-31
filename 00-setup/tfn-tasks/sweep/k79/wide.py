from fractions import Fraction as F
import itertools, math
def longest(Vp,N):
    pts=set([F(0),F(1)])
    for v in Vp:
        for k in range(0,N*v+1): pts.add(F(k,N*v))
    pts=sorted(pts); best=F(0); cur=None
    for a,b in zip(pts,pts[1:]):
        m=(a+b)/2
        ok=all(N*min((m*v)%1,1-(m*v)%1)>=1 for v in Vp)
        if ok:
            cur = a if cur is None else cur; best=max(best,b-cur)
        else: cur=None
    return best
for N in range(4,8):
  worst=(10**9,None)
  for Vp in itertools.combinations(range(1,15),N-2):
    if math.gcd(*Vp)!=1: continue
    R=max(Vp); L=longest(Vp,N); r=L*(R+1)
    if r<worst[0]: worst=(r,Vp,L)
  print(N,'min L*(R+1)=',float(worst[0]),worst[1],worst[2],flush=True)
