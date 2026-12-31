from fractions import Fraction as F
import math
def d(x): f=x-math.floor(x); return min(f,1-f)
bad=[]
for k in range(1,201):
    V=(1,2*k,3*k,4*k,5*k,7*k,8*k)
    s=F(6*(k//2)+1,6*k)
    m=min(d(v*s) for v in V)
    if m<F(1,6) or math.gcd(*V)!=1: bad.append((k,m))
    # shared-turn: no m with 5m≡k (mod 8k)... check 8k^2 ∤ 12k^2
    assert (12*k*k)%(8*k*k)!=0
print('Neon family k=1..200: s_k min fold >=1/6 failures',bad)
