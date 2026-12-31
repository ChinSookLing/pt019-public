"""R27. One replacement; optional small-dimensional controls from R26."""
from math import gcd,floor
from fractions import Fraction as F
from collections import Counter
from gate20 import unit
if not __debug__:raise RuntimeError('assertions required')

def speeds(n,x,w):
    return tuple(v for v in range(1,n) if v!=x)+(w,)

def pick(n,w,L,R):
    a=F(1,n)
    j=floor(w*L+a)
    l=max(L,(j+a)/w);r=min(R,(j+1-a)/w)
    if l<r:return (l+r)/2

def result(n,x,w,t,mode):
    V=speeds(n,x,w)
    assert 0<t<1
    a,d=t.numerator,t.denominator
    z=min(n*min(v*a%d,-v*a%d) for v in V)
    assert (z>d if mode=="positive" else z==d)
    return t,mode

def replace(n,x,w):
    if not all(type(i)==int for i in (n,x,w)) or not (1<=x<n<=w):raise ValueError
    if n==2:return result(n,x,w,F(1,2*w),'N2')
    a=F(1,n);h=n-x
    if 2*x>=n:
        if w%x:return result(n,x,w,F(1,x),'positive')
        m=w//x
        v,_=unit(0,1,x,h,n-1,h,Counter())
        if v>m*h:return result(n,x,w,a,'units')
        assert v<m*h
        k=pow(v,-1,x)
        L=(k-F(h,n*v))/x;R=F(k,x)
        return result(n,x,w,pick(n,w,L,R),'positive')
    if x==1:
        t=pick(n,w,a/2,a)
        if t:return result(n,x,w,t,'positive')
        assert (n,w)==(3,4)
        return result(n,x,w,F(1,6),'extra')
    for r in [1,-1]:
        v=n-1-((n-1-r)%x)
        lo=a/2;hi=F(h,n*v)
        L,R=sorted(((1-r*hi)/x,(1-r*lo)/x))
        t=pick(n,w,L,R)
        if t:return result(n,x,w,t,'positive')
    assert (n,x,w) in [(5,2,7),(6,2,9)]
    return result(n,x,w,a,'units')

def classify(V):
    """Full-week (positive components, isolated points) assigned to left anchors."""
    from gate26 import norm,rectangular
    n,U=norm(tuple(V));out=[]
    if n==2:return [(U[0],0,U[0])]
    for v in U:
        D=n*v
        def count(strict):
            return rectangular(v,[(n*w,w-v-int(w<v),D,D-2*v+1-int(w<v)-strict)
                                for w in U if w!=v])
        c=count(0);p=count(1)
        assert 0<=p<=c
        out.append((v,p,c-p))
    return out

def unitgate(V,x):
    """Sufficient union bound; modulus 2..N, no scan of candidate numerators."""
    V=tuple(V);n=len(V)+1
    if not (2<=x<=n and V and all(type(v)==int and v for v in V)):raise ValueError
    U=sorted(set(map(abs,V)))
    F0=[v for v in U if v%x==0]
    if not F0:return F(1,x),'base',()
    w=F0[0];m=w//x
    if any(not 1<=(F(v,w)%n)<=n-1 for v in F0):
        return None,'fixed',()
    rules=set()
    for v in U:
        if v%x==0:continue
        g=gcd(v,x);d=x//g
        for r in range((v-w)//(n*m)+1,(v+w-1)//(n*m)+1):
            if gcd(r,x)==g:
                rules.add((d,(r//g)*pow(v//g,-1,d)%d))
    rules=sorted(rules)
    def count(M):
        # All moduli divide x<=N. Prime factors found by trial division.
        y=M;p=2;pr=[]
        while p*p<=y:
            if y%p==0:
                pr.append(p)
                while y%p==0:y//=p
            p+=1
        if y>1:pr.append(y)
        return pr
    primes=count(x)
    def terms(d,b):
        items=[(1,d,b)]
        for p in primes:
            if d%p==0:continue
            items += [(-s,h*p,a+h*((-a*pow(h,-1,p))%p)) for s,h,a in items]
        return tuple(items)
    arrays=[terms(1,0)]+[terms(d,b) for d,b in rules]
    def pref(h):
        return sum((1 if i==0 else -1)*sum(s*((h-a)//d-(-a)//d) for s,d,a in A)
                   for i,A in enumerate(arrays))
    Z=pref(x-1)
    if Z<=0:return None,'OPEN',(Z,rules)
    l=0;r=x-1
    while r-l>1:
        a=(l+r)//2
        if pref(a)>pref(l):r=a
        else:l=a
    t=F(n*m*r-1,n*w)
    assert 0<t<1 and all(n*min(v*t%1,-v*t%1)>=1 for v in V)
    return t,'gate',(Z,rules)

def isolation(V):
    """Allocate simultaneous left/right contacts to the least speed on each side."""
    from gate26 import norm,rectangular
    N,U=norm(tuple(V))
    if N==2:return {(U[0],U[0]):U[0]}
    totals={}
    for v in U:
        for w in U:
            if w==v:continue
            g=gcd(v,w)
            if ((v+w)//g)%N:continue
            a=pow(v//g,-1,N);D=N*g
            tests=[(N*z,a*z-g-int(z<v),D,D-2*g+1-int(z<v)-int(z<w)) for z in U if z not in (v,w)]
            if g==1:
                t=int(all(B%P<s for A,B,P,s in tests))
            else:t=rectangular(g,tests)
            if t:totals[v,w]=t
    return totals
