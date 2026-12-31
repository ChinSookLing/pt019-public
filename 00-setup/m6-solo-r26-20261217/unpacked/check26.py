"""No solver imports. Finite controls only."""
from fractions import Fraction as F
from math import lcm
from itertools import combinations
if not __debug__:raise RuntimeError
for V in ((1,),(-2,2),(1,3,7),(1,2,3,4),(1,3,7,9),(1,2,3,4,5),(2,3,4,9,14),(6,18,42),(1,2,3,4,5,6)):
    N=len(V)+1
    D=N*lcm(*V)
    def grid(d):
        return [i for i in range(d) if all(N*min(i*v%d,-i*v%d)>=d for v in V)]
    A=grid(D);B=grid(2*D)
    S=set(A);C=sum(i-1 not in S or 2*i-1 not in B for i in A)
    assert 2*len(A)-len(B)==C and C%2==int(all(v%2 for v in V))
    print(V,F(A[0],D),len(A),len(B),C)
for V,W,D,E in [((1,3,7),(1,),84,F(1,2)),((1,3,4,5,7),(1,3),2520,F(1,2))]:
    N=len(V)+1
    def bad(w,q):return N*min(q*w%D,-q*w%D)<D
    pts={q for q in range(int(D*E)+1) if not any(bad(w,q) for w in W)}
    votes=[{q for q in pts if bad(v,q)} for v in V if v not in W]
    edges=sorted([len(a&b) for a,b in combinations(votes,2)],reverse=True)
    print('tree',V,len(pts),list(map(len,votes)),edges,len(pts)-sum(map(len,votes))+sum(edges[:len(votes)-1]),len(pts-set.union(*votes)))
