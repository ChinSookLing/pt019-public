from fractions import Fraction as F
from math import ceil, floor
def safe(V,t,N): return all(N*min((v*t)%1,1-(v*t)%1)>=1 for v in V)
def earliest(V,N,hi):
    c=[F(0)]
    for v in V:
        k=0
        while True:
            x=F(N*k+1,N*v)
            if x>hi: break
            c.append(x); k+=1
    for x in sorted(set(c)):
        if safe(V,x,N): return x
# §1
for N in range(6,11):
    m=N*N; K=N*(N-2)*m
    V=list(range(1,N-4))+[N-1,K+1,K+2,K+N]
    s=F(N+1,N*(N-1)); b=F(ceil(K*s),K)
    e=earliest(V,N,b)
    print('§1 N',N,'b safe',safe(V,b,N),'b<1/2',b<F(1,2),'earliest<=b',e is not None and e<=b,'earliest>=s',e is not None and e>=s,'win',(K+1)*(b-s)<=N)
# §2
ok=0;tot=0
for K in range(1000,1100,5):
    V=[1,K-6,K-3,K]; ts=F(ceil(F(7*K,30)-F(1,5))+F(1,5),K)
    e=earliest(V,5,ts); tot+=1; ok+= (e==ts)
print('§2 t* earliest',ok,'/',tot)
