from gate27 import *
from audit27 import intervals
for V in [(1,),(-2,2),(1,3,7),(1,2,3,4),(1,3,4,7),(1,3,4,5,9),(1,3,7,9),(2,3,4,9,14)]:
    z=classify(V);I=intervals(V)
    p=sum(b>a for a,b in I)
    assert (sum(j for v,j,k in z),sum(k for v,j,k in z))==(p,len(I)-p)
    pairs=isolation(V)
    assert sum(pairs.values())==len(I)-p
    print('split',V,p,len(I)-p,z)
for V in [(6,18,42),(1,3,4,6,7,9,12),(1,2,3,4,5,7,12),(1,2,3,4,5,6,8,14)]:
    z=isolation(V)
    I=intervals(V)
    assert sum(z.values())==sum(l==r for l,r in I)
    print('pairs',V,z)
