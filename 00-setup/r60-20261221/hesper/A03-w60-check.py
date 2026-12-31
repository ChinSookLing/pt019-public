import sys;sys.path.insert(0,'.')
from witness60 import *
from fractions import Fraction as F
import math,time
N=12
def check(res,N):
  V=res['V'];D=res['D'];b=res['b'];u=res['u']
  Z=sorted({fold(v,D) for v in V});Y=[z for z in Z if z!=b];C=len(Y)+1
  H=lambda z:math.gcd(z,D)*((D-1)//(N*math.gcd(z,D)))
  assert b>2*H(b)
  assert all(norm(y*u)>=F(1,C) for y in Y),'child'
  pm,pp=res['p_minus'],res['p_plus']
  G=lambda p:fold(b*p,D)>H(b)
  assert G(pm) and G(pp) and all(not G(p) for p in range(pm+1,pp))
  assert pm<=D*u<=pp
  blk=lambda p:[y for y in Y if N*fold(y*p,D)<D]
  return len(Y),C,pp-pm,bool(blk(pm)),bool(blk(pp))
t=time.time()
for (i,j,sg,br) in [(1,2,1,'adjacent'),(3,7,-1,'adjacent'),(2,5,-1,'skip'),(4,5,-1,'same')]:
  V,D,z0,other=pair(N,i,j,sg)
  Zs=sorted({fold(v,D) for v in V.values()})
  H=lambda z:math.gcd(z,D)*((D-1)//(N*math.gcd(z,D)))
  bs=[z for z in Zs if z>2*H(z)]; print("bs",len(bs),len(Zs))
  for b in bs[:3]:
    try:
      r=obstruction(N,i,j,sg,b,br);print(i,j,sg,br,check(r,N))
    except AssertionError as e: print('ASSERT',i,j,sg,br,b,e)
print(time.time()-t)
