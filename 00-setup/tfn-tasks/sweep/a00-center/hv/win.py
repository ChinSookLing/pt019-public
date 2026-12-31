from g import *
from collections import Counter
c=Counter(); ex=[]
for N in range(4,9):
    H={4:12,5:12,6:12,7:12,8:11}[N]
    for V in combinations(range(1,H+1),N-1):
        g=0
        for v in V: g=gcd(g,v)
        if g!=1 or all(v%2 for v in V): continue
        m=M(V)
        if not (Fr(1,N)<=m<Fr(1,N-1)): continue
        # rank directions by r; find smallest-r winning
        ds=sorted(dirs(V),key=lambda A:rr(V,A)); theta=Fr(1,N); beta=Fr(1,N-1)
        for rank,A in enumerate(ds):
            ok=False
            for cc,dp,Z in merges(V,A):
                for n in comps(Z,beta):
                    L,R=LR(V,A,n,theta)
                    if ceil(L)<=floor(R): ok=True;break
                if ok:break
            if ok:
                eB=all(A[i]==0 for i in range(len(V)-1))
                c[(rank, 'eB-only' if eB else 'other')]+=1; break
print(sorted(c.items()))
