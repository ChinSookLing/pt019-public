from fractions import Fraction as F
from math import lcm, floor, ceil
from functools import reduce
def d3(vs,t):
    a,d=t.numerator,t.denominator;N=len(vs)+1
    return 0<a<d and all(N*min(a*abs(v)%d,d-a*abs(v)%d)>=d for v in vs)
L7=reduce(lcm,range(1,57)); L8=reduce(lcm,range(1,65))
T7=[L7,2*L7,3*L7+10,4*L7+2,7*L7+2,7*L7+5]; t7=F(1,3)-F(20,7*L7)
T8=[L8,L8+23,2*L8,2*L8+16,4*L8+25,5*L8+17,7*L8+16]; t8=F(1,2)-F(18,8*L8)
print('N7 len',len(T7)+1,'D3',d3(T7,t7)); print('N8 len',len(T8)+1,'D3',d3(T8,t8))
for T,t,N in((T7,t7,7),(T8,t8,8)):
    a,d=t.numerator,t.denominator
    print(N,[ (N*min(a*v%d,d-a*v%d))*F(1,d) for v in T])
    # small denominators d<=8N: any pass?
    ok=[F(a,d) for d in range(2,8*N+1) for a in range(1,d) if d3(T,F(a,d))]
    print(' small-den passes d<=8N:',ok[:5])
