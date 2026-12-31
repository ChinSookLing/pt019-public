from fractions import Fraction as Fr
def mn(V,t):
  D=t.denominator;a=t.numerator;b=D
  for v in V: r=(a*v)%D;b=min(b,r,D-r)
  return Fr(b,D)
V=list(range(1,12))+[13,24]; print('N14 1/14',mn(V,Fr(1,14)), [mn([v],Fr(1,14)) for v in (1,13)])
print('N14 exits', mn(V,Fr(9,112)), [v for v in V if mn([v],Fr(9,112))<Fr(1,14)], mn(V,Fr(29,336)), [v for v in V if mn([v],Fr(29,336))<Fr(1,14)])
V=list(range(1,10))+[22,24]; print('N12 2/23', mn(V,Fr(2,23)), [v for v in V if mn([v],Fr(2,23))==Fr(2,23)])
W=[v for v in V if v!=22]; print('N12 u=1/11 keep>=1/11', mn(W,Fr(1,11))>=Fr(1,11), 'left 23/264', mn(V,Fr(23,264)))
# 5.1 family b=12 N=14
for b in (12,18,24):
  N=b+2;m=N-1;V=[v for v in range(1,m+1) if v!=b]+[2*b]; print('fam N',N,'1/N',mn(V,Fr(1,N)),'u=1/m left',mn(V,Fr(1,m)-Fr(1,N*m)))
