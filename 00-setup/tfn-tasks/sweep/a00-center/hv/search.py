from g import *
import sys
out=open('search.out','w')
for N in range(4,9):
    H={4:12,5:12,6:12,7:12,8:11}[N]
    cnt=0;bad=0
    for V in combinations(range(1,H+1),N-1):
        g=0
        for v in V: g=gcd(g,v)
        if g!=1 or all(v%2 for v in V): continue
        m=M(V)
        if not (Fr(1,N)<=m<Fr(1,N-1)): continue
        cnt+=1
        ok,w,tr=G(V)
        if not ok: bad+=1; print('G FAILS',N,V,'M',m,'tried',tr,file=out,flush=True)
    print('N',N,'H',H,'tested',cnt,'G-fail',bad,file=out,flush=True)
