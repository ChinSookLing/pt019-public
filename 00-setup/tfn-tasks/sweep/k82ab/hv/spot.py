from fractions import Fraction as F
import math
def Mok(N,u,R,M):
    lo,hi=F(1,N*u),F(N-1,N*R)
    if lo>hi: return False
    # safe set for M: M t in [k+1/N, k+1-1/N]
    k0=math.floor(M*lo)-1; k1=math.ceil(M*hi)+1
    for k in range(k0,k1+1):
        a=F(N*k+1,N*M); b=F(N*k+N-1,N*M)
        if max(a,lo)<=min(b,hi): return True
    return False
bad=0;n=0
for N in range(3,9):
  for u in range(1,25):
    for R in range(u,(N-1)*u+3):
      cond=(N+1)*R<=(N-1)*((N-1)*u+1)
      allM=all(Mok(N,u,R,M) for M in range(R,(N+1)*N*R+N*u+5))
      n+=1
      if cond!=allM: bad+=1; print("MISMATCH",N,u,R,cond,allM)
print("cases",n,"mismatch",bad)
