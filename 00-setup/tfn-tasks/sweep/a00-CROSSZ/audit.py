"""Integer and rational regression tests. No inference from a finite search to general N."""
from fractions import Fraction as F
from math import gcd,prod
from itertools import product
from functools import lru_cache
@lru_cache(None)
def primes(n):
    p=2; L=[]
    while p*p<=n:
        if n%p==0:
            L.append(p)
            while n%p==0:n//=p
        p+=1
    if n>1:L.append(n)
    return L
def phi(n):return n*prod(p-1 for p in primes(n))//prod(primes(n))
def lag(d,n):return sum(i for i in range(d) if gcd(n-i,d)==1)
def tests():
    gaps=0; ticks=0; owners=0; lagmins=[]
    for d in range(3,181):
        z=min(lag(d,n) for n in range(d))
        assert 6*z>=d*phi(d)
        if 2*phi(d)<3*2**len(primes(d)):lagmins.append((d,z))
    assert lagmins==[(3,1),(4,2),(6,2),(10,12),(12,16),(30,92)]
    print('Minimum weighted lags verified for d=3..180. Exceptional pairs',lagmins)
    for n in range(6,96):
        for d in range(1,n):
            a=n-d
            m=max(2,(n+a-1)//a)
            U=F(a if 3*d<=n else 2*a,n)
            J=[e for e in range(a+1,n+1) if gcd(d,e)==1]
            assert len(J)==phi(d)
            demand=sum(min(U,F(a,e))-F(1,m) for e in J)
            assert demand>0 and n*demand/(2*d*U)>=F(n*phi(d),48*d)
            gaps+=1
            for b in range(2,1+(n-1)//a):
                short=[e for e in J if 3*e<=2*b*a]
                assert 6*len(short)*d+6*d*2**len(primes(d))>=b*a*phi(d)
                owners+=1
    print('Demand bounds for N=6..95:',gaps,'first kind,',owners,'second kind')
    for n in range(2,14):
        for p,w,R in product(range(1,n+1),range(1,4*n+1),[1,3]):
            g=gcd(w,p); seen=set()
            for j in range(p):
                for r in range(1,2*p+3):
                    if (r+j*w)%p:continue
                    idx=r-j*g//p
                    for t in range((n*r-p)*R+1,(n*r+p)*R):
                        code=2*p*R*idx+t-(n*r+p)*R
                        assert 0<code and code*n<=2*p*t and code not in seen
                        seen.add(code);ticks+=1
    print('Integer slot tests, all numerators including zero:',ticks)
    P=[2,3,5,7]
    K=prod(1+F(2*p-1,p*(p-1)**2) for p in P)*F(10,7)
    assert K<6
    Z=lambda i:prod(1+F(p,p-1)**i/(p*p-1) for p in P)/(1-F(11,10)**i/10)
    assert Z(1)<3 and Z(3)<7
    assert 48*(F(6,4096)+F(90,5400)+F(1,480))==F(621,640)<F(99,100)
    assert F(48*4096,200000)<F(99,100)
    assert F(1,194400)-F(1,60000000)>F(1,198000)
    print('Euler bounds:',K,Z(1),Z(3),'and all 3 ratio checks PASS')
    for n in (12,31,48,73,120,301):
        for d in range(1,n):
            rho=F(phi(d),d)
            for b in [1,3,8,32,64,97]:
                z=sum((n-q)*gcd(d,q)*phi(q)<=b*q for q in range(1,n))
                assert z<=sum((1+6*F(s,phi(s))**2)*F(b,s*s)*F(phi(d//s),d//s)
                    +(1+F(s,phi(s))**2*(1+n.bit_length())**6)*2**len(primes(d//s))
                    for s in range(1,d+1) if d%s==0)
    print('Cross-denominator arithmetic checks PASS')
def windows(N,V):
    for d in range(1,N):
        m=min(w//d for w in V if w%d==0);a=N-d
        if m==1:continue
        U=F((1 if 3*d<=N else 2)*a,N) if m*a>=N else F(3,2*m)
        for e in range(a+1,N+1):
            if gcd(e,d)>1:continue
            j=(-pow(e,-1,d))%d
            L=F(1,m);Uj=min(U,F(a,e))
            if L>Uj:continue
            x,y=[(j+z/N)/d for z in (L,Uj)]
            yield d,j,e,x,y
def complete(N,V):
    arcs=sorted((F(N*k-1,N*w),F(N*k+1,N*w),w,k) for w in V for k in range(w+1))
    end=F(-1);g=[]
    for l,r,_,_ in arcs:
        if end<=l and end>=0:g.append((end,l))
        end=max(end,r)
    return g,arcs
def seven():
    N=7;V=(2,6,8,10,13,14)
    G,A=complete(N,V); W=list(windows(N,V))
    assert len(W)==6
    for d,j,e,x,y in W:
        assert not any(x<=v and u<=y for u,v in G)
        assert all(w//gcd(k,w)>N for l,r,w,k in A if l<y and r>x)
        # greedy chain with strict overlaps including both endpoints
        xi=x;chain=[]
        while xi<=y:
            z,w,k=max((r,w,k) for l,r,w,k in A if l<xi<r)
            xi=z;chain.append((w,k))
        print('Seven, d j e',d,j,e,'on',x,y,'strict chain',chain)
    S=sorted((F(j,d),d,min(w for w in V if w%d==0)) for d in range(1,N+1)
             for j in range(d+1) if gcd(j,d)==1)
    for (x,d,m),(y,e,n) in zip(S,S[1:]):
        a,b=x+F(1,N*m),y-F(1,N*n)
        assert d*y.numerator-x.numerator*e==1 and d+e>N
        if a>b:continue
        for l,r,w,k in A:
            if r<=a or l>=b:continue
            h=y.numerator*w-e*k;v=d*k-x.numerator*w
            assert min(h,v)>0 and h*d+v*e==w and w//gcd(w,k)>N
    assert (F(15,56),F(27,98)) in G
    assert all(l<r for l,r in G)
    assert all(7*min((3*w)%11,(-3*w)%11)>=11 for w in V)
    print('Full safe set for N=7', G)
    print('3/11 folded residues', [min((3*w)%11,(-3*w)%11) for w in V])
    print('N=90, M=2 row threshold',F(90*(2*89-90),2*89*2))
    print('PASS. Finite tests only.')
if __name__=='__main__':
    tests();seven()
