from fractions import Fraction as F
from itertools import product
def nm(x): x=x%1; return min(x,1-x)
def solve(rows,rho,Q,first=True):
    r=len(rows)
    if not first and max(rho[y] for y in rows)<=F(1,r+1): return []
    if r==1: return None
    grid=[F(k,Q) for k in range(Q)]
    for w in rows:
        if rho[w]>F(1,4): continue
        rest=[y for y in rows if y!=w]
        for a in grid:
            for b in grid:
                if b<=a: continue
                if nm(w*(a-b))<2*rho[w]: continue
                new=dict(rho)
                for y in rest: new[y]=rho[y]+max(nm(y*a),nm(y*b))
                if any(new[y]>F(1,2) for y in rest): continue
                s=solve(rest,new,Q,False)
                if s is not None: return [(w,a,b)]+s
    return None
for N in (5,6):
    V=list(range(1,N))
    for Q in (2*N, 4*N, 60):
        print(N,Q,solve(V,{y:F(1,N) for y in V},Q))
