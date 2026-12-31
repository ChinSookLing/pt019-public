from math import gcd
from fractions import Fraction as F
def dD(y,D): y%=D; return min(y,D-y)
def Zs(V,D,a,s):
    G=[j for j in range(D) if gcd(j,D)==1]; n=len(G)
    R=[];seen=set()
    for v in V:
        k=min(v%D,(-v)%D)
        if k not in seen: seen.add(k);R.append(v)
    X={j:sum(1 for v in R if dD(v*j,D)<a) for j in G}
    T=sum(X.values())
    return n,T,sum((X[j]-1)*(X[s*j%D]-1) for j in G), sum(1 for j in G if X[j]==0)
print("N5",Zs([1,2,3,8],32,7,7))
K=[11,19,26,29,37,68,108,112,120]
print("K a5",Zs(K,44,5,7),"a7",Zs(K,44,7,7))
print("K272",Zs(K,272,28,1))
print("t=1/44 res",[min(v%44,(-v)%44) for v in K])
print(min(F(dD(v,44),44) for v in K), "vs 7/44")
