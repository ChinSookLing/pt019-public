import sys
# near-equal-spacing / near-tight probes: u = k*b + e, b in tight bases, e in {-R..R}^6
import sys, itertools, time
from math import gcd
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import pf
bases=[(1,2,3,4,5,6),(1,3,4,5,9,12),(1,2,3,4,5,7),(1,2,3,4,6,7)]
k0,k1,R=map(int,sys.argv[1:4]); c=n=0; t=time.time()
for b in bases:
  for k in range(k0,k1+1):
    for e in itertools.product(range(-R,R+1),repeat=6):
        u=sorted(k*x+y for x,y in zip(b,e))
        if u[0]<=0 or len(set(u))<6: continue
        c+=1
        if pf(u) is None: n+=1; print('MISS',u,flush=True)
print('near-tight k',k0,k1,'R',R,'tried',c,'misses',n,round(time.time()-t,1))
