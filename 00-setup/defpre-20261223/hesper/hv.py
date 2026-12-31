from fractions import Fraction as F
from itertools import permutations
def d(z): z=z-(z.numerator//z.denominator); return min(z,1-z)
# N=6 example
N=6;th=F(1,6);H=[5,6,7];b,c=4,1;x,y=F(1,22),F(10,22)
for t in (x,1-x,y,1-y): assert all(d(h*t)>=th for h in H)
print('cross c', abs(d(c*x)-d(c*y)), '>=1/3', abs(d(c*x)-d(c*y))>=2*th)
print('in-group b', d(2*b*x), d(2*b*y), all(d(2*b*t)>=2*th for t in (x,y)))
print('5/11 safe', all(d(v*F(5,11))>=th for v in [1,4,5,6,7]))
# exact decider: T_{b,c} max-min of d(ct)
def decide(V,N):
    th=F(1,N);best=F(0)
    for b,c in permutations(V,2):
        Hs=[v for v in V if v not in (b,c)]
        pts={F(0),F(1)}
        for h in Hs:
            for k in range(N*h+1): pts.add(F(k,N*h))
        for k in range(2*N*b+1): pts.add(F(k,2*N*b))
        for k in range(2*c+1): pts.add(F(k,2*c))
        pts=sorted(pts)
        def inT(t): return all(d(h*t)>=th for h in Hs) and d(2*b*t)>=2*th
        cand=[p for p in pts if inT(p)]
        # interior points of segments: add midpoints only matter for membership; extrema of d(ct) on T at endpoints or k/(2c) (included)
        if cand:
            vals=[d(c*t) for t in cand]; best=max(best,max(vals)-min(vals))
    return best
print('N5 (1,2,3,6)', decide([1,2,3,6],5), '< 2/5')
print('N5 (1,2,3,4)', decide([1,2,3,4],5))
