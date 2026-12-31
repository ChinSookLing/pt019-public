from fractions import Fraction as Fr
from math import lcm, ceil, log2
def nd(x): x=x%1; return min(x,1-x)
for N in (14,16,20):
  m=N-1; P=N*m; b=2+ceil(log2(N)); H=b*(P-1); L=N//12
  S=1
  for i in range(1,2*N+1): S=lcm(S,i)
  T=S*((2*H+L)//S+1)
  cs=list(range(3,m))+[m+1]
  C=[2*c*T+(1 if c in (5,6) else 0) for c in cs]
  v=(8*m-1)*T+1; j=m*T+1; V=C+[v,j]
  assert len(set(V))==N-1
  u=Fr(1,2*m*T)
  ok_u=min(nd(c*u) for c in C)>=Fr(1,m)
  a=round(v*u); tm=(a-Fr(1,N))/v; tp=(a+Fr(1,N))/v
  bl=lambda t:[w for w in V if nd(w*t)<Fr(1,N)]
  x=Fr(m-2,2*m*T); mn=min(nd(w*x) for w in V)
  print(N,'Cmin@u>=1/m',ok_u,'a',a,'|ju-1/2|',abs((j*u)%1-Fr(1,2)),'exitL',[w//T for w in bl(tm)],'exitR',[w//T for w in bl(tp)],'x min',mn,mn==Fr(1,m))
# III N=12
N=12;m=11;P=N*m;T=12*P
V=[1,1+T,T+T*T,T*T]+[T**3*i for i in range(1,N-4)]
u=Fr(1,2*T)+Fr(1,4*T*T)+Fr(1,m*T**3)
f=lambda t:min(nd(w*t) for w in V)
print('III', len(V), f(u)<Fr(1,N), f(u+Fr(1,2))<Fr(1,N), f(u+Fr(1,2)+Fr(1,2*T)), f(u+Fr(1,2)+Fr(1,2*T))>Fr(1,N))
