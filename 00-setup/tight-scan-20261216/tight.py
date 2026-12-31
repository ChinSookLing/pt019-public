from fractions import Fraction as F
from itertools import combinations
from math import gcd
from functools import reduce
def d(x):x=x-(x.numerator//x.denominator);return min(x,1-x)
def tight(V,N):
    t=F(1,N)
    # tight iff no x with all ||ux||>1/N ; check candidate points: midpoints between consecutive breakpoints of the bad set boundaries
    pts=set()
    for u in V:
        for k in range(u+1):
            for s in (F(k,u)-F(1,N*u),F(k,u)+F(1,N*u)):
                if 0<=s<=1: pts.add(s)
    pts=sorted(pts)
    for a,b in zip(pts,pts[1:]):
        m=(a+b)/2
        if all(d(u*m)>t for u in V): return False
    return True
import sys
for N,U in [(5,24),(6,18),(7,14),(8,12)]:
    out=[]
    for V in combinations(range(1,U+1),N-1):
        if reduce(gcd,V)!=1: continue
        if tight(V,N): out.append(V)
    print(N,U,out,flush=True)
