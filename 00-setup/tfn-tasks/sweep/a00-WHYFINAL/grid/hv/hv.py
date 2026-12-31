from fractions import Fraction as F
from math import gcd
def nd(x): x%=1; return min(x,1-x)
def X_struct(C,m):
    # safe set on [0,1): exact intervals intersect
    ivs=[(F(0),F(1))]
    for v in C:
        new=[]
        for k in range(v):
            lo=F(k,v)+F(1,m*v); hi=F(k+1,v)-F(1,m*v)
            for a,b in ivs:
                L,R=max(a,lo),min(b,hi)
                if L<=R: new.append((L,R))
        ivs=new
    pos=sum(1 for a,b in ivs if b>a); iso=sum(1 for a,b in ivs if a==b)
    return pos,iso,ivs
for c in (30,31):
    C=[10,20,c,40,50,60,70]; pos,iso,ivs=X_struct(C,8)
    V=C+[81]; t=F(41,80)
    print('c=',c,'positive',pos,'isolated',iso,' min fold at 41/80 =',min(nd(v*t) for v in V))
C=[10,20,31,40,50,60,70]
print('x=4/11 retained min fold',min(nd(v*F(4,11)) for v in C+[81]),' 2/11=',F(2,11))
print('c=30 at 4/11 blocked by 30:', nd(30*F(4,11)))
# family attach: N=6..18, H multiple of 3
import random
random.seed(1); bad=0; n=0
for it in range(2000):
    N=random.randint(6,30); H=3*random.randint(1,50)
    C=[H,2*H]+[3*H*random.randint(0,40)+1 for _ in range(random.randint(0,N-4))]
    C=C[:N-2]
    B=max(C)+random.randint(0,10**6)
    x=F(H+1,3*H); z=x if (B*x)%1<=F(1,2) else 1-x
    t=z+F(1,N*B)
    ok=all(N*nd(v*t)>=1 for v in C+[B]); n+=1; bad+= not ok
print('family_attach random',n,'fail',bad)
