from fractions import Fraction as F
from math import gcd
import random
def safeset(V,th):
    # returns list of closed safe intervals in [0,1/2] (complement of open arcs)
    iv=[]
    for v in V:
        for k in range(v//2+2): iv.append((F(k,v)-th/v, F(k,v)+th/v))
    iv.sort(); cur=F(0); out=[]
    for a,b in iv:
        if a>=cur: out.append((cur,a))
        cur=max(cur,b)
    if cur<=F(1,2): out.append((cur,F(1,2)))
    return [(max(a,F(0)),min(b,F(1,2))) for a,b in out if a<=F(1,2) and b>=0]
random.seed(4); bad=0; n=0
for N in range(4,23):
    for b in range(1,N):
        for _ in range(3):
            m=random.randint(1,40); w=m*N
            V=sorted(set([v for v in range(1,N) if v!=b]+[w])); n+=1
            S=safeset(V,F(1,N))
            if not any(a<bb for a,bb in S): bad+=1; print("no strict",N,b,w)
print("4: one-row replace w=mN, strict safe exists:",n,"bad",bad)
# formula (1)
def M(V,lo,hi,steps):
    pass
bad=0;n=0
for N in range(5,19):
    for b in range(N//2+1,N):
        for a in range(2,6):
            V=sorted(set([v for v in range(1,N) if v!=b]+[a*b])); c=N-b
            p=min(j for j in range(c,b) if gcd(j,b)==1); Mf=max(F(1,N),F(a,a*b+p))
            # check: safe at threshold Mf exists, strictly above none
            S=safeset(V,Mf); n+=1
            ok=len(S)>0 and not any(a_<b_ for a_,b_ in S)
            if not ok: bad+=1; print("F1 fail",N,b,a)
print("(1) peak formula:",n,"bad",bad)
