from fractions import Fraction as F
import math
def d(x): f=x-math.floor(x); return min(f,1-f)
fails=0;cnt=0
for N in (6,8,10,12,14):
    b=N//2;p=N+1;q=N-1
    for h in range(2*q*(N-5), 2*q*(N-5)+40):
        if h<1: continue
        V=list(range(1,N-4))+[N*h,(b+1)*h,b*h,p*h]
        assert len(V)==N-1
        c=-(-(p*h-3*q)//(p*q)); m=p*c+3; w=p*h
        t=F(N*m-1,N*w)
        ok=0<t<1 and all(d(v*t)>=F(1,N) for v in V); cnt+=1; fails+= not ok
print('family 2 N=6..14, 40 h each: cases',cnt,'fails',fails)
