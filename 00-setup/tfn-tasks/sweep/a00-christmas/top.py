"""Finite example for the odd tail bound. Direct residues are calculated via congruences."""
from math import gcd
from params import par
n=10**6
K=par(n,0)[-1]
T=n-2*K-1
b=4*K-1+(T-(4*K-1))%(2*K)
x=b+1
assert x%2==0 and 2*x<=n and n>=12*K+10
# V=[1,b] plus 2d with b<d<=n, d!=b+2; size n-1.
def in_v(v):
    return 1<=v<=b or (v%2==0 and b<v//2<=n and v//2!=x+1)
assert in_v(4*(x+1)) and not in_v(x)
y=next(v for v in range(n+T-b-2*K+1,n+T-b+1) if v%2 and gcd(v,x)==1)
q=x+y
a=pow(x,-1,q)
assert 2*T+1<q<2*n and q+x>2*n and q+y>2*n
assert not any(in_v(u) for u in (x,y,q)) and (a*x)%q==1
assert sum(in_v(u) for u in range(2*T+2,2*n+1,1) if u%2)==0
# folded residue 2 is attained iff one of +/-2x is present modulo q
assert any(in_v(v) for j in (-1,1) for v in ((j*2*x)%q,(j*2*x)%q+q))
print("n K T b",n,K,T,b,"x y",x,y,"time",a,q,"min",2,q)
