"""Opus equality-table test r>=2 (G5): standard table (1..N-1), lambda_j successive minima
(same rho / minima definition as Hesper RV-AB45 check /workspace/work/astraAB/hv/chk.py)."""
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from chk_rvab45 import minima, h_exact
from fractions import Fraction as F
for N in (4,5,6,7,8):
    V=tuple(range(1,N)); lam=minima(V); h,_=h_exact(V)
    print("N",N,"lambda",[str(x) for x in lam],"h",h)
    for r in range(1,N-1):
        s=sum(lam[:r]); need=F(2*r,N*(N-r)); bound=F(1,N-r)-s/2
        print(f"  r={r} sum={s} need>={need} ok={s>=need} slack={s-need}  ineq h>=1/(N-r)-sum/2: {bound} ok={h>=bound}")
