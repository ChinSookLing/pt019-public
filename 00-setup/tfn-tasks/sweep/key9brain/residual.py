from itertools import combinations
from math import gcd
from functools import reduce
import sys
def R(N,Bmax):
    out=[]
    lim=max(2*N,(9*N)//4-30)
    n=N-1
    for vs in combinations(range(1,Bmax+1),n):
        if reduce(gcd,vs)!=1: continue
        B=vs[-1]
        if B<=lim: continue  # KEY-3 bounded (TEST)
        cut=False
        for k in range(1,N-1):
            if 4*k>N+2: break
            if vs[n-k]>=(N-k)*vs[n-k-1]: cut=True;break
        if cut: continue
        core=False
        if N>=5:
            for pair in combinations(range(n),2):
                C=[vs[i] for i in range(n) if i not in pair]
                if max(C)<=(N-3)*reduce(gcd,C): core=True;break
        if core: continue
        out.append(vs)
    return out
for N,B in [(4,30),(5,30),(6,24)]:
    r=R(N,B); print(N,B,len(r),r[:6])
