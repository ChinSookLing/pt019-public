from fractions import Fraction as F
from math import gcd
def nd(x): x%=1; return min(x,1-x)
def lcm(a,b): return a*b//gcd(a,b)
for N in (6,12,18,24):
    H=1
    for i in range(1,4*N+1): H=lcm(H,i)
    P=H
    while P%2==0: P//=2
    r=2+P if P%4==1 else 2+3*P
    Y=(2*N//3)*H+1; X=(N+1)*N*H+(2*N//3)*H+r
    V=[1,H,2*H]+[(j+2)*N*H+1 for j in range(1,N-5)]+[Y,X]
    assert len(V)==N-1 and len(set(V))==N-1
    ok=lambda t: all(N*nd(v*t)>=1 for v in V)
    d=F(1,N*H)
    blk=lambda t:[v for v in V if N*nd(v*t)<1]
    # pairwise gcd>1 structure: no g>=2 divides 3+ rows
    hi=[v for v in V if v not in (1,H,2*H)]
    pair=max(sum(1 for v in V if gcd(v,w)>1) for w in hi) if hi else 0
    print(N,'t=1/3+d blocked by Y?',blk(F(1,3)+d)==[Y],' t=2/3+d blocked by X?',blk(F(2,3)+d)==[X],' t=4/5+d ok',ok(F(4,5)+d),' Y%3,X%3',Y%3,X%3,' Y%5,X%5',Y%5,X%5,' max rows sharing factor w/ a high row',pair)
