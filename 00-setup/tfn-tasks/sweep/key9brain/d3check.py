from fractions import Fraction as F
from math import gcd, floor, ceil
from functools import reduce
def d3(vs,t):
    a,d=t.numerator,t.denominator;N=len(vs)+1
    return all(N*min(a*v%d,d-a*v%d)>=d for v in vs)
def safe_in(vs,L,R):
    """exact safe subset of [L,R]: complement of open forbidden intervals for all v"""
    N=len(vs)+1; segs=[(L,R)]
    for v in vs:
        h0=floor((L*N*v-1)); h1=ceil(R*N*v+1)
        for h in range(int(h0)//N-1,int(h1)//N+2):
            lo=F(N*h-1,N*v); hi=F(N*h+1,N*v); new=[]
            for a,b in segs:
                if hi<=a or lo>=b: new.append((a,b)); continue
                if a<=lo: new.append((a,lo))
                if hi<=b: new.append((hi,b))
            segs=[(a,b) for a,b in new if a<=b]
    # endpoint touching open intervals: point lo==hi segments kept; verify with d3
    return segs
def window_scan(vs,N,nwin):
    M=max(vs); p=2*N-1; a=pow(M,-1,p); j0=a*M//p
    out=[]
    for l in range(nwin):
        j=(j0+l)%M; L=F(N*j+1,N*M); R=F(N*j+N-1,N*M)
        s=safe_in(vs,L,R); out.append((j,s,[d3(vs,x) for seg in s for x in seg]))
    return j0,out
V=[23,24,36,60,147]
print('gcd',reduce(gcd,V),'mod11',[v%11 for v in V])
j0,o=window_scan(V,6,7)
print('j0',j0)
for r in o: print(r)
# brute-force exact: all t=a/d, d up to bound? exact via endpoint candidates on whole (0,1/2]
cands=set()
for v in V:
    for h in range(0,6*v+2):
        for x in (F(6*h-1,6*v),F(6*h+1,6*v)):
            if 0<x<1: cands.add(x)
good=sorted(t for t in cands if d3(V,t))
print('global safe endpoint count',len(good),'first',good[:3])
print('43/138',d3(V,F(43,138)))
# Kimi probe
print('Kimi N=3 {6,7}:',d3([6,7],F(16,21)),d3([6,7],F(7,9)))
j0,o=window_scan([6,7],3,2); print(j0,o)
