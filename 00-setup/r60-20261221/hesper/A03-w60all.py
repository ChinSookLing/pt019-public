import sys;sys.path.insert(0,'.')
from witness60 import *
exec(open('/tmp/w60.py').read().split('t=time.time()')[0])
import math
N=int(sys.argv[1]);cnt=0;bad=0
for i in range(1,N):
  for j in range(i+1,N):
    for sg in (1,-1):
      V,D,z0,other=pair(N,i,j,sg)
      Zs=sorted({z0}|set(other))
      H=lambda z:math.gcd(z,D)*((D-1)//(N*math.gcd(z,D)))
      for b in [z for z in Zs if z>2*H(z)]:
        brs=['adjacent','skip']+(['same'] if sg==-1 and j==i+1 else [])
        for br in brs:
          try:
            r=check(obstruction(N,i,j,sg,b,br),N); cnt+=1
            assert r[3] and r[4]
          except AssertionError as e: bad+=1;print('BAD',i,j,sg,b,br,e)
print('N',N,'cases',cnt,'bad',bad)
