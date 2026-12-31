from fractions import Fraction as F
from math import gcd
def d(x): x=x-int(x); return min(x,1-x)
def ok(V,N,t): return all(d(v*t)>=F(1,N) for v in V)
for V,N,t in [((1,2,3,5,6,7,8),8,F(9,40)),((1,2,5,6,12),6,F(3,10))]:
    print(V,ok(V,N,t))
    # local check: c/N + x, x grid fine within |x|<=1/(2*maxV0) 
    V0=[v for v in V if v%N==0]; m=max(V0)
    bad=True
    for c in range(1,N):
        if gcd(c,N)!=1: continue
        K=20000
        for k in range(-K,K+1):
            x=F(k,K)*F(1,2*m)
            if ok(V,N,F(c,N)+x): bad=False;print(' local sol',c,x);break
        if not bad:break
    print(' local all fail:',bad)
