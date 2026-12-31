from fractions import Fraction as F
from math import gcd
def fd(x): x%=1; return min(x,1-x)
N=7; V=(2,6,8,10,13,14)
t=F(3,11); print('§7 3/11 residues', [ (v*3)%11 for v in V], 'safe', all(fd(v*t)>=F(1,N) for v in V))
c=sorted({F(N*k+1,N*v) for v in V for k in range(v)}|{F(N*k-1,N*v) for v in V for k in range(1,v+1)})
safe=[x for x in c if 0<x<=F(1,2) and all(fd(v*x)>=F(1,N) for v in V)]
print('§7 safe left-end candidates in (0,1/2]', safe[:6])
def strict(v,k,x): return abs(v*x-k)<F(1,N)
def covers(I,arcs):
    lo,hi=I
    pts=sorted({lo,hi}|{F(N*k+s,N*v) for v,k in arcs for s in (-1,1) if lo<=F(N*k+s,N*v)<=hi})
    test=pts+[(a+b)/2 for a,b in zip(pts,pts[1:])]
    return all(any(strict(v,k,x) for v,k in arcs) for x in test)
rows=[((F(1,14),F(6,49)),[(13,1),(10,1),(8,1)]),((F(5,14),F(13,35)),[(14,5),(8,3)]),((F(29,42),F(34,49)),[(10,7)]),
      ((F(43,56),F(27,35)),[(13,10)]),((F(43,70),F(13,21)),[(8,5)]),((F(3,14),F(3,14)),[(14,3)])]
for I,arcs in rows: print('§7 row',I,'covered',covers(I,arcs))
lo,hi=F(1,4)+F(1,N*8),F(2,7)-F(1,N*14); print('§7 gap (13)',lo,hi, '3/11 in', lo<=t<=hi)
print('§7 any w=7r+4h in V', [w for w in V if any(w==7*r+4*h for r in range(1,3) for h in range(1,4))])
# (1) N=90 M=2
N=90;M=2; print('(1) N=90 M=2 max h', (N*(M*(N-1)-N))//(2*M*(N-1)))
