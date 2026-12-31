"""Exact local checks. No general proof is inferred from the examples."""
from fractions import Fraction as F
from math import gcd, lcm, prod
from params import par, primelist, maxtau
def norm(x):
    x %= 1
    return min(x,1-x)
def check_constants():
    s=sum(F(1,2*i*(2*i+1)) for i in range(1,13) if i not in {4,7,10,12})+F(1,48)
    assert s==F(382007393,1338557220)<F(2,7)
    print("log bound",s,"< 2/7")
    for n in [10000,10**6,10**8,10**12]:
        R,D,z,k=par(n,2)
        k0=par(n,0)[3]
        t=z; div=1
        for p in primelist(16*n**3+2*n):
            a=0
            while t%p==0:
                t//=p;a+=1
            div*=a+1
        assert t==1 and div==D and z<=16*n**3+2*n
        cap=2*n-16*k-30
        print("N",n,"R",R,"k0",k0,"cap0",2*n-4*k0-1,"D",D,"arg",z,"k",k,"cap2",cap if n>=16*k+34 else "-")
        for m in (n,n-1,n-2):
            if m<16*k+32:continue
            cuts=[(2*m-4*K-2,2*m-2*K-1) for K in (k,2*k+2,4*k+6)]
            assert cuts[-1][0]>=cap
            for i in range(2):
                assert cuts[i+1][1]<=cuts[i][0]
            ends={x+i for pair in cuts for x in pair for i in (-1,0,1)}
            assert all(any(not (a<x<=b or a<y<=b) for a,b in cuts) for x in ends for y in ends)
    print("cuts at boundary values OK")
def check_graph():
    n=10000
    K=par(n,0)[-1]
    T=n-2*K-1
    assert n>=4*K+8
    a=T-2*K+1
    I=range(a,T+1)
    J=range(n+1,n+2*K+1)
    for p in (0,1):
        X=[x for x in I if x%2==p]
        Y=[y for y in J if y%2!=p]
        dx=[sum(gcd(x,y)==1 for y in Y) for x in X]
        dy=[sum(gcd(x,y)==1 for x in X) for y in Y]
        assert len(dx)==len(dy)==K and sum(dx)==sum(dy)
        print("top block parity",p,"edges",sum(dx),"minimum degrees",min(dx),min(dy))
    # Equality scenario: drop all of one parity in the top block.
    d=next(x for x in I if x%2==1)
    V=(set(range(1,n))-set(range(d,T+1,2)))|{y for y in J if y%2==0}
    assert len(V)==n-1
    y=next(n+T+1-u for u in range(d-2*K+1,a) if (n+T+1-u)%2==0 and gcd(n+T+1-u,d)==1)
    q=d+y
    t=F(pow(d,-1,q),q)
    low=min(norm(v*t) for v in V)
    assert low>F(1,n) and q<2*n and y not in V
    print("equality test",d,y,"t",t,"min",low)
def escape(n,K,d,e,force_mult=False):
    T=n-2*K-1
    assert T<d<e<=n and n>=4*K+8
    v=lcm(d,e)
    w=n*v if force_mult else (n*v//(2*d))*d+d//2
    assert w>v and n+T<v
    C=[u for u in range(1,2*T+1) if u!=d and u!=e]
    for sign in (-1,1):
        t=F(1,d)+F(sign,n*v)
        assert min(norm(u*t) for u in C+[v])>=F(1,n)>norm(w*t)
    assert 2*w>(n-4)*v
    s=next(i for i in range(6,2*K+6) if gcd(i,d)==1) if d>=n-2 else 1
    j=pow(s,-1,d)
    a=F(j,d)+F(1,n*v)
    b=F(j,d)+(1+F(4,n-4))/(n*v)
    assert b-a>F(2,n*w)
    for u in C+[v]:
        assert int(u*a)==int(u*b)
        assert min(norm(u*a),norm(u*b))>=F(1,n)
    t=a
    if norm(w*t)<F(1,n):
        t=(int(w*t+F(1,2))+F(1,n))/w
    low=min(norm(u*t) for u in C+[v,w])
    assert a<=t<=b and low>=F(1,n)
    print("shift",n,d,e,"v,w",v,w,"s",s,"t",t,"min",low)
def huge():
    N=10000
    for count in (1,2):
        n=N-count
        # Exact standard subproblem. Deliberately put all added rows at phase 0.
        V=list(range(1,n))
        big=[(20*N**3+i)*n for i in range(count)]
        x=F(1,n)
        assert all(norm(v*x)==0 for v in big)
        t=x+F(1,N*min(big))
        assert min(norm(v*t) for v in V+big)>=F(1,N)
        print("very fast",count,"t",t)
if __name__=="__main__":
    check_constants()
    check_graph()
    for d,e in [(9999,10000),(9998,10000),(9998,9999),(9997,9999),(9997,10000),(8976,10000)]:
        escape(10000,512,d,e)
    escape(10000,512,9999,10000,True)
    huge()
    print("TEST OK")
