from fractions import Fraction as Fr
from math import lcm, ceil, log2
def nd(x): x=x%1; return min(x,1-x)
def Hk(N,k):
  d=N-1; best=None
  P=1
  while 16*P*P*k*k<=3*d*N*N*(N-k)**2: P+=1
  best=2*P-1
  b0=2*ceil(log2(N))+1
  for b in range(2,b0+1):
    for P in range(2,N*N+1):
      if (2*P*k)**(2*(b-1))>d*b*(N*(N-k))**(2*(b-1)):
        best=min(best,b*(P-1));break
  return best
print("N10 H",[Hk(10,k) for k in range(1,9)])
for N in (10,50,100,500): print(N,Hk(N,1),Hk(N,N//2))
r=(28,30,33,34,38,39,30,30);a=[1]
for x in r: a.append(a[-1]*x)
L=a[8];print("L",L, all(L%q==0 for q in range(1,21)))
w=[1,L]+[L+a[i] for i in range(1,8)];t=Fr(L+1,4*L);print("list1 min",min(nd(v*t) for v in w))
r2=(16,9,5,7,11,13,17,19);a=[1]
for x in r2: a.append(a[-1]*x)
L2=a[8];print("L2",L2,L2==232792560, all(L2%q==0 for q in range(1,21)))
w2=[1,L2]+[L2+2*a[i] for i in range(1,8)];t=Fr(17,32);print("list2 min",min(nd(v*t) for v in w2))
print("lcm 26,36,49",lcm(26,36,49))
