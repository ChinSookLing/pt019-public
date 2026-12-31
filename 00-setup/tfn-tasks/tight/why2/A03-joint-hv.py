from fractions import Fraction as F
from math import gcd, comb, lcm
def d(x): x%=1; return min(x,1-x)
V=[1,2,4,7]
print("19:",[(a,min(d(v*F(a,19)) for v in V)) for a in range(1,19) if min(d(v*F(a,19)) for v in V)>=F(5,19)])
# §3 CE N=5,B=20
N=5;B=4*N;A=N*lcm(*range(1,B+1));V=[1]+[j*A for j in range(1,N-2)]+[N*A]
t=F(1,N-1)+F(1,(N-1)*A); print("§3 F(t*)",min(d(v*t) for v in V))
bad=0
for q in range(2,B+1):
  for a in range(q):
    for p in V:
      for sg in (1,-1):
        tt=F(a,q)+sg*F(1,N*p)
        if min(d(v*tt) for v in V)>=F(1,N): bad+=1
print("§3 table/shift safe count",bad)
# delta3 check
for N in (5,9,20):
  dd=N-1;w=F(2,N);c=[1,-1,F(5,6),-F(1,2)]
  print(N,sum(c[j]*comb(dd,j)*w**j for j in range(4))==F((N-2)**2,N**3))
# §6.1 limit moments
pts={0:F(1,9),1:F(2,5),3:F(4,9),6:F(2,45)}
print("mass",sum(pts.values()),[sum(m*comb(x,j) for x,m in pts.items())==F(2**j,__import__('math').factorial(j)) for j in range(6)])
# §2.5 power family N=4 measure (1-1/2)^3=1/8 : sample exact via grid
N=4;V=[1,4,16];D=4**6
cnt=sum(1 for a in range(D) if min(d(v*F(a,D)) for v in V)>=F(1,4))
print("pow N=4 approx",F(cnt,D),"vs",F(1,8))
