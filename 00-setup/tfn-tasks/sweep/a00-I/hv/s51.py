# guard for GLM GAP on SWEEP-I §5.1: run A00 back.possible over all h<=m/2, N=5..22
import sys; sys.path.insert(0,'.')
import back
bad=[]
for N in range(5,23):
  for h in range(1,N):
    if 2*h>N-1: continue
    C=tuple(v for v in range(1,N) if v!=h); g=back.possible(C)
    if g!=([9] if (N,h)==(6,2) else []): bad.append((N,h,g))
print('h<=m/2, N=5..22: mismatches',bad)
