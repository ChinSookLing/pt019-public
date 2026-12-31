"""PT-019 SWEEP-SPLIT. Python 3.9+, exact arithmetic. Tail functions adapted from ARCS."""
from fractions import Fraction as F
from math import gcd, isqrt, ceil
from functools import lru_cache
if not __debug__:
    raise RuntimeError("assertions required")


def units(n):
    return [i for i in range(n) if gcd(i, n) == 1]  # U_1={0}


def fold(a, d):
    return min(a % d, -a % d)


def norm(x):
    return F(fold(x.numerator, x.denominator), x.denominator)


@lru_cache(None)
def factors(n):
    f = {}
    i = 2
    while i*i <= n:
        while n % i == 0:
            f[i] = f.get(i, 0) + 1
            n //= i
        i += 1
    if n > 1:
        f[n] = 1
    return f


def divisors(n):
    ds = [1]
    for p, e in factors(n).items():
        ds += [x*p**j for x in ds for j in range(1, e+1)]
    return ds


def prime(n):
    return n > 1 and all(n % j for j in range(2, isqrt(n) + 1))


def finite_tail(U):
    # The only factor <1 in phi(n)/2^omega(n) comes from 2.
    assert U > 1
    primes = [p for p in range(2, ceil(4*U+1)) if prime(p)]

    def generate(n, cost, first):
        yield n
        for i in range(first, len(primes)):
            p = primes[i]
            z = cost * F(p-1, 2)
            if z >= U:
                break
            v = n*p
            while z < U:
                yield from generate(v, z, i+1)
                z *= p
                v *= p

    out = sorted(generate(1, F(1), 0))
    # Independent trial division through the largest recorded value.
    def ratio(n):
        a = F(1)
        for p, e in factors(n).items():
            a *= F((p-1)*p**(e-1), 2)
        return a

    assert out == [n for n in range(1, max(out)+1) if ratio(n) < U]
    return out


@lru_cache(None)
def marginal(n, c):
    if n == 1:
        return F(1)
    phi = n
    signed = [1]
    for p in factors(n):
        phi = phi // p * (p-1)
        signed += [-d*p for d in signed]
    last = ceil(c*n)-1
    count = sum(last//d if d > 0 else -(last//(-d)) for d in signed)
    return F(2*count, phi)


def capacity(K, V, c):
    return sum(marginal(K//gcd(K, v), c) for v in V)


from itertools import combinations
from math import factorial
N=10
EXAMPLES = [
    [1,2,15,28,100,198,1001,2048,9000],
    [3,6,64,65,67,68,70,71,567],
    [1,30,130,131,133,134,136,137,1161],
    [1,6,14,16,17,19,20,22,117]
]

def table1(V):
    c=F(1,N)-F(1,4*N*max(V))
    ns=finite_tail(1/(2*c-F(1,N-1)))
    bad=[n for n in ns if marginal(n,c)<F(1,N-1)]
    assert bad==list(range(2,11))
    Ks={n*d for v in V for d in divisors(v) for n in bad if gcd(n,v//d)==1}
    scores={k:capacity(k,V,c) for k in Ks}
    assert min(scores.values())==1
    print(" (1) c-",c,"tail",len(ns),max(ns),"K",len(Ks),"min",min(scores.values()))
    return len(Ks)

def cost(V,P):
    by={}
    low=min((v for v in V if v%P==0),default=None)
    for v in V:
        if v%P:
            by.setdefault(fold(v,P),[]).append(v if v%P<=(-v)%P else -v)
    return sum(min(F(1), F(2,N)+F(gcd(r,P),P)+
                   (F(max(g)-min(g),N*low) if low else 0)) for r,g in by.items())
def table16(V):
    end=2*V[N//2-1]
    prices=[(cost(V,P),P) for P in range(2,end+1)]
    # Cost is capped at one separately for each class, never capped for their sum.
    print(" (16) last P",end,"min",min(prices)[0],"at",min(prices)[1])
    assert min(prices)[0]>=1
    return min(prices)
def arc_top(h):
    u,W=min(h),max(h)
    L=F(0)
    for q in range(1,(N+1)//2):
        r=0
        while True:
            length=F(N*(r+1)-q,N*W)-F(N*r+q,N*u)
            if length<=0: break
            L+=2*len(units(q))*length/q
            r+=1
    return L
def table9(V):
    # Enlarge to the tightest possible actual band and include all q<N/2.
    # For nonempty arcs J>=2, hence a lower bound on the outside cost.
    r=[]
    for size in range(5,10):
        for H in combinations(V,size):
            for G in divisors(gcd(*H)):
                L=arc_top([v//G for v in H])
                charge=F(2,N)*sum(min(1,F(2*gcd(v,G),v)) for v in V if v not in H)
                assert L==0 or L<=charge
                r.append((L,charge,H,G))
    print(" (9) pairs H,G",len(r),"L upper max",max(r)[0])
    return max(r)[0]
def mass(L):
    return sum((b-a for a,b in L),F())
def traces(V,n):
    L=[(F(0),F(1))]
    p=F(2,n)
    X=[]; K=0; sumK=0
    for i,v in enumerate(V):
        R=[]
        for a,b in L:
            for l in range(int(a*v),int(b*v)+1):
                x=max(a,F(l*n+1,n*v))
                y=min(b,F(l*n+n-1,n*v))
                if x<=y:R.append((x,y))
        assert all(a<=b<c<=d for (a,b),(c,d) in zip(R,R[1:]))
        d=mass(L)-mass(R)
        c=sum(a<b for a,b in R)
        assert c-K<=v*d/p
        sumK+=v*d/p
        assert c<=sumK
        assert d+sum(max(0,p-(1-p)*F(w,v))*x for w,x in zip(V,X))<=p
        X.append(d)
        L=R; K=c
    print(" 1/"+str(n),"positive",K,"isolated",len(L)-K,"mass",mass(L))
    return K,len(L)-K,mass(L),X
def dual(V,n,s=F(1),count=0):
    p=F(2,n)
    def c(i,k):return max(F(),p-(1-p)*F(V[k],V[i]))
    def b(i):return p*s+p*(1-p)*F(count,V[i])
    y=[F(0)]*len(V)
    for k in reversed(range(len(V))):
        y[k]=1-sum((c(i,k)*y[i] for i in range(k+1,len(V))),F())
    value=s-sum(b(i)*w for i,w in enumerate(y))
    z=[]
    for i in range(len(V)):
        z.append(b(i)-sum((c(i,k)*z[k] for k in range(i)),F()))
    assert all(x>0 for x in z) and s-sum(z)==value
    if value<=0:
        w=[x*s/sum(z) for x in z]
        assert sum(w)==s
        assert all(w[i]+sum(c(i,k)*w[k] for k in range(i))<=b(i) for i in range(len(V)))
        print(" LP compatible with full coverage, unscaled total",sum(z))
    print(" dual min y",min(y),"s-b.y",value,"valid",min(y)>=0)
    return value,y
def lift(n,T):
    m=n-1
    S=1+F(1,m)+F(1,m*m)
    k=T//n
    x=(k+S/n)/(T+1)
    y=T*x-k
    assert n*x>F(1,2) and m*n*y>1 and x+y==S/n
    assert (m-1)*S==m-F(1,m*m)
    assert 1<n*m*y<m
    for a,b in ((0,2),(0,m-1),(1,1),(m-1,1),(1,m-1),(m-1,m-1)):
        assert 1<n*(a*y+b*x)<m
        assert (a*y+b*x)==((a*T+b)*x)%1
    j=(T-1)//m
    x0=(j+F(1,m))/(T+1)
    y0=T*x0-j
    assert x0>F(1,2*m) and y0>0 and x0+y0==F(1,m)
    assert ((T+1)*x0)%1==F(1,m) and (((m-1)*(T+1))*x0)%1==F(m-1,m)
    return x
def lift_end(n,T):
    m=n-1
    k=ceil(F(T,n))
    delta=n*k-T
    assert 0<=delta<=m
    for c in sorted({1,2,m//2,m}):
        x=F(k*c*n+1,T*c*n)
        assert 0<x<1 and n*x==1+F(c*delta+1,T*c)
        assert n*norm(c*T*x)==1 and n*norm(m*T*x)>=1
        if c==1: assert n*norm(m*T*x)==1
        for a in (0,1,m-1):
            for b in (1,(m-1)//2,m-1,T-1):
                l=b*(c*delta+1)
                r=T*(c*(m-b)-a)
                val=n*((a*T+b)*x-a*k)
                assert val==F(a,c)+b*n*x and val>1
                assert (l<=r)==(val<=m)
                if l<=r: assert n*norm((a*T+b)*x)>=1
                if l<r: assert n*norm((a*T+b)*x)>1
                if c==m and b<=(m-1)//2: assert l<r
                if c==m and b==a==m-1:
                    assert (l<=r)==(T>=(m-1)*(m*delta+1))
                    if T%n==0 or T>(m-1)*(m*m+1):assert l<r

def pin(V):
    t=V[-1]//9
    C=V[:-1]
    assert all(v%9 for v in C) and V[-1]==9*t and min(C)<t
    assert {v%9 for v in C if v>t and gcd(v,9)==1}==set(units(9))
    slacks=[]
    for a in C:
        for b in C:
            g=gcd(a,b)
            c=g*((a+b)//(9*g)+1)
            slacks.append(9*t*(10*c-a-b)-2*a*b+a+b)
    print(" minimum PINS slack",min(slacks))
    assert min(slacks)>0
def witness(V,x):
    D=x.denominator
    R=[fold(v*x.numerator,D) for v in V]
    print(" witness",x,"folds",R,"min",F(min(R),D))
    assert N*min(R)>D
def height(V):
    # Independent triangular relations used in the text.
    if V==EXAMPLES[0]:
        rows=[[2],[-1,8],[0,-1,2],[-1,2,-1,4],[0,-1,0,0,2],
              [0,-2,1,0,0,5],[1,2,-1,2,0,0,2],[1,2,0,0,0,-1,1,4]]
        for i,h in enumerate(rows,1):
            assert len(h)==i and max(map(abs,h))<=8 and sum(v*c for v,c in zip(V,h))==V[i]
    elif V==EXAMPLES[1]:
        # 6=2*3, 3*64=32*6, differences after 64 from 65-64,
        # 567=8*71-(65-64)
        assert 2*V[0]==V[1] and 3*V[2]==32*V[1]
        assert all(V[i]==V[2]+d*(V[3]-V[2]) for i,d in enumerate([3,4,6,7],4))
        assert V[-1]==8*V[-2]-V[3]+V[2]
        # one more independent relation for 65:
        assert 3*(V[3]-V[2])==V[0]
    elif V==EXAMPLES[2]:
        assert V[1]==30*V[0] and V[2]==4*V[1]+10*V[0]
        assert all(V[i]-V[i-1] in [1,2] for i in range(3,8))
        assert V[8]==9*(V[2]-V[0])
    else:
        assert V[0]==1 and V[1]==6 and V[2]==2*V[1]+2
        assert all(V[i]-V[i-1] in [1,2] for i in range(3,8))
        assert V[8]==5*V[7]+V[1]+V[0]
def f(t):
    return 1+sum((-2)**i*max(F(0),t-F(i-1,5))**i/factorial(i) for i in range(1,6))
def delay():
    assert [f(F(i,5)) for i in range(6)]==[1,F(3,5),F(7,25),F(41,375),F(67,1875),F(421,46875)]
    assert F(126,125)*f(F(1))-F(1,125)==F(2057,1953125)
    assert F(2057,1953125)>F(1,1000)
    for n in [5,6,10,12,25,26,49,51,81,121]:
        r=n//5
        assert (1-F(2,n))*F(r,25*n-1)<F(1,125)
        for i in range(1,n):
            assert 0<f(F(i,n))<=f(F(i-1,n))-F(2,n)*f(F(max(0,i-r),n))
    for ell in (5,6,10):
        def delayfun(t):
            return 1+sum((-2)**k*max(F(0),t-F(k-1,ell))**k/factorial(k) for k in range(1,ell+1))
        knots=[delayfun(F(k,ell)) for k in range(ell+1)]
        print('  knots',ell,' '.join(map(str,knots)))
        assert all(a>b>0 for a,b in zip(knots,knots[1:]))
        net=knots[-1]-(1-knots[-1])/(25*ell)
        assert net=={5:F(2057,1953125),6:F(88057,3149280),10:F(219487298696467,2953125000000000)}[ell]
        assert net>{5:F(1,1000),6:F(2,75),10:F(2,30)}[ell]
        C={5:1000,6:37,10:14}[ell]
        assert (1+F(1,25*ell))/net<C
        print(" delay",ell,"end",knots[-1],"net",net,"jump constant",C)
        for n in [10,11,25,26,49,51,81,121]:
            r=n//ell
            assert (1-F(2,n))*F(r,25*n-1)<F(1,25*ell)
            for i in range(1,n):
                assert 0<delayfun(F(i,n))<=delayfun(F(i-1,n))-F(2,n)*delayfun(F(max(0,i-r),n))
    for d in [1,2,5,13,31]:
        n=10*d
        w=4*d
        fast=[(14*(w+1)*w+i%d)*(25*n)**(i//d) for i in range(6*d-1)]
        assert fast[0]==14*(w+1)*w and fast==sorted(fast)
        assert all(fast[i]==25*n*fast[i-d] for i in range(d,len(fast)))
        L=F(2*len(fast),n*(w+1)*w)
        D=F(n-2,n*fast[0])
        lam=F(251,250)*delayfun(F(len(fast),n))-F(1,250)
        assert lam*L>(1-lam)*D
    print(" delay knots and comparison checked")
def run():
    delay()
    for n in [5,6,10,12,26,50,82,122,1025]:
        for t in [n,n+1,2*n-2,2*n-1,2*n,2*n+1,11*n-1,10**22+n]:
            lift(n,t)
            lift_end(n,t)
    print(" two-coordinate endpoints checked")
    for i,V in enumerate(EXAMPLES):
        print("list",i+1,V)
        assert gcd(*V)==1 and sorted(set(V))==V
        assert all(any(v%q==0 for v in V) for q in range(2,11))
        height(V)
        assert table1(V)==(274,153,175,105)[i]
        assert table9(V)==(0,F(437,2769),F(14159,89735),F(83,525))[i]
        assert table16(V)==(1,2)
        if i:pin(V)
        result,y=dual(V,N)
        a,b,S,d=traces(V,N)
        if i>0:assert result<0 and min(y)<0
        if min(y)>=0:assert S>=result
        if i==0:
            assert result==F(123272338439,29560781250000)
            assert ceil(V[-1]*result/(1-F(2,N)))==47
            assert min(y)>0 and (a,b)==(2122,0)
            assert all(y[k]+sum(max(0,F(1,5)-F(4*V[k],5*V[h]))*y[h] for h in range(k+1,9))==1 for k in range(9))
            witness(V,F(4,17))
        else:
            T=V[-1]//9
            x=lift(10,T)
            if i==1:
                assert all(1<=v%T<=8 and v!=1 for v in V[:-1])
                assert x==F(4951,51840) and (a,b)==(136,2)
                witness(V,x)
            elif i==2:
                assert 1 in V and norm(x)<F(1,10) and (a,b)==(302,0)
                assert not any(all(10*fold(j*v,K)>=K for v in V) for K in range(2,21) for j in units(K))
                lo=(1+F(12,1300))/2
                hi=(1+F(18,1370))/2
                L=hi-lo
                assert (lo,hi,L)==(F(164,325),F(347,685),F(87,44525))
                for v in V[:-1]:
                    a,b=lo*v,hi*v
                    assert int(a)==int(b) and min(norm(a),norm(b))>=F(1,N)
                seed,_=dual([1161],10,L,1)
                assert seed==F(368408,258467625) and ceil(seed*1161*F(5,4))==3
                assert lo<F(101,200)<hi
                witness(V,F(101,200))
            else:
                assert 1 in V and norm(x)<F(1,10)
                assert result<0 and min(y)<0 and x==F(901,11340)
                assert (a,b)==(24,0) and 22%T==9
                witness(V,F(5,18))
            assert traces(V[:-1],9)[:2]==[(64,8),(140,6),(10,12)][i-1]
    assert traces(list(range(1,10)),10)[:3]==(0,4,0)
if __name__=='__main__':
    run()
