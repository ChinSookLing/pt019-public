from transfer import F,norm,lift,good
from math import gcd
c=cnt=0
for n in range(4,401):
    v=n-1
    a=F(v-1,v*v); x=F(1,n*v*v)
    B=tuple(range(2,v+1))
    assert a+x==F(1,n) and good(B,a,v)
    assert lift(B,1,a,x)==F(1,n)
    c+=1
    for p in range(1,v):
        if gcd(p,v)!=1:continue
        i=pow(p,-1,v)
        assert norm(F(p*i,v))==norm(F(p*(v-i),v))==F(1,v)
        assert 2*(F(1,v)-F(1,n))<F(1,n)
        cnt+=1
print("consecutive, N=4..400: guard 1 certified; guard N-1 forced anchor pairs",c,cnt)
