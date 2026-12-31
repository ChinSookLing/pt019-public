from fractions import Fraction as Fr
from math import gcd,lcm
def nd(x): x=x%1; return min(x,1-x)
# 7.3
V=[3,15,184,188,196,200,208,212,1638]; T=Fr(8,9)+Fr(1,5)
print("7.3 T",T%1,[int((v*T%1)*45) for v in V],min(nd(v*T) for v in V))
# 7.1 G=34
G=34;C=[3]+[G*i for i in (3,7,8,10,11,13,14)];t=Fr(117*G,17);B=9*t;x=Fr(1,9)+Fr(2,G)
print("7.1",min(nd(v*x) for v in C+[B]), B.denominator)
# 8.3
m=6561;N=6562;D=2187;q1=13**3;q2=47**2;R=q1*q2
print("8.3 k",pow(D,-1,R)==4478145, Fr(1,611)+2162*Fr(1479,R)==Fr(68203,103259))
cnt=len([b for b in range(1,(3*R)//N+1) if b*N<3*R and b%3]) ;print("cand nonmult3",cnt, len([b for b in range(1,3*R) if b*N<3*R]))
u=[a for a in range(1,q1) if a%q1 and a%13];w=[a for a in range(1,q2) if a%47];print(len(u),len(w))
def crt(r):
  M=3*R;x=0
  for (a,n) in r:
    Mi=M//n;x+=a*Mi*pow(Mi,-1,n)
  return x%M
ys=[crt([(1,3),(u[i%2028],q1),(w[i],q2)]) for i in range(2162)]
print("y0",ys[0], len(set(ys)))
mn=min(nd(Fr(y*(R+3),3*R)) for y in ys); print("min",mn, mn==Fr(2395,14559519), mn>Fr(1,m))
print("total",(Fr(1,m)+Fr(4478145,R))%1)
