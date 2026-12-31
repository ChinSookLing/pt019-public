from itertools import combinations_with_replacement
from fractions import Fraction as F
from widest import choose,select,lift
def brute(u):
    n=len(u)+1; N=n+1
    seen=set()
    for x in u:
        for k in range(x):
            s=F(n*k+1,n*x)
            if any(min(y*s%1,-y*s%1)<F(1,n) for y in u):continue
            # Extend from s by exact distances to left and right boundaries.
            def window(q):
                return (s-min((y*s%1-F(1,q))/y for y in u),
                        s+min((-y*s%1-F(1,q))/y for y in u))
            seen.add(window(n)+window(N))
    return sorted(seen)
c=0
for d,M in [(1,20),(2,18),(3,10),(4,6)]:
    for u in combinations_with_replacement(range(1,M+1),d):
        cells=brute(u)
        best=max(cells,key=lambda p:(p[3]-p[2],-p[2])) if cells else None
        assert choose(u)==best,(u,best)
        c+=1
print('exact checks including ties and repetitions',c)
for V in [(4,8,13),(1,7,8,9),(1,3,4,5,9)]:
    print('input',V)
    for i,w in enumerate(V):
        u=V[:i]+V[i+1:]
        first=brute(u)[0]; best=choose(u)
        def describe(z):
            return ' '.join(map(str,z+(lift(w,len(V)+1,*z[2:]),)))
        print('omit',w,'earliest',describe(first),'widest',describe(best))
    print('selected',select(V))
for v in [(-2,),(-2,2,3), (1,2,3,4,5,6),(4,8,2**512+1)]:
    print('extra',v if max(v)<1000 else '(4, 8, 2**512+1)',select(v))
