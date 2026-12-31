from fractions import Fraction as F
from math import lcm, gcd
from functools import reduce
def fd(x): x%=1; return min(x,1-x)
# §9 N=9 drop example
N=9; A0=[5,6,7,8,9]
K=[11,14]
for t,d in [(F(1,18),1),(F(46,99),2),(F(19,63),3),(F(19,81),4)]:
    safe=all(fd(v*t)>=F(1,N) for v in A0+K); P=[x for x in range(1,N+1) if fd(x*t)<F(1,N)]
    print('§9 t',t,'safe for A0+K',safe,'P',P)
for t in (F(1,18),F(55,117)):
    print('§9 +13 t',t,'safe',all(fd(v*t)>=F(1,N) for v in A0+K+[13]),'P',[x for x in range(1,N+1) if fd(x*t)<F(1,N)])
V=A0+[11,13,14,1,2]; c=sorted({F(N*k+1,N*v) for v in V for k in range(v)})
print('§9 ten rows cover (no safe in (0,1/2])', not [t for t in c if t<=F(1,2) and all(fd(v*t)>=F(1,N) for v in V)])
print('§9 orig 8 at 1/18 min fold', min(fd(v*F(1,18)) for v in A0+[11,13,14]))
# §4 counterexample family N=7
for N in (7,9):
    L0=reduce(lcm,range(1,N+1)); M=N*L0; v=(N+1)*L0+1
    ok=True
    for d in range(N//2+1,N):
        y=F((N+1)*L0,d*v)
        Ls=[x for x in range(-(-N//2),N) if abs(x*y-1)<F(1,N)]
        ok&= F(1,N)<y<F(2,N) and (v*y).denominator==1 and fd(M*y)>F(1,N) and Ls==[d]
    print('§4 family N',N,'all d ok',ok)
# §7 walk N=6 k=3 heights
N=6;k=3
seq=[('O',0),('A',k),('B',k),('C',k),('A',k+1)]
edges=[(seq[t],seq[t+1]) for t in range(4)]
# greedy decreasing walk as in text: min over entering edges
h=2*(k+1); row='A'; path=[h]
while h>0 and len(path)<60:
    best=None
    for (i,ki),(j,lj) in edges:
        if j==row:
            A_=N*lj-1;B_=N*ki+1; z=(B_*h-1)//A_
            if best is None or z<best[0]: best=(z,i)
    h,row=best; path.append(h)
    if row=='O': break
print('§7 N=6 k=3 one greedy back-walk', path)
