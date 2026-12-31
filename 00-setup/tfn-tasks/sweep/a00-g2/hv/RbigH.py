from g import *
import sys
N=int(sys.argv[1]); H=int(sys.argv[2])
out=open(f'Rbig-{N}-H{H}.out','w')
def pre(V,N):
    # every q<=N must divide some v (else t=1/q safe-ish); necessary for M<1/(N-1)
    return all(any(v%q==0 for v in V) for q in range(2,N))
from R import Rtest
cnt=0;fails=0
for V in combinations(range(1,H+1),N-1):
    g=0
    for v in V: g=gcd(g,v)
    if g!=1 or all(v%2 for v in V): continue
    if not pre(V,N): continue
    m=M(V)
    if not (Fr(1,N)<=m<Fr(1,N-1)): continue
    cnt+=1
    if not Rtest(V): fails+=1; print('R FAIL',V,m,file=out,flush=True)
print('N',N,'H',H,'tight',cnt,'Rfail',fails,file=out,flush=True)
