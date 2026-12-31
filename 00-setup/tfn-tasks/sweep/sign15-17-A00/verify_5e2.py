"""Exact checks on named inputs only. No floats, no outside dependencies."""
from fractions import Fraction as F
from itertools import combinations
from math import gcd
if not __debug__: raise RuntimeError('require assertions')
def norm(x): return min(x%1,(-x)%1)
def low(V,x): return min(norm(x*v) for v in V)
def fails(V,x,n): return [v for v in sorted(V) if norm(x*v)<F(1,n)]
def components(V,n):
    # Full closed interval intersection, not a sample grid.
    S=[(F(0),F(1))]
    for v in sorted(V):
        arcs=[(F(n*i+1,n*v),F(n*i+n-1,n*v)) for i in range(v)]
        T=[]; i=j=0
        while i<len(S) and j<len(arcs):
            a,b=S[i]; l,r=arcs[j]
            if max(a,l)<=min(b,r):T.append((max(a,l),min(b,r)))
            if b<=r:i+=1
            if r<=b:j+=1
        S=T
    return S
def exit_time(u,v,n):
    k=round(v*u)
    return (F(n*k-1,n*v),F(n*k+1,n*v))
def test_family(n,D):
    m=n-1; b=max(D); B=2*b
    V=(set(range(1,n))-D)|{2*h for h in D}
    C=V-{B}
    assert len(V)==m and m in C and B==max(V)
    for h in D:
        r=n-h
        assert 3*h>2*n and h<n and h%2==0
        assert not any(gcd(x,h)==1 for x in range(r,2*r+1))
    assert all(any(i in V-{v,w} and i+1 in V-{v,w} for i in range(1,6)) for v,w in combinations(V,2))
    pairs=[(a,b-a) for a in range(2,b,2) if a<=b-a and a in C and b-a in C]
    assert pairs
    assert components(V,n)==[(F(i,n),F(i,n)) for i in range(1,n) if gcd(i,n)==1]
    X=components(C,m)
    js=[i for i in range(1,b) if gcd(i,b)==1]
    assert len(X)==len(js)
    margin=F(1); maxnorm=F(0)
    for (l,r),j in zip(X,js):
        assert l<F(j,b)<r
        assert 2*j-F(1,n)<B*l<B*r<2*j+F(1,n)
        maxnorm=max(maxnorm,2*j-B*l,B*r-2*j)
        left,right=exit_time(F(j,b),B,n)
        assert left<l<r<right
        rho=F(1,4*n*B)
        cmin=F(1,n)-rho
        assert 2*j-cmin<B*l<B*r<2*j+cmin
        z=(4*pow(j,-1,b))%b
        assert z!=b-z and z%2==0 and 0<z<b
        rep=[(a,2) if a in C else (2*a,1) for a in (z,b-z)]
        assert sum(a*k for a,k in rep)==B
        for a,k in rep:
            assert a in C and norm(F(a*j,b))-a*max(F(j,b)-l,r-F(j,b))>F(3,n)
        tags=[]
        for sign,t in [(1,left),(-1,right)]:
            y=(sign*pow(j,-1,b))%b
            if y<n-b:y+=b
            blocked=fails(V,t,n)
            assert y>2*(n-b) and y in blocked and all(v%2 for v in blocked)
            assert norm(y*t)==(1-F(y,2*n))/b
            margin=min(margin,F(1,n)-norm(y*t))
            new_t=t+sign*rho/B
            assert norm(y*new_t)<cmin-2*rho
            tags.append(blocked)
        assert set(tags[0]).isdisjoint(tags[1])
        if n==14 and j==1:print('N14 j=1 X',l,r,'exits',left,right,'blocked',tags)
    assert margin>=F(1,2*n*b)
    assert maxnorm<=F(2*(n-b-1),m*(2*(n-b)+1))
    back=F(1,m)
    assert low(V-{m},back)>=back and exit_time(back,m,n)[0]==F(1,n)
    assert low(V,F(1,n))==F(1,n)
    print('family',n,sorted(D),'X components',len(X),'max ||Bu||',maxnorm,'min exit deficit on chosen rows',margin,'delete',m,'back',F(1,n))
def peak(V):
    # Opposite slopes at a peak or a half-turn. Keep the first peak in [0,1/2].
    S={u+v for u in V for v in V}
    return max((F(min(min(a*v%d,-a*v%d) for v in V),d),-F(a,d))
                for d in S for a in range(1,d//2+1) if gcd(a,d)==1)
def lift(n,V,x):
    m=n-1; B=max(V); M=low(V,x); D=x.denominator
    assert F(1,n)<=M<F(1,m) and D>=2*n-1 and B<=2*n
    j=int(M*D); l=D-j*m
    assert 1<=l<=3
    active={v for v in V if norm(v*x)==M}
    assert {(v*x)%1 for v in active}=={M,1-M}
    if D==2*n-1 and {1,2*n}<=active:
        v=2*m
        assert x==F(2,D) and active=={1,2*m,2*n}
        u=F(1,m)
    else:
        assert len(active)==2
        v,w=sorted(active)
        s=1 if w*x%1==M else -1
        u=x+s*F(l,m*D*w)
    C=V-{v}
    assert low(C,u)>=F(1,m)
    assert all(int(c*x)==int(c*u) for c in C)
    t=u if norm(v*u)>=F(1,n) else next(t for t in exit_time(u,v,n) if min(x,u)<=t<=max(x,u))
    assert low(V,t)>=F(1,n)
    print('peak shift',n,x,'active',sorted(active),'delete',v,'u',u,'result',t,'min',low(V,t))
for n,D in [(14,{12}),(20,{18}),(26,{24}),(74,{70,72})]:
    test_family(n,D)
for n in (12,14,20,74):
    m=n-1; V=set(range(1,n))
    assert low(V-{m},F(1,m))==F(1,m)
    assert F(1,n)==exit_time(F(1,m),m,n)[0] and low(V,F(1,n))==F(1,n)
    print('standard',n,F(1,n))
for n in (12,20,100,500):
    m=n-1; B=n*n-1; j=1+n//2*m; ell=-1+(n//2-2)*m
    V={n*i for i in range(1,n-3)}|{B,j,ell}
    u=F(1,m); z=F(n//2-1,n)
    assert [fails(V,t,n) for t in exit_time(u,B,n)]==[[j],[ell]]
    assert all(low(V,u+sign*3*z)==u for sign in (-1,1))
    print('PEEL',n,'third step both min',u)
Vs=[set(range(1,11))|{22},(set(range(1,12))-{10})|{20}]
for V in Vs:
    M,x=peak(V)
    assert M==F(2,23)
    lift(12,V,-x)
special=set(range(1,10))|{22,24}
assert low(special,F(2,23))==F(2,23)
lift(12,special,F(2,23))
print('special local peak only. global max',peak(special)[0])
print('5E-2 TEST OK')
