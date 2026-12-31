from g import *
from R import Rtest
import sys
N=int(sys.argv[1]); H=3*N+2
base={1,N-1,N+1}
others=[v for v in range(2,H+1) if v not in base]
cnt=0;fail=[]
for rest in combinations(others,N-1-3):
    V=tuple(sorted(base|set(rest)))
    if all(v%2 for v in V): continue
    if not all(any(v%q==0 for v in V) for q in range(2,N)): continue
    m=M(V)
    if not (Fr(1,N)<=m<Fr(1,N-1)): continue
    cnt+=1
    if not Rtest(V): fail.append((V,m))
print('family(c) N',N,'H',H,'tight',cnt,'Rfail',len(fail),fail[:5],flush=True)
