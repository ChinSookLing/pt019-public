from itertools import combinations
from fractions import Fraction as F
import sys
def t4(W,N): return any(all(w%q for w in W) for q in range(2,N+1))
def t6(W,N):
    ev=[w for w in W if w%2==0]
    if len(ev)!=1: return False
    R=ev[0]; return all(w*2<=(N-2)*R for w in W if w%2)
def t7(W,N):
    for w in W:
        if w%2==0: continue
        U=[v for v in W if v>w or v%2==0]
        s=sum(F(2,N)+F(2*w,(N-2)*v) for v in U)
        if s<1: return True
    return False
def relq(W,K):  # short 3-term relation a±b=±c with coeffs 1 or 2  (cheap proxy)
    S=set(W)
    return any((a+b in S) or (2*a-b in S and 2*a-b>0) for a in W for b in W if a!=b)
for N,B in [(8,20),(9,18),(10,17),(11,16)]:
    n=N-1; tot=c4=c6=c7=unc=0; ex=[]
    for W in combinations(range(1,B+1),n):
        tot+=1
        if t4(W,N): c4+=1; continue
        if t6(W,N): c6+=1; continue
        if t7(W,N): c7+=1; continue
        unc+=1
        if len(ex)<3: ex.append(W)
    print(f"N={N} B={B} tables={tot} T4={c4} T6={c6} T7={c7} uncovered={unc} eg={ex}",flush=True)
