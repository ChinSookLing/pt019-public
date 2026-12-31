from fractions import Fraction as F
from itertools import combinations
from math import floor,ceil
def comps(C,z):
    pts=set([F(0),F(1)])
    for v in C:
        for j in range(v+1):
            for e in (j+z, j+1-z): pts.add(e/v)
    pts=sorted(p for p in pts if 0<=p<=1); res=set()
    for a,b in zip(pts,pts[1:]+[pts[-1]]):
        for x in (a,(a+b)/2):
            if all(z<=v*x-floor(v*x)<=1-z for v in C):
                res.add(tuple(floor(v*x) if v*x-floor(v*x)!=0 or True else 0 for v in C))
    return res
def I(C,p,z):
    return max((pi+z)/v for pi,v in zip(p,C)), min((pi+1-z)/v for pi,v in zip(p,C))
import sys
for N in [int(a) for a in sys.argv[1:]]:
    m=N-1; th=F(1,N); be=F(1,m); worst={}
    for B in range(N,3*N):
        for C in combinations(range(1,B),N-2):
            for p in comps(C,th):
                l,r=I(C,p,th)
                if l>r: continue
                lb,rb=I(C,p,be)
                if lb<=rb: continue
                P=ceil(B*l-1+th); Q=floor(B*r-th)
                if Q>P: worst.setdefault(B,[]).append((C,p))
    print(N,'B with >=2 laps in new comp:',sorted(worst), 'min',min(worst) if worst else None, '3N-1=',3*N-1)
