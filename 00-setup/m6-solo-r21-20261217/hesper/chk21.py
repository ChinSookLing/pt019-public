from fractions import Fraction as F
from math import floor, ceil
def safe(V,t,N): return all(N*min((v*t)%1,1-(v*t)%1)>=1 for v in V)
def earliest(V,N,upto):
    # earliest safe t>0: must be a left endpoint (m+1/N)/v of some row
    c=set()
    for v in V:
        for m in range(0, floor(upto*v)+1):
            t=F(N*m+1,N*v)
            if 0<t<=upto: c.add(t)
    for t in sorted(c):
        if safe(V,t,N): return t
def run(V,claim):
    N=len(V)+1; e=earliest(V,N,F(claim)); print(V,'claim',claim,'safe',safe(V,F(claim),N),'earliest',e,'match',e==F(claim))
run([1,59992,59996,59999,60000],F(68575,359994))
run([5,17,20,24],F(6,85))
for V,t in [([8,23,34,98],F(11,170)),([6,24,28,106,193],F(31,636)),([4,19,44,53,71,106],F(8,133)),([7,36,61,89,105,143,165],F(11,280))]: run(V,t)
for m in [1,2,10]: run([1,3,4,5,30*m],F(13,30)+F(1,180*m))
K=4200
z=ceil((K-43)*F(44,301)+F(1,7)); s=(z+F(43,7))/K; t=s+F(1,7*K*K)
run([1,K-43,K-10,K-5,K,K*K],t)
# §4 formula general N
for N in [5,6,7,8]:
    m=N//2+1;p=N-m;D=p*(N-2);K=N*((D+2*N*N)//N+1)
    V=list(range(1,p))+[K-j*(N-2) for j in range(p+1)]+([K-1] if N%2==0 else [])
    a=K-D;b=K-(1 if N%2==0 else 0);E=b-a;h=F(E-1,N);t0=F(E+1,N*E)
    z=ceil(a*t0+F(1,N));ts=(z+h+F(1,N))/b
    assert len(V)==N-1,(N,V)
    e=earliest(V,N,ts); print('§4 N',N,'K',K,'t*',ts,'earliest',e==ts, 'h int',h.denominator==1)
# §1.1 H_{N,r}
