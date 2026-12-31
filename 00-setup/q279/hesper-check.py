from fractions import Fraction as F
from math import gcd
from functools import reduce
def delta(V):
    # candidate maxima at points where two |u x| distance lines cross: x = (k)/(u+v) or k/(u-v), plus multiples
    c=set()
    for u in V:
        for v in V:
            for d in {u+v,abs(u-v)}:
                if d:
                    for k in range(d+1): c.add(F(k,d))
    best=F(0)
    for x in c:
        m=min(min((u*x)%1,1-(u*x)%1) for u in V)
        if m>best: best,bx=m,x
    return best,bx
for V in [(1,4,5,6,7,11,13),(1,3,4,7),(1,2,3,9),(1,2,3,29),(1,2,3,4,5,6,14),(1,2,3,4,5,6,7,16)]:
    print(V,gcd(*V) if len(V)>1 else 1,delta(V))
