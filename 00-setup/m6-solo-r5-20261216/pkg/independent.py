"""Rebuild the switch counterexample by interval intersections, no reflection."""
from fractions import Fraction as F
V=(1,4,5,6,7,9,11,13,16,17,23)
n=len(V);N=n+1
G={};good=set()
for w in V:
    cells=[(F(0),F(1),F(0),F(1))]
    for x in V:
        if x==w: continue
        out=[]
        for a,b,l,r in cells:
            for i in range(x):
                A=max(a,F(n*i+1,n*x));B=min(b,F(n*i+n-1,n*x))
                if A<=B:out.append((A,B,max(l,F(N*i+1,N*x)),min(r,F(N*i+N-1,N*x))))
        cells=out
    A,B,L,R=min(cells,key=lambda z:(z[2]-z[3],z[2]))
    G[w]=[x for x in V if x!=w and ((L*x)%1==F(1,N) or (R*x)%1==F(N-1,N))]
    T=[max(L,F(N*i+1,N*w)) for i in range(w) if max(L,F(N*i+1,N*w))<=min(R,F(N*i+N-1,N*w))]
    if T:
        good.add(w)
        assert all(N*min((x*T[0])%1,(-x*T[0])%1)>=1 for x in V)
    print(w,len(cells),A,B,L,R,G[w],T[0] if T else 'trapped')
R={23}
for _ in range(n):R|={x for w in R for x in G[w]}
assert R=={4,11,13,16,17,23} and good=={7,9}
print('reachable',sorted(R),'successful',sorted(good))
