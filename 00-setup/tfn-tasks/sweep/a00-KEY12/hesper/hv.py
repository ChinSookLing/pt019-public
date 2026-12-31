# A03 Hesper exact checks for KEY-12 items a,b,c,g (own code, Fractions/ints only)
from fractions import Fraction as F
from itertools import product
import math
def d3(W,t,N):
    # min ||w t|| - 1/N  (exact)
    return min(min((w*t)%1, 1-(w*t)%1) for w in W) - F(1,N)
def shortest_sup(W,bound):
    best=None
    for a,b in product(range(-bound,bound+1),repeat=2):
        # solve c from a*W0+b*W1+c*W2=0
        s=a*W[0]+b*W[1]
        if s%W[2]==0:
            c=-s//W[2]
            if (a,b,c)!=(0,0,0) and abs(c)<=bound:
                n=max(abs(a),abs(b),abs(c))
                if best is None or n<best: best=n
    return best
out=[]
# a
W=(100,110,111)
s=shortest_sup(W,10)
out.append(f"a) (100,110,111): shortest sup-norm relation = {s} (none <10: {s==10}); (-10,-1,10)·W={-10*100-110+1110}; D3 margin at 1/222 = {d3(W,F(1,222),4)} >0")
# b
okb=True; minmargin=None
for B in range(3,61):
    W=(B*B,B*B+B,B*B+B+1); Z=W[2]
    s=shortest_sup(W,B)
    m=d3(W,F(1,2*Z),4)
    if s!=B or m<=0 or math.gcd(*W)!=1: okb=False; print("FAIL",B,s,m)
    minmargin=m if minmargin is None else min(minmargin,m)
out.append(f"b) B=3..60: shortest relation sup-norm == B all: {okb}; min D3 margin at 1/(2Z) = {minmargin} (>= 1/12? {minmargin>=F(1,12)})")
# c
W=(1,2,3); rels=[z for z in product(range(-2,3),repeat=3) if z!=(0,0,0) and sum(x*y for x,y in zip(z,W))==0]
# rank
import itertools
def rank(vs):
    M=[list(map(F,v)) for v in vs]; r=0
    for c in range(3):
        p=next((i for i in range(r,len(M)) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(len(M)):
            if i!=r and M[i][c]!=0:
                f=M[i][c]/M[r][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        r+=1
    return r
best=max(d3(W,F(a,D),4) for D in range(1,201) for a in range(1,D))
eq=[(a,D) for D in range(1,201) for a in range(1,D) if d3(W,F(a,D),4)==0 and math.gcd(a,D)==1]
out.append(f"c) (1,2,3): short relations |z|<3 rank = {rank(rels)}; max D3 margin over a/D, D<=200 = {best}; equality times (reduced) = {eq}")
# g
W=(1,2,3,4,6); r=[min((w*1)%5,5-(w%5)) for w in W]
out.append(f"g) (1,2,3,4,6) at 1/5 folded residues = {r}; D3 margin = {d3(W,F(1,5),6)}")
print("\n".join(out))
