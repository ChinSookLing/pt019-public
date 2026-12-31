from fractions import Fraction as Fr
from math import gcd, lcm
from functools import reduce
def fold(v,t): x=(v*t)%1; return min(x,1-x)
def mm(V,t): return min(fold(v,t) for v in V)
def phi(n): return sum(1 for k in range(1,n+1) if gcd(k,n)==1)
# §3.2 boundary: N=25,e=84
N=25;e=84
nar=[q for q in range(N+1,2*N) if e%q==0 and 0<2*(e//q)*N-e<4*N]
wid=[q for q in range(N+1,2*N) if q%2==0 and e%q==0 and 0<(e//q)*(2*N-q)<2*N]
print('N=25 e=84 narrow',nar,'wide',wid)
N=24;e=96;q=32;m=e//q;a=Fr(2-Fr(q,N),2); print('N=24 e=96 q=32 m*a=',m*a)
# §8 table
for N in (48,96,192,768):
    m=N//48; elig=[q for q in range(N+2,2*N,2) if phi(q)>12*m]
    H=elig[:3*m]; odds=list(range(1,4*m,2)); ev=[x for x in range(2,2*N,2) if x not in H]
    L=reduce(lcm,range(1,2*N+1)); fast=[k*L for k in range(1,m+1)]
    V=ev+odds+fast; q=H[0]
    js=[j for j in range(1,q) if gcd(j,q)==1 and all((j*v)%q not in (1,q-1) for v in odds)]
    j=js[0]; t=Fr(j,q)+Fr(1,2*m*L)
    ok = len(V)==N-1 and mm(V,t)>Fr(1,N)
    print(N,'elig',len(elig),'q',q,'j',j,'rows',len(V),'strict',ok,'den digits',len(str(t.denominator)))
# §7 J=0 equality structure example: N=10, replace q=12,16 (even, 10<q<20) by e=m q with 0<m(2N-q)<2N
N=10; V=[x for x in range(2,2*N-1,2) if x not in (12,16)]+[1*12+0,2*16]
print('J0 example',sorted(V),'checks',[0<m*(2*N-q)<2*N for m,q in ((1,12),(2,16))],'M at 1/2N',mm(V,Fr(1,2*N)))
