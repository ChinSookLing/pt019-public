from fractions import Fraction as F
from math import floor
def safe(V,t,N): return all(N*min((v*t)%1,1-(v*t)%1)>=1 for v in V)
V=[1,840,654998400,46623860000,72017630000,8629073000000,611348400000000];N=8
D=4890787200000000;t=F(612076196658169,D);b=F(612076196664617,D);s=F(655778161,5239987200)
print('t safe',safe(V,t,N),'b safe',safe(V,b,N),[612076196658169*v%D for v in V])
# exact earliest on [s,t): candidate left endpoints
c=[]
for v in V:
    k0=floor(v*s-F(1,N)); 
    k=max(0,k0)
    while True:
        x=F(N*k+1,N*v)
        if x>=t: break
        if x>=s: c.append(x)
        k+=1
print('candidates',len(c),'any earlier safe',any(safe(V,x,N) for x in c))
# prefix pre-s claim: earliest overall <=s none? check [1/8... ] skip; check s chain values
print('s', s, float(s))
# §5 family
for N in [6,7,8]:
    m=N*N;K=N*(N-2)*m
    W=list(range(1,N-4))+[N-1,K+1,K+2,K+N]
    assert len(W)==N-1
    print('§5 N',N,'t=1/(N-2) safe',safe(W,F(1,N-2),N),'ineq',F(1,N*(K+N))+F(N,K+1)<F(N+1,K)<F(2,N*(N-1)),
          'prefix-before-last earliest 1/N safe', safe(W[:-1],F(1,N),N), 'last at 1/N integer phase', (W[-1]*F(1,N))%1==0)
v=654998400; x=F(841,6720)*v; print('phase int',x.denominator==1, 'exit==s', (x+F(1,8))/v==s)
