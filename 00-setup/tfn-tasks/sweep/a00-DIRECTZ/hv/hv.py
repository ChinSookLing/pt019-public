from fractions import Fraction as F
from math import gcd, ceil
def fd(x): x%=1; return min(x,1-x)
# §5 direct witness
for N in (6,10,90):
    B=N*(N-1); t=F(B+1,N*B); V=list(range(1,N-1))+[B]
    print('§5 N',N,'t',t,'safe',all(fd(v*t)>=F(1,N) for v in V), 'min fold*N', min(fd(v*t) for v in V)*N)
print('§5 N=90 t==8011/720900', F(8010*90+1,90*8010)==F(8011,720900))
# §5 claim: V=(1..N-2,B) satisfies (4) for every admissible integer p,M,s ; check N=6..14
for N in range(6,15):
    B=N*(N-1); V=list(range(1,N-1))+[B]; worst=None
    for p in range(2,N//2+1):
        # max admissible M: min v with p | j v for some 1<=j<p
        Mmax=min(v for v in V if any((j*v)%p==0 for j in range(1,p)))
        for M in range(1,Mmax+1):
            for s in range(p+1,N*M):
                Fs=sum(1 for v in V if N*M*gcd(p,v)<s*v+p*M)
                D=N*(p-1)+p
                if not 2*p*s*Fs>(s-p)*D: worst=(p,M,s,Fs)
    print('§5 (4) satisfied for all admissible ints N',N, worst is None, worst or '')
# §1.2 three-row example
N=90; a=44;b=1
print('§5.1 walk', [2, (( (N*44+1)*2-1)//(N*1-1)) if False else None])
A1=N*44-1;B1=N*0+1; h1=(B1*2-1)//A1
