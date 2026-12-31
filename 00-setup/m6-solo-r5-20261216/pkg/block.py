"""Sufficient width certificate. No iteration over speeds, grid points or laps."""
from fractions import Fraction as F
from math import lcm,ceil
def safe(u,t,N):
    return 0<t<1 and all(N*min((x*t)%1,(-x*t)%1)>=1 for x in u)
def geom(u,k):
    N=len(u)+1; n=N-1; W=u[-1]
    assert list(u)==sorted(u) and u[0]>0 and 2<=k<=N-2 and N>=4
    def B(x):return max(F(1,n),F(W+x,N*W))
    Z=u[-k-1]; L=2*(F(1,N-k)-B(Z))/Z
    if L<=0:return L,[]
    costs=[]
    for y in u[-k:-1]:
        p=y*L; q=int(p)
        costs.append((y,B(y),(2*q*B(y)+min(p-q,2*B(y)))/y))
    return L,costs
def certified(L,costs):
    return L>0 and all(2*b<=y*L for y,b,h in costs) and sum(h for y,b,h in costs)<=L
def count(a,b,d,h):
    # Count integers a..b at distance strictly below h from d*Z.
    def pre(t):
        q,r=divmod(t,d)
        return q*(2*h-1)+min(r,h)+max(0,r-(d-h+1))
    return pre(b+1)-pre(a)
def lift(u,k,s):
    N=len(u)+1;W=u[-1]; s=F(s)
    assert safe(u[:-k],s,N-k)
    L,cs=geom(u,k)
    if not certified(L,cs):return None
    lo,hi=s-L/2,s+L/2
    D=lcm(lo.denominator,hi.denominator,*(y*b.denominator for y,b,_ in cs))
    rules=[(D//y,int(D*b/y)) for y,b,_ in cs]
    a,b=int(D*lo),int(D*hi)
    def slack(a,b):return b-a+1-sum(count(a,b,d,h) for d,h in rules)
    spare=slack(a,b);steps=0
    assert spare>0
    while a<b:
        m=(a+b)//2
        if slack(a,m)>0:b=m
        else:a=m+1
        steps+=1
    t=F(a,D)
    assert safe(u[:-1],t,N-1)
    l=t-F(1,N*W);r=t+F(1,N*W)
    assert safe(u[:-1],l,N) and safe(u[:-1],r,N)
    assert all(int(x*l)==int(x*r) for x in u[:-1])
    out=l if safe((W,),l,N) else F(N*int(W*l+F(1,2))+1,N*W)
    assert l<=out<=r and safe(u,out,N)
    return t,out,steps,spare
if __name__=='__main__':
    checked=0
    for d in range(2,35):
        for h in range(1,d//2+1):
            for a in (0,1,d-h,d-h+1,d,2*d+1):
                for b in (a,a+d-1,a+d+h,a+3*d+2):
                    assert count(a,b,d,h)==sum(min(i%d,-i%d)<h for i in range(a,b+1))
                    checked+=1
    print('count checks',checked)
    tests=hits=ties=0
    for N in range(4,26):
        for k in range(2,min(N-1,7)):
            Z=N-k-1
            for Y in (Z+1,2*Z,(N-k)*Z,2*N*Z,8*N*Z,2**75+3):
                for step in (1,Y):
                    u=tuple(range(1,Z+1))+tuple(Y+i*step for i in range(k))
                    L,cs=geom(u,k)
                    tests+=1
                    result=lift(u,k,F(1,Z+1))
                    if result:
                        hits+=1
                        if L==sum(h for y,b,h in cs):ties+=1
                    if 4*(k-1)<N and (N-4*(k-1))*Y>=2*(N-1)*(N-k)*Z:
                        assert result
    print('attempts, certified, exact budget equality',tests,hits,ties)
    for u,k in [((1,2,3,4,5,6,7,8,9,90,180,270),3),((1,2,3,4,5,6,7,8,9,1000,1001,1002),3),((1,2,3,4,5,6,7,8,9,10**120,10**120+1,10**120+2),3),((1,3,4,5,9),2)]:
        L,cs=geom(u,k)
        print('N, k, W, length, budget, certified',len(u)+1,k,u[-1],L,sum(h for y,b,h in cs),certified(L,cs))
        if certified(L,cs):print('center, final, halvings, spare',lift(u,k,F(1,10)))
