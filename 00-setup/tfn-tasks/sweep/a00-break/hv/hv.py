from fractions import Fraction as Fr
from math import gcd
def fold(v,t): x=(v*t)%1; return min(x,1-x)
def mm(V,t): return min(fold(v,t) for v in V)
def M(V,Dmax):
    best=Fr(0);arg=None
    for D in range(1,Dmax+1):
        for a in range(1,D//2+1):
            if gcd(a,D)!=1: continue
            m=mm(V,Fr(a,D))
            if m>best: best,arg=m,Fr(a,D)
    return best,arg
V=[1,4,6,7,8,9,10,11,12,17,23]; N=12
print('7.1 rows',len(V),'odd',sum(v%2 for v in V), all(any(v%q==0 for v in V) for q in range(2,13)))
print('19/40',mm(V,Fr(19,40)),'10/19',mm(V,Fr(10,19)),'11/21',mm(V,Fr(11,21)),'13/28',mm(V,Fr(13,28)))
V2=[x for x in range(1,12) if x!=2]+[15]; print('variant 17/36',mm(V2,Fr(17,36)))
# §7.2 family
for m in range(2,9):
    N=8*m; V=[x for x in range(2,2*N+1,2) if not (8*m+4<=x<=12*m+4 and (x-8*m-4)%4==0)]+list(range(1,2*m,2))
    s=8*m+4; r=4*m+1; t=Fr(r,s)
    print('m',m,'rows',len(V)==N-1,'gcd1',gcd(*V)==1,'min fold > 1/N',mm(V,t)>Fr(1,N), 'blocked small',all(any(v%q==0 for v in V) for q in range(2,N+1)))
# random test of (10): N<=14, B<=2N, o<=N/8 -> strict safe time exists unless evens
import random; random.seed(1); bad=0;tests=0
for N in range(8,17):
    for _ in range(60):
        o=random.randint(1,N//8); odds=random.sample(range(1,2*N,2),o); evens=random.sample(range(2,2*N+1,2),N-1-o)
        V=odds+evens; b,a=M(V,6*N); tests+=1
        if not b>Fr(1,N): bad+=1; print('FAIL',N,sorted(V),b)
print('random (10) tests',tests,'fails',bad)
