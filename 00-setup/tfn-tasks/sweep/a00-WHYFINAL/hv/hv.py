from fractions import Fraction as Fr
from math import gcd
def ok(N,V,t):
    return all(N*min((t*v)%1,1-(t*v)%1)>=1 for v in V)
def lcm(a,b): return a*b//gcd(a,b)
for N in (6,12,18):
    H=1
    for i in range(1,4*N+1): H=lcm(H,i)
    P=H
    while P%2==0: P//=2
    r=2+P if P%4==1 else 2+3*P
    assert r%4==3 and r%3==2 and gcd(r,H)==1 and gcd(r-1,H)==2
    V=[1,H,2*H]+[(j+2)*N*H+1 for j in range(1,N-4)]+[(N+1)*N*H+(N//2)*H+r]
    assert len(V)==N-1
    t=Fr(1,3)+Fr(1,N*H)
    print(N,'rows',len(V),'t=1/3+1/(NH) ok:',ok(N,V,t),' t=1/2+1/(NH) ok:',ok(N,V,Fr(1,2)+Fr(1,N*H)))
    if N==6: print(' V=',V,' t=',t)
