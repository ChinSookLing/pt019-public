from fractions import Fraction as F
from math import lcm
def d(x): x%=1; return min(x,1-x)
def mn(V,t): return min(d(v*t) for v in V)
# §1 safe set exact: check safe at 1/8,3/8 and no strict time (min<1/8 on fine rational grid near)
V=[1,4,5,6,7,11,13]
print("1:",mn(V,F(1,8)),mn(V,F(3,8)))
# §5 N=12
N=12;T=27720;m=6;U=2*T;A=T-1
J=[j for j in range(1,m)]+[m+1];K=[j for j in range(m) if j not in (1,m-2)]
V5=[j*U for j in J]+[A+j*U for j in K]+[2*A]; t=F(2*(N-1),N*(2*T-1))
print("5:",len(V5),mn(V5,t)-F(1,N), all(mn(V5,F(k,N*T))<F(1,N) for k in range(1,N)))
V6=[T,T+1,2*T+2,5*T-1,5*T+1,6*T,7*T,8*T,9*T,10*T,11*T+1]
print("7:",mn(V6,F(6005,478998144))-F(1,12))
V9=[72,144,216,288,360,432,494,577]; print("8.1:",mn(V9,F(5,648)))
