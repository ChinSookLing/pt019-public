# PT-019 N=6 all-in step 1: least D3 denominator for all non-decreasing primitive 5-tuples, max<=40. Exact integers.
import numpy as np, itertools, math, collections, sys
from fractions import Fraction as F
N=6; VMAX=40; DMAX=int(sys.argv[1]) if len(sys.argv)>1 else 80
T=np.array([c for c in itertools.combinations_with_replacement(range(1,VMAX+1),5) if math.gcd(*c)==1],dtype=np.int16)
n=len(T); print('primitive tables',n)
least=np.zeros(n,np.int32); besta=np.zeros(n,np.int32)
strict=np.zeros(n,np.int32)  # least d with strict pass
v=np.arange(VMAX+1)
for d in range(2,DMAX+1):
    for a in range(1,d//2+1):
        if math.gcd(a,d)!=1: continue
        r=(a*v)%d; m=np.minimum(r,d-r)
        g=(N*m>=d); gs=(N*m>d)
        un=least==0
        if un.any():
            idx=np.nonzero(un)[0]; ok=g[T[idx]].all(1); least[idx[ok]]=d; besta[idx[ok]]=a
        us=strict==0
        if us.any():
            idx=np.nonzero(us)[0]; ok=gs[T[idx]].all(1); strict[idx[ok]]=d
print('unresolved (least) d>%d:'%DMAX,(least==0).sum(),' no strict found d<=%d:'%DMAX,(strict==0).sum())
np.savez('step1.npz',T=T,least=least,besta=besta,strict=strict)
