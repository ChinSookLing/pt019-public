from fractions import Fraction as F
import math
def fold(v,t):
    x=(v*t)%1; return min(x,1-x)
def mins(V,t): return min(fold(v,t) for v in V)
print("N=9 family")
for k in [0,1,2,7,100]:
    V=(1,230,15,196,36,780,816,924*(155*k+1)); N=9
    t=F(229,372); m=mins(V,t)
    assert math.gcd(*V)==1 and len(set(V))==8
    print(k, m, m>=F(1,N-1), [ (v*229)%372 for v in V])
    # all 12 shifts strong hits
    s=F(1,31); hits=[j for j in range(12) if mins(V,(s+F(j,12))%1)>=F(1,8)]; print(' strong hits j',hits)
print("N=25 family")
for k in [0,1,5,50]:
    V=[721,1321,2286,3006,1925,3483,1330]+[30*h for h in range(6,22)]+[660+3600*k]; N=25
    assert len(V)==24 and len(set(V))==24 and math.gcd(*V)==1
    s=F(1,3600); hits=[j for j in range(30) if mins(V,(s+F(j,30))%1)>=F(1,24)]
    t=F(481,3600); print(k, mins(V,t), mins(V,t)>=F(1,24), 'hits',hits)
