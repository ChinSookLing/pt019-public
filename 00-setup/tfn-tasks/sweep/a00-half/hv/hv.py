from fractions import Fraction as Fr
from math import gcd
import numpy as np
def fold(v,t): x=(v*t)%1; return min(x,1-x)
def mm(V,t): return min(fold(v,t) for v in V)
def M(V,Dm):
    b=Fr(0)
    for D in range(2,Dm+1):
        for a in range(1,D//2+1):
            if gcd(a,D)==1: b=max(b,mm(V,Fr(a,D)))
    return b
# §1 families
for N in (5,7,9,11):
    m=(N-1)//2; V1=list(range(1,N)); V2=list(range(2,N+1)); ev=list(range(2,2*m+1,2))
    subs=[Fr(j,N+1) for j in range(1,N+1) if gcd(j,m+1)==1]
    ok_sub=all(mm(ev,x)>=Fr(1,m+1) for x in subs)
    fail1=all(mm(V1,x)<Fr(1,N) for x in subs); fail2=all(mm(V2,x)<Fr(1,N) for x in subs)
    print('N',N,'sub times ok',ok_sub,'all fail V1',fail1,'V2',fail2,'M(V1)',M(V1,6*N),'V2 at 1/(N+2)',mm(V2,Fr(1,N+2)))
# §4.1 N=10 v=24
N=10;v=24; print('N10 v24 marks',[s for s in range(2,N) if v%s==0 and (v//s)*(N-s)<2*N])
# §4.2 r=1009
r=1009;N=21*r;phi=lambda n: sum(1 for k in range(1,n+1) if gcd(k,n)==1)
print('r=1009 phi(10r)',phi(10*r),'>2sqrtN',phi(10*r)>2*N**0.5,'marks',[(s,180*r//s) for s in (18*r,20*r) if (180*r)%s==0 and (180*r//s)*(N-s)<2*N], 'mod8',180*r%8)
# §6.1 witness, exact via int64
N=2**26; s=32212262; D=32*N*s; a=32*N-17; thr=32*s
assert D< 2**63
E=[]; i=0
while N//4**i>=2:
    hi=N//4**i; lo=N//(2*4**i); E.append(np.arange(lo+1+((lo+1)%2),hi+1,2,dtype=np.int64)) if hi>lo else None; i+=1
Ev=np.concatenate(E); h=11184809
odd=np.concatenate([np.arange(1,N+1,2,dtype=np.int64),np.arange(N+1,N+1+2*h,2,dtype=np.int64)])
print('#E',len(Ev),'o',len(odd),'rows',len(Ev)+len(odd)+1)
ok=True
for arr in (Ev,odd):
    for c in np.array_split(arr,64):
        r_=( (32*N)*(c % s) - 17*c ) % D
        f=np.minimum(r_,D-r_)
        if not (f>thr).all(): ok=False
# fast row B: Bx ≡ x
print('x fold > 1/N', min(a,D-a)>thr)
print('all low rows strict', ok, 'x=',Fr(a,D))
