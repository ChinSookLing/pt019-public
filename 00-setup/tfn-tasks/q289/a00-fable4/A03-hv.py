from fractions import Fraction as F
from math import lcm
from functools import reduce
def d(x): x%=1; return min(x,1-x)
def mn(V,t): return min(d(v*t) for v in V)
H=100;A=8*H;B=4*H*(8*H+1);V=[1,A,A+1,A+2,B,B+2]
ok=sum(1 for k in (1,3) for x in range(4) for y in range(4) if mn(V,F(k,4)+F(k*x,4*A)+F(k*y,4*B))>=F(1,7))
print("2: successes among 32 =",ok,"; boxed margin",mn(V,F(1,4)+F(1,4*A)+F(1,8*B))-F(1,7))
for m in (6,8):
    N=2*m; D=reduce(lcm,range(1,2*N+1))
    V=[j*D for j in range(m,2*m)]+[j*D-1 for j in range(1,m-1)]+[2*D-2]
    t=F(2*(N-1),N*(2*D-1)); small=[F(k,Q) for Q in range(2,2*N+1) for k in range(1,Q) if F(k,Q).denominator==Q]
    print("5.4 N=",N,len(V),"margin",mn(V,t)-F(1,N)==F(N-1,N*(2*D-1)),"small grid safe:",sum(mn(V,s)>=F(1,N) for s in small))
b=[1,2,3,4,5,6,7];a=[1,0,1,1,2,0,2];c=[0,1,1,1,0,2,2]
V=[b[i]+5*a[i]+5000*a[i]+5000000*c[i] for i in range(7)]
print("7:",mn(V,F(1,25000)+F(1,25000000))-F(1,8))
