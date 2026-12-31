from fractions import Fraction as Fr
def mn(V,t):
  D=t.denominator;a=t.numerator;b=D
  for v in V: r=(a*v)%D;b=min(b,r,D-r)
  return Fr(b,D)
V=[2,3,5,7,8,9,10,11,12,21,24]; print('7.1 X12 1/13 keep min', mn([v for v in V if v!=12],Fr(1,13)), '1/14',mn(V,Fr(1,14)))
print('7.1 cycle time', Fr(1,24)+Fr(1,168)+Fr(2,105))
print('7.2', mn([8,35,40,45],Fr(5,12)), 35*Fr(9,140))
for n in (2,5,32):
  N=12*n;L=16*n+1;R=6*n+1
  V=list(range(1,4*n))+list(range(R,12*n+1))+list(range(12*n+4,16*n+1,2))+[L]
  T=Fr(1,2*R)-Fr(1,L); from math import lcm
  print('§6 n',n,len(V)==N-1,mn(V,Fr(4,16*n+3)),Fr(2,16*n+3),(lcm(L,R)*T)%1)
V=[1,3,4,8,10,11,14,18,21,22,24]; print('§8', mn(V,Fr(2,13)))
