from g import *
V=(1,2,3,5,6,7,8); A=(0,1,1,2,2,2,3); th=Fr(1,8); be=Fr(1,7)
ms=merges(V,A); print('merges of A',[m[2] for m in ms])
for c,dp,Z in ms:
    for n in sorted(comps(Z,be)):
        L,R=LR(V,A,n,th); print(''.join(map(str,n)),L,R,ceil(L)<=floor(R))
print('t=147/640 min',min(fold(v*Fr(147,640)) for v in V))
