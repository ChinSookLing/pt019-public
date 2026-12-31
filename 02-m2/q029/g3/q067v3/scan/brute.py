import sys, itertools, time
from math import gcd
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pf import pf
lo,hi=int(sys.argv[1]),int(sys.argv[2]); n=c=0; t=time.time()
for top in range(lo,hi+1):
  for r in itertools.combinations(range(1,top),5):
    u=r+(top,)
    g=0
    for x in u: g=gcd(g,x)
    if g!=1: continue
    c+=1
    if pf(u) is None: n+=1; print('MISS',u,flush=True)
print('top',lo,hi,'primitive',c,'misses',n,round(time.time()-t,1))
