"""PT-019. Targeted arithmetic checks, with no speed-list search."""
from fractions import Fraction as F
from math import gcd, isqrt
from itertools import combinations

if not __debug__:
    raise RuntimeError("Run this test without Python -O")

def H(t):
    k=t.numerator//t.denominator
    return (2*k+1)*t-k*(k+1)

def overlap(u,v,d):
    g=gcd(u,v)
    a,b=u//g,v//g
    return (H((a+b)*d)-H(abs(a-b)*d))/(a*b)

def tree_bound(V,d):
    parent=list(range(len(V)))
    def root(i):
        while parent[i]!=i:
            i=parent[i]
        return i
    edges=sorted(((overlap(V[i],V[j],d),i,j)
                 for i,j in combinations(range(len(V)),2)),reverse=True)
    out=2*len(V)*d
    for w,i,j in edges:
        ri,rj=root(i),root(j)
        if ri!=rj:
            parent[ri]=rj
            out-=w
    return out

def beta(V,n):
    S={(u+v)//gcd(u,v) for u,v in combinations(V,2)}
    return max(F((s-1)//n,s) for s in S)

def show(n,a):
    q=n+1
    assert n>=10 and 2<=a<=n//2 and gcd(a,q)==1
    V=[x for x in range(1,n+1) if x!=a]
    assert all(any(x%d==0 for x in V) for d in range(2,n+1))
    assert beta(V,n)==F(1,q)
    k=-pow(a,-1,q)%q
    residues={k*v%q for v in V}
    assert residues==set(range(1,q-1))
    c=q-a
    t=F(k,q)+F(1,n*q*c)
    assert min(min((x*t)%1,(-x*t)%1) for x in V)==F(1,n)
    components=len(V)-sum(2*x in V for x in V)
    A=n+F(components-1,3)
    assert A>q
    for d in (F(1,q),F(1,n)):
        assert tree_bound(V,d)>=A*d>1
    print("N",n,"removed",a,"k",k,"t",t,"chains",components,"tree floor",A/q)

def deepOrbit():
    # Q289 A00 REVIEW, s=3, independent reconstruction
    from math import lcm
    n=60
    T=n*lcm(*(i for i in range(1,121) if i%16))
    offsets={0,-8,8,24}|set(range(1,32,2))|{-i for i in range(1,30,2)
                 if i not in {3,5,9,15,21,27}}
    V=list(range(1,31))+[T+c for c in sorted(offsets)]
    assert len(set(V))==59 and T%64==32
    assert not any(x%64==0 for x in V)
    b=beta(V,n)
    assert F(1,64)<b<F(1,60)
    assert all(any(v%q==0 for v in V) for q in range(2,n+1))
    assert all(any(k*v%64==1 for v in V) and any(k*v%64==63 for v in V)
               for k in range(1,64,2))
    assert min(min(x*(T+3)%(60*T),(-x*(T+3))%(60*T)) for x in V)>T
    print("60-person control: both contacts on all odd k/64, strict safe time elsewhere")

def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))

def structural():
    assert prime(1009)
    assert 784*27**3 < 2**24
    assert F(28**3,2*27**3)<1
    assert F(1,52)-F(1,2080)==F(3,160)
    assert F(2080,4)>481
    assert 2*481<1009
    n=6000000
    lo=n//2
    hi=161*n//320
    primes=[p for p in range(lo+1,hi+1) if prime(p)]
    assert len(primes)==1256
    print("prime condition",n,"interval",lo,hi,"count",len(primes))
    print("chain and ratio constants OK")


def shape_test():
    from math import lcm
    N=60
    P=sorted([p for p in range(41,N+1) if prime(p)],reverse=True)[:3]
    assert P==[59,53,47]
    h=N-P[1]
    table={F(k) for k in range(1,N+h)}|{F(j,2) for j in range(1,2*h,2)}
    assert len(table)==N-1+2*h
    B=[z for z in range(1,N+1) if z!=2]
    L=lcm(*B)
    def check(V,reciprocal):
        assert len(set(V))==N-1 and gcd(*V)==1
        assert all(any(w%q==0 for w in V) for q in range(2,N+1))
        S=max((u+v)//gcd(u,v) for u,v in combinations(V,2))
        assert S<2*N
        tag={w:{p for p in P if w%p==0} for w in V}
        reps={}
        for p in P:
            lab=(set(P)-{p}) if reciprocal else {p}
            rows=[w for w in V if tag[w]==lab]
            assert len(rows)==1
            reps[p]=rows[0]
        scales={p*w if reciprocal else w//p for p,w in reps.items()}
        assert len(scales)==1
        R=scales.pop()
        Z={F(R,w) if reciprocal else F(w,R) for w in V}
        assert len(Z)==N-1 and Z<=table
        print("shape","II" if reciprocal else "I","S",S,"R",R,"omitted",len(table-Z))
        if reciprocal:
            assert R==L
            direct=F(5,3*R)
            assert min(min((w*direct)%1,(-w*direct)%1) for w in V)>F(1,N)
            for p in P:
                exc=[w for w in V if w%p]
                assert exc==[R//p]
                s=F(3*p,2*R)
                others=[w//p for w in V if not w%p]
                assert min(min((z*s)%1,(-z*s)%1) for z in others)>=F(1,N-1)
                assert sum(min((exc[0]*(s+k)/p)%1,(-exc[0]*(s+k)/p)%1)<F(1,N)
                           for k in range(p))<=2
            assert all(min(F(5,3*z)%1,(-F(5,3*z))%1)>F(1,N) for z in table)
    check(B,False)
    check([1]+[2*k for k in range(1,N) if k!=2],False)
    check([L//z for z in B],True)
    print("reciprocal: direct and conditional lift OK")



def direct_integer(n,W):
    assert len(W)<=n-1 and 5*max(W)<=6*n-2
    for q in range(2,n+1):
        if all(w%q for w in W):
            return F(1,q)
    a=next(x for x in range(1,n//2+1) if x not in W)
    return (F(2*n+1,2*n*a)%1)

def safe(n,V,t):
    return 0<t<1 and all(n*min(v*t%1,(-v*t)%1)>=1 for v in V)

def extra():
    n=34
    V=[1,3]+[2*j for j in range(1,n) if j not in (5,7)]
    B=beta(V,n)
    assert len(set(V))==n-1 and B==F(1,35)
    assert max((x+y)//gcd(x,y) for x,y in combinations(V,2))==67
    assert all(any(v%q==0 for v in V) for q in range(2,n+1))
    costs=[]
    for q in range(n+1,2*n):
        if any(v%q==0 for v in V):
            assert q%2==0
            continue
        units=[j for j in range(1,q) if gcd(j,q)==1]
        count=sum(int(j*v%q<q*B or (-j*v)%q<=q*B) for j in units for v in V)
        costs.append(F(count,len(units)))
    assert len(costs)==17 and min(costs)==1
    assert safe(n,V,F(4,39))
    W=[v//2 for v in V if v%2==0]
    s=direct_integer(n,W)
    good=[(s+k)/2 for k in (0,1) if safe(n,V,(s+k)/2)]
    assert good
    print("N=34 least vote",min(costs),"subtime",s,"good lifts",*[str(t) for t in good])
    n=60
    V=[v for v in range(1,n+1) if v not in (2,3)]+[67]
    S=max((u+v)//gcd(u,v) for u,v in combinations(V,2))
    assert all(any(v%q==0 for v in V) for q in range(2,n+1))
    assert len(V)==59 and 2*n<=S<3*47
    assert S==127 and 4*(S-2*53)>n
    assert safe(n,V,direct_integer(n,V))
    print("N=60 S=127 outside (6); the integer branch still works")
    V[-1]=61
    S=max((u+v)//gcd(u,v) for u,v in combinations(V,2))
    assert all(any(v%q==0 for v in V) for q in range(2,n+1))
    assert S==121 and 2*n<=S<3*47
    assert 5*(S-53)<=6*n-2 and 4*(S-2*53)<=n
    s=direct_integer(n,V)
    assert safe(n,V,s)
    print("N=60 beyond 2N, S",S,"time",s)


if __name__=="__main__":
    show(60,2)
    show(61,29)
    deepOrbit()
    structural()
    shape_test()
    extra()
    print("Q289 GLM TEST PASS")
