import sys,random,subprocess
sys.path.insert(0,'.')
from fractions import Fraction as F
import read_time as R
random.seed(271227);tot=bad=none=0
for N in [2,3,5,44,110,113,117,118,119,120,140,160]:
  B=max(2*N,(9*N)//4-30)
  for _ in range(40 if N>10 else 200):
    k=random.randint(1,N-1)
    V=[random.choice([-1,1])*random.randint(1,B) for _ in range(k)]
    t=R.answer(N,V); tot+=1
    if t is None: none+=1; print("NONE",N,V); continue
    t=F(t); a,D=t.numerator,t.denominator
    if not(0<t<1) or any(N*min(a*abs(v)%D,(-a*abs(v))%D)<D for v in V): bad+=1;print("BAD",N,V,t)
print("A03 hv160 random tables",tot,"bad",bad,"none",none)
