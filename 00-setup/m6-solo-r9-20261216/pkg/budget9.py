"""Exact test of a stringent obstruction by a weighted relation. Uses finite tiny inputs."""
from math import ceil
from transfer import *
from audit9 import child,endpoints
from itertools import combinations,product
from collections import Counter
def cheap(B,w,d,z):
    ranges=[range(1-ceil(z/r),ceil(z/r)) for r in d]
    for k in product(*ranges):
        if sum(x*y for x,y in zip(k,B))==w and sum(r*abs(x) for r,x in zip(d,k))<z:
            return k
def main():
    n=5
    c=Counter()
    for V in combinations(range(1,13),4):
        for w in V:
            B=tuple(v for v in V if v!=w)
            s=child(B)
            _,_,_,d,z=demand(B,w,s)
            if z<=0:continue
            ref=endpoints(B+(w,),[(-r,r) for r in d]+[(z,1-z)])
            k=cheap(B,w,d,z)
            if k:assert ref is None
            c[ref is not None,k is not None]+=1
            if ref is None and not k and c[False,False]<=6:
                print('no strict low-cost certificate',B,w,s,'deltas',d,'z',z,'known full t',endpoints(V,[(F(1,n),1-F(1,n))]*len(V)))
    print('N=5, max=12. guard needed. pair keys: local hit, strict low-cost obstruction',sorted(c.items()))
if __name__=='__main__': main()
