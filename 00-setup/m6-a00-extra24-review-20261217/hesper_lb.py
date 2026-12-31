# A00 §4.2 lower-bound construction, r=3 p=2 (P=8) and p=3 (P=3), N=18
from fractions import Fraction as F
def dist(x): x%=1; return min(x,1-x)
def build(N,p,a):
    P=p**a; Q0=4*N*P+1; s=F(1,Q0)
    targets=[(P,0)]+[(p**(i+1),j*p**i) for i in range(a) for j in range(1,p)]
    V=[]
    for e,j in targets:
        # v ≡ P/e mod P, v mod Q0 nearest to -j*Q0/e
        r=round(F(-j*Q0,e))%Q0
        v=next(v for v in range(1,P*Q0+1) if v%P==(P//e)%P and v%Q0==r)
        V.append(v)
    m=1
    while len(V)<N-1: V.append(2*N*P+m*P*Q0); m+=1
    rows=[[V.index(v) for v in V if N*dist(v*(s+F(k,P)))<1] for k in range(P)]
    return P,rows
for p,a in ((2,3),(3,1)): print(build(18,p,a))
