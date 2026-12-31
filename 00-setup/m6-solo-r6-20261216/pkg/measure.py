"""Exact pair capacity by prefix arithmetic, and small independent audit."""
from fractions import Fraction as F
from math import ceil,gcd
from itertools import combinations
from lifts import split
from relations import cells
def tent_sum(t,p):
    r=ceil(t)-1 if t>0 else 0
    q=r//p
    return (r-q)*t-F(r*(r+1)-p*q*(q+1),2)
def cap(N,p,u,v):
    g=gcd(u,v);a=u//g;b=v//g
    assert N>=2*p and gcd(p,u)==gcd(p,v)==1
    alpha=F(p,N)
    return 2*(tent_sum((a+b)*alpha,p)-tent_sum(abs(a-b)*alpha,p))/(a*b)
def price(N,p,Y):
    return sum((cap(N,p,u,v) for u,v in combinations(Y,2)),F(0))/(p*(p-1)//2)
def brute_pair(N,p,u,v):
    # Integration by the individual endpoints of the open arcs on the unit circle.
    d=F(p,N)
    E=sorted({F(0),F(1)}|{((k+sg*d)/x)%1 for x in [u,v] for k in range(x) for sg in [-1,1]})
    total=F(0)
    for l,r in zip(E,E[1:]):
        s=(l+r)/2
        def bad(y):
            return {h for h in range(p) if min((y*(s+h)/p)%1,(-y*(s+h)/p)%1)<F(1,N)}
        a=bad(u);b=bad(v)
        if a and b and a!=b:total+=r-l
    return total
if __name__=='__main__':
    tests=0
    for p in [2,3,4,5]:
        for N in sorted({2*p,2*p+1,3*p+4,19}):
            for u,v in combinations([x for x in range(1,14) if gcd(x,p)==1],2):
                val=cap(N,p,u,v)
                assert 0<=val<4*F(p,N)**2
                assert val==brute_pair(N,p,u,v),(p,N,u,v,val)
                tests+=1
    print('independent exact pair checks',tests)
    from collections import Counter
    cnt=Counter()
    for line in open('narrow.txt'):
        if not line[0].isdigit():continue
        V=tuple(map(int,line.split()));N=len(V)+1
        X,Y=split(V,2)
        if N<6 or len(Y)!=2:continue
        m=sum((b-a for a,b in cells(X,N)),F(0))
        h=price(N,2,Y)
        cnt['coarse' if m>=F(16,N*N) else 'exact' if m>h else 'uncovered']+=1
    print(cnt)
    for V in ((2,6,7,8,10,13,14),(2,8,10,12,14,16,17,18,19,20,22)):
        X,Y=split(V,2);N=len(V)+1
        print('N,odd,core,price,coarse',N,Y,sum(b-a for a,b in cells(X,N)),price(N,2,Y),F(16,N*N))
