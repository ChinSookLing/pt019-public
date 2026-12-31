"""PT019 Q289. Fixed witnesses and a parametric construction. Python 3.10+."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd,lcm
if not __debug__:
    raise RuntimeError("Run without -O")

def gap(V,t):
    return min(min(v*t%1,-v*t%1) for v in V)

def calc(V,n,end=F(1)):
    s=[(F(0),end)]
    rows=[]
    for v in V:
        safe=[(F(n*k+1,n*v),F(n*(k+1)-1,n*v)) for k in range(v)]
        s=[(max(a,c),min(b,d)) for a,b in s for c,d in safe if max(a,c)<=min(b,d)]
        rows.append(s)
    return rows
def fmt(s):
    return ' '.join('[%s,%s]'%(a,b) for a,b in s)

def triple():
    V=(1,4,5,6,7,11,13)
    rows=calc(V,8,F(1,2))
    for v,s in zip(V,rows):
        print("row",v,fmt(s))
    s=calc(V,8)[-1]
    assert s==[(F(j,8),F(j,8)) for j in (1,3,5,7)]
    for t,_ in s:
        r=[int(8*(t*v%1)) for v in V]
        print("time",t,"residues",r,"contacts",sum(x in (1,7) for x in r))
    # Different reduction. A peak below 1/2 is a crossing with opposite slopes.
    times={F(k,u+v) for u,v in combinations(V,2) for k in range(1,u+v)}
    times.update(F(k,2*v) for v in V for k in range(1,2*v))
    assert max(gap(V,t) for t in times)==F(1,8)
    assert {t for t in times if gap(V,t)==F(1,8)}=={a for a,b in s}
    print("independent peak check OK")

def pairs():
    def b(x):
        x%=1
        return x*x-x+F(1,6)
    def weight(u,v,n):
        g=gcd(u,v)
        a,bv=u//g,v//g
        return F(4,n*n)+(b(F(bv-a,n))-b(F(bv+a,n)))/(a*bv)
    def measure(V,n):
        return sum(y-x for x,y in calc(V,n)[-1])
    assert weight(1,3,4)==F(1,6)
    assert weight(1,7,4)==F(3,14)
    for V,expect in [((1,2,3),F(0)),((1,10,3),F(1,10))]:
        J=[weight(u,v,4) for u,v in combinations(V,2)]
        assert J==[F(1,4),F(1,6),F(1,4)]
        assert J==[measure((u,v),4) for u,v in combinations(V,2)] # 1-2*(2/4)=0
        mu=measure(V,4)
        assert mu==expect
        print("V",V,"pair intersections",list(map(str,J)),"safe measure",mu,"triple",1-F(3,2)+sum(J)-mu)
    assert gap((1,10,3),F(3,7))==F(2,7)

def mirror(n):
    assert n>=12 and n%12==0
    T=lcm(*range(1,n+1))
    if T<2*n*n: T*=2*n*n
    m=n//2
    J=set(range(m+1))-{0,m}
    J.add(m+1)
    K=set(range(m))-{1,m-2}
    ac=[(2*j,0) for j in sorted(J)]+[(2*j+1,1) for j in sorted(K)]+[(2,2)]
    V=[a*T-c for a,c in ac]
    assert len(V)==len(set(V))==n-1 and gcd(*V)==1
    assert {2,3}<=K
    assert max(V)>(n-1)*min(V)
    assert all(any(v%q==0 for v in V) for q in range(2,n+1))
    assert all(a%n for a,c in ac)
    assert [a for a,c in ac if a%n==1]==[1]
    assert [a for a,c in ac if a%n==n-1]==[n-1]
    lam=[F(a,v) for (a,_),v in zip(ac,V)]
    gamma=max(abs(v*r-a) for r in lam for (a,_),v in zip(ac,V))
    assert gamma==F(n+2,T-1) and (n-1)*gamma<1
    gg=[gap(V,F(k,n*T)) for k in range(1,n)]
    assert all(g<F(1,n) for g in gg)
    t=F(2*(n-1),n*(2*T-1))
    assert F(n-1,(n-1)*T-1)<F(2,2*T-1)<F(1,T-1)
    g=gap(V,t)-F(1,n)
    assert g>0
    print("N",n,"T",T,"failed",len(gg),"gamma",gamma,"strict",t,"margin",g)
    if n==12:
        print("V",sorted(V))
    return g

def interlaced():
    n=12
    T=27720
    V=[T,T+1,2*T+2,5*T-1,5*T+1,6*T,7*T,8*T,9*T,10*T,11*T+1]
    A=[int(F(v,min(V))+F(1,2)) for v in V]
    assert A==[1,1,2,5,5,6,7,8,9,10,11]
    assert gcd(*V)==1 and max(V)>(n-1)*min(V)
    assert all(any(v%q==0 for v in V) for q in range(2,n+1))
    L=[F(a,v) for a,v in zip(A,V)]
    gamma=max(abs(r*v-a) for r in L for a,v in zip(A,V))
    assert (n-1)*gamma<1
    for k in range(1,n):
        if gcd(k,n)>1:
            assert any(a*k%n==0 for a in A)
        else:
            left=max(r for a,r in zip(A,L) if a*k%n==1)
            right=min(r for a,r in zip(A,L) if a*k%n==n-1)
            assert left>right
    a=3
    t=max(L)*(1+F(1,2*n)+F(1,8*n*n))/a
    assert max(L)==F(5,5*T-1)
    assert gap(V,t)>F(1,n)
    print("interlaced",n,"gamma",gamma,"all 11 ranges fail","time",t,"margin",gap(V,t)-F(1,n))


def middle():
    n=9
    V=[72*j for j in range(1,7)]+[494,577]
    A=[int(F(v,min(V))+F(1,2)) for v in V]
    assert A==list(range(1,9))
    I=[F(a,v) for a,v in zip(A,V)]
    g=max(abs(v*r-a) for v,a in zip(V,A) for r in I)
    assert g==F(87,494) and 5*g<1<8*g
    assert min(I)==F(8,577)<F(1,72)<F(7,494)==max(I)
    assert max(I)*577<9
    assert 8*72*max(I)<9
    assert 54<8*494*min(I)<=8*494*F(1,72)<55
    assert gap(V,F(5,648))==F(1,9)
    print("middle gamma",g,"time",F(5,648))

def extra():
    for n in (11,12,14,61):
        K=(n+1)//2 if n%2 else n//2+(1 if n%4==0 else 2)
        assert gcd(K,n)==1 and gcd(n-K,n)==1
        for b in sorted({1,n-1,(n-1)//2,(n-3)//2}):
            A=[j for j in range(1,n) if j!=b]
            # Vary a single low speed. Gamma is exactly on the new limit.
            c=A[0]
            T=K*A[-1]-1
            V=[T*a+(c if a==c else 0) for a in A]
            L=[F(a,v) for a,v in zip(A,V)]
            g=max(abs(v*r-a) for v,a in zip(V,A) for r in L)
            assert g==F(1,K)
            if 2*b>=n:
                t=(min(L)+max(L))/(2*b)
                branch='midpoint'
            else:
                sig=-1 if 2*b==n-1 else 1
                t=(max(L) if sig==1 else min(L))*(1+sig*(F(1,2*n)+F(1,8*n*n)))/b
                branch='left' if sig<0 else 'right'
            margin=gap(V,t)-F(1,n)
            assert margin>0
            print('limit sample',n,'missing',b,branch,'K',K,'margin',margin)

if __name__=="__main__":
    extra()
    middle()
    interlaced()
    triple()
    pairs()
    for n in (12,60,120):
        mirror(n)
    print("Q289 GLM LOCAL checks PASS")
