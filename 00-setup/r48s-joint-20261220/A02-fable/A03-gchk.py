from fractions import Fraction as F
from math import floor
def good(xs,th):
    # intervals in [0,1] where all ||x t||>=th
    iv=[(F(0),F(1))]
    for x in xs:
        new=[]
        for k in range(x):
            lo,hi=F(k)/x+th/x,F(k+1)/x-th/x
            for a,b in iv:
                l,h=max(a,lo),min(b,hi)
                if l<=h:new.append((l,h))
        iv=new
    return iv
def G(v,w):
    q=len(v);N=q+1
    rest=[x for x in v if x!=w]
    C=good(rest,F(1,N)); S=good(rest,F(1,q)); P=good(v,F(1,N))
    hit=lambda A,a,b:any(max(a,l)<=min(b,h) for l,h in A)
    return any(hit(S,a,b) and hit(P,a,b) for a,b in C)
for v in [(1,3,4,5),(1,3,4,5,9),(1,2,3,4,5),(1,3,4,5,7),(1,4,5,6,7,11)]:
    print(v,''.join('1' if G(v,w) else '0' for w in v))
