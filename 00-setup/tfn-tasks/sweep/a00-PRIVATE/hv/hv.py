from fractions import Fraction as F
from math import gcd, lcm, floor
from functools import reduce
def fd(x): x=x%1; return min(x,1-x)
# §5 isolated point N=16
N=16;Q=2*N;d=(N-4)//2;L=reduce(lcm,range(1,N+1))
V=[k*Q-2 for k in range(1,d+1)]+[k*Q+2 for k in range(1,d+1)]+[3,5,L]
m=N-1
print('iso N=16 rows',len(V),'==m',len(V)==m,'distinct',len(set(V))==len(V),'gcd',reduce(gcd,V))
print(' at 1/Q min',min(fd(v*F(1,Q)) for v in V),'theta',F(1,N),' at 3/Q min',min(fd(v*F(3,Q)) for v in V),'beta',F(1,m))
print(' every q<=N divides a row', all(any(v%q==0 for v in V) for q in range(2,N+1)))
# isolated: check slightly off 1/Q fails theta
eps=F(1,10**9); print(' 1/Q±eps safe?',[min(fd(v*(F(1,Q)+s)) for v in V)>=F(1,N) for s in (eps,-eps)])
# §5 positive-length Q=11
Q=11;N=(Q+1)//2;d=(N-2)//2;m=N-1;base=reduce(lcm,range(1,N+1))
L=next(base*k for k in range(1,1000) if (base*k)%Q==2 and base*k>d*Q+2)
V=[k*Q-2 for k in range(1,d+1)]+[k*Q+2 for k in range(1,d+1)]+[L]
print('pos Q=11 N',N,'rows',len(V),'==m',len(V)==m,'gcd',reduce(gcd,V),'at 1/Q',sorted(set(fd(v*F(1,Q)) for v in V)),'theta,beta',F(1,N),F(1,m),' at 2/Q min',min(fd(v*F(2,Q)) for v in V))
# §3 hand example: N=6 C=(1,3,4,5) b=9: u=2/15 passes D=(3,4,9) at beta, x=1/6 passes all at theta, same turns for 3,4,5,9
D=[3,4,5,9]; u=F(2,15); x=F(1,6)
print('§3 u beta', [fd(v*u)>=F(1,5) for v in D], 'x theta all',[fd(v*x)>=F(1,6) for v in [1,3,4,5,9]], 'same turns',[floor(v*u)==floor(v*x) for v in D])
