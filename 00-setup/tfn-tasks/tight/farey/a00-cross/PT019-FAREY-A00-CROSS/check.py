"""PT-019 CROSS. Only standard-library integer/rational checks."""
from fractions import Fraction as F
from math import gcd, lcm, isqrt


def dist(t):
    x=t%1
    return min(x,1-x)

def hit(V,n,t):
    a,d=t.numerator,t.denominator
    return {i for i,v in V.items() if n*min((v*a)%d,(-v*a)%d)<d}

def strict(V,n,t):
    a,d=t.numerator,t.denominator
    return all(n*min((v*a)%d,(-v*a)%d)>d for v in V.values())

def small():
    checks=0
    for n in list(range(9,45))+[64,99,100,160,255,320,1000]:
        m=n-1
        L=100*n**3*lcm(*range(1,2*n+1))
        V=[1,L-1,L,n*L,n*L-2]+[(a*m+1)*L+m for a in range(2,n-4)]
        assert len(V)==len(set(V))==m
        assert gcd(*V[2:])==(1 if n%2==0 else 2)
        W=dict(enumerate(V,1))
        x=F(1,m*(L-1))
        y=F(L+1,m*L)
        for t,i in ((x,1),(y,2)):
            assert hit(W,m,t)==hit(W,n,t)=={i}
            assert all(dist(t*v)<F(2,n) for v in V)
        assert 5 in hit(W,n,x+y) and 3 in hit(W,n,x-y)
        assert strict(W,n,3*x+y)
        for b in range(2,n):
            assert L%b==0 and L//b*(n-b)>=n
            assert (n*L*(F(1,b)+F(1,n*L)))%1==0
        checks+=1
    print('Narrow rows: both signs blocked, 3x+y strict:',checks)

def lift(m,L,verbose=False):
    n=m+1; Q=m*(L+1)
    R=1+n*Q
    Y=m*L**4
    A=n*m*(L**4+L)//4
    D={m//4,m//2,3*m//4,m}
    V={i:i for i in range(1,m+1)}
    V[m]=Y
    for b in sorted(D-{m}):
        c=4 if 2*b==m else 3
        V[b]=c*A+b*R
        assert 0<F(V[b],n*Y)-F(c,4)<F(1,n)
    assert max(V.values())<2*n*Y and R%3==0 and gcd(n,Q)==1
    assert len(set(V.values()))==m and gcd(*V.values())==1
    assert all((v-i)%Q==0 for i,v in V.items())
    assert all(Y%j==0 for j in range(1,2*n+1))
    assert D==set(range(1,m+1))-set(V.values())
    endpoints=0
    for b in sorted(D):
        assert min(v for v in V.values() if v%b==0)==Y
        assert Y//b*(n-b)>=n
        for j in range(1,b):
            if gcd(j,b)!=1:continue
            z=m*R*j//b
            assert z*b==m*R*j
            w=m//2 if z%2==0 else (m//4 if z%4==1 else 3*m//4)
            assert dist(V[w]*(F(j,b)+F(1,n*Y)))<F(1,n)
            endpoints+=1
    X={}
    for i in range(1,m):
        l=F(1,2) if 2*i<=m else F(0)
        a=l/(i*m)+(F(1,i) if i!=1 else 0)
        X[i]=F(int(Q*a)+1,Q)
    X[m]=F(1,m)
    for i,t in X.items():
        assert Q%t.denominator==0 and hit(V,m,t)=={i} and hit(V,n,t)=={i}
    i,j=m-1,m-3
    assert min(dist(V[i]*X[j]),dist(V[j]*X[i]))>=F(2,n)
    assert hit(V,n,X[i]+X[j]) and hit(V,n,X[i]-X[j])
    b=m//2+1
    x=F(Q//b,Q)
    u=F((Q+1)//n,Q)
    y=x-u
    assert hit(V,m,x)=={b} and hit(V,m,y)=={1} and hit(V,n,u)=={m}
    e=F(m,n*Q*Y)
    for step in (e/2,e,3*e/2,2*e):
        assert hit(V,m,y+step)=={1}
        if step<e:assert hit(V,n,u-step)=={m}
        elif step==e:
            assert not hit(V,n,u-step) and dist(Y*(u-step))==F(1,n)
        else: assert strict(V,n,u-step)
    if verbose:print('N',n,'grid denominator digits',len(str(Q)),'endpoints',endpoints,'shift denominator digits',len(str(e.denominator)))
    return endpoints

def large():
    count=0
    for m in (16,64,256):
        n=m+1
        for a in (1,7):
            L=a*100*n**3*lcm(*range(1,2*n+1))
            count+=lift(m,L,a==1)
    print('Lift: 6 inputs, all deletion anchors checked. Endpoints:',count)

def prime(p):
    return p>1 and all(p%d for d in range(2,isqrt(p)+1))

def counting():
    samples=0
    for n in (9,10,11,12,13,20,32,39,40,61,85,100,128,177,256,400):
        K=12
        top=(n-3)//2
        for a in range(K,2*K+1):
            for z in range(n*K):
                # One fixed sign, one blocker. Time variables have denominator n*K.
                R=[r for r in range(3,top+1) if min((r*a+z)%(n*K),(-r*a-z)%(n*K))<K]
                assert len(R)<=2 and (len(R)<2 or R[1]-R[0]==1)
                assert not R or min(z,n*K-z)>2*K
                samples+=1
    print('Narrow step counts:',samples)
    total=0
    for n in (30,42,66,100,151,256,388,510,791,1024):
        P=[p for p in range(3,n//6+1,2) if prime(p)]
        d=19*n
        for a in range(2*19+1,d//2+1):
            assert sum(min((p*a)%d,(-p*a)%d)<3*19 for p in P)<=1
            total+=1
    print('Odd prime repeat exclusion:',total)

if __name__=='__main__':
    small()
    large()
    counting()
    print('CROSS EXACT OK')
