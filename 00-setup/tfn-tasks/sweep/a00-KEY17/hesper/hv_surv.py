"""A03 KEY-17 check 4 (survivor) + check 3 helpers. Own exact integer code."""
from fractions import Fraction as F
from math import gcd
from functools import reduce
V=(1,16,17,19,21,23,30); N=8
def ok(W,a,d):
    n=len(W)+1; return 0<a<d and all(n*min((a*v)%d,d-(a*v)%d)>=d for v in W)
print('N',N,'primitive gcd',reduce(gcd,V),'max',max(V),'cap (N(N-1)/2)^(N-2)=',(N*(N-1)//2)**(N-2))
print('57/128 residues', tuple((57*v)%128 for v in V),'folds',tuple(min((57*v)%128,128-(57*v)%128) for v in V),
      'min fold',min(min((57*v)%128,128-(57*v)%128) for v in V),'D3 lhs 8*minfold=',8*16,'>= 128 equality', ok(V,57,128))
print('1/8 ok?',ok(V,1,8),'(row 16: 16/8 integer)')
print('k/16 passing k:',[k for k in range(1,16) if ok(V,k,16)])
# least passing denominator, all passing fractions with that d
for d in range(2,2000):
    P=[a for a in range(1,d) if gcd(a,d)==1 and ok(V,a,d)]
    if P: print('least passing denominator',d,'numerators',P); break
# scanner region (Meter.region): 1/(N m) ok iff every |v| mod Nm in [m, Nm-m]
m=1; print('region check row 16:',16%(N*m),'in [1,7]?',1<=16%8<=7)
# endpoint order: reader enumerates rows in input order, k ascending; first hit
import sys; sys.path.insert(0,'/workspace/work/sweep/key17/a00/PT019-KEY-17-A00')
import terminal17 as T
first=None
for v in V:
    for k in range(v):
        if ok(V,N*k+1,N*v): first=(v,k,N*k+1,N*v); break
    if first: break
print('first endpoint hit (row,k,a,d):',first,' reader:',T.read(V))
print('all passing endpoint candidates:',[(v,k) for v in V for k in range(v) if ok(V,N*k+1,N*v)])
# GateC.enough not reproduced here (Lean decide +kernel in survivor); noted.
