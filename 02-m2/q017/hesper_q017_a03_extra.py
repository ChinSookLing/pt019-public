# Hesper A03 extra TEST: all primitive (s,p), s<62, s<p<=s+200, 3s+p>=45: dimL=3 + same key + strict LR2-SQ; and full s+p>=19 margin>0 for p<=400.
import math,sys; sys.path.insert(0,'.')
import verify_q017_a01 as V
from fractions import Fraction
th=(Fraction(1,4),Fraction(1,4)); rho=Fraction(1,36)
n=bad=0
for s in range(1,62):
  for p in range(s+1,s+201):
    if math.gcd(s,p)!=1 or s+p<19: continue
    u=tuple(a*s+b*p for a,b in V.A_ROWS)
    t=V.lr2_sq_readout(s,p,th,rho); mm,_=V.witness_margin(u,t)
    if mm<=0: bad+=1
    if 3*s+p>=45 and (s*7+p)%5==0:
      d,B=V.rref_rank_and_basis(V.lift_L_unique(u))
      if d!=3 or V.plucker_key_3of5(B)!=V.EXP_KEY: bad+=1
      n+=1
print("dimL samples",n,"bad",bad)
