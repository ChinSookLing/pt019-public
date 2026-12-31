from fractions import Fraction as F
from itertools import combinations
from math import gcd
from functools import reduce
import sys
def A(V,c):
    iv=[]
    for v in V:
        for k in range(0,v+1):
            a=F(k,v)-c/v; b=F(k,v)+c/v
            iv.append((max(a,F(0)),min(b,F(1))))
    iv=[x for x in iv if x[1]>x[0]]; iv.sort()
    cov=F(0); cs,ce=iv[0]
    for a,b in iv[1:]:
        if a>ce: cov+=ce-cs; cs,ce=a,b
        else: ce=max(ce,b)
    cov+=ce-cs; return 1-cov
def crit(V,N):
    C=set()
    for x,y in combinations(V,2):
        D=(x+y)//gcd(x,y)
        for k in range(1,D):
            if N*k<D: C.add(F(k,D))
    return C
worst=(10,None)
for N,M in [(3,40),(4,18),(5,13),(6,11),(7,10)]:
    cnt=0
    for V in combinations(range(1,M+1),N-1):
        if reduce(gcd,V)!=1: continue
        for c in crit(V,N):
            if c<=F(2,N*N): continue
            a=A(V,c); r=(1-N*c)**2
            if a<r: print("CE",N,V,c,a,r,flush=True); cnt+=1
            elif r>0 and a/r<worst[0]: worst=(a/r,(N,V,c))
    print(N,M,"CEs",cnt,"worst ratio",float(worst[0]),worst[1],flush=True)
