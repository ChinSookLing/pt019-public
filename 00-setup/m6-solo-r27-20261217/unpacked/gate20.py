"""PT-019 R20. Fixed reduced denominator or all child times. No external packages."""
from math import gcd,ceil,floor
from fractions import Fraction as F
from linear import LP,inv,mult,trans,dot
from lll20 import lll
if not __debug__:raise RuntimeError("assertions required")

def holes(h,w,blocks):
    # Indicator of numbers n on which h+w*n is nonzero mod every block.
    terms=[(1,0,1)]
    for b in blocks:
        terms+= [(-s,(-h*pow(w,-1,d*b))%(d*b),d*b) for s,_,d in terms]
    def count(a,b):
        return sum(s*((b-r)//d-(a-1-r)//d) for s,r,d in terms)
    return count

def unit(h,w,D,lo,hi,target,stats):
    """Nearest allowed integer, tie to smaller. None yields an obstruction."""
    stats['calls']+=1
    if lo>hi:return None,()
    if gcd(h,w,D)>1:return None,()
    blocks=[]
    while True:
        mid=max(lo,min(hi,ceil(target-F(1,2))))
        if not blocks:
            k=mid
        else:
            count=holes(h,w,blocks)
            def band(r):return count(max(lo,mid-r),min(hi,mid+r))
            a,b=0,1
            while not band(b):
                if mid-b<=lo and mid+b>=hi:return None,tuple(blocks)
                a,b=b,b*2
            while b>a+1:
                t=(a+b)//2
                if band(t):b=t
                else:a=t
            k=min((j for j in (mid-b,mid+b) if lo<=j<=hi and count(j,j)),
                  key=lambda j:(abs(j-target),j))
        g=gcd(h+w*k,D)
        stats['gcd_tests']+=1
        if g==1:return k,None
        assert gcd(g,w)==1
        for i,c in enumerate(blocks):
            e=gcd(g,c)
            if e>1:
                assert e<c
                blocks[i]=e
                stats['refines']+=1
                break
        else:
            blocks.append(g)
            stats['adds']+=1
        stats['blocks']=max(stats['blocks'],len(blocks))

def data(V,A,d):
    if len(V)!=len(A) or not V or any(type(x)!=int or x<1 for x in (*V,*A)):
        raise ValueError('positive paired speeds required')
    if d is not None and (type(d)!=int or d<2):raise ValueError('denominator >=2')
    n=len(V)+1
    X=sorted(set(A));p=len(X);q=p+1
    k=p+int(d is not None)
    # z = one lap for each different child speed, optionally followed by b
    M={}
    def add(terms,y):
        r=[0]*k
        for i,a in terms:r[i]+=a
        g=gcd(*r) or 1
        r=tuple(a//g for a in r)
        if any(r) or y<0:M[r]=min(M.get(r,y//g),y//g)
    mn=[min(v for v,a in zip(V,A) if a==x) for x in X]
    mx=[max(v for v,a in zip(V,A) if a==x) for x in X]
    for i,x in enumerate(X):
        add([(i,-1)],0);add([(i,1)],x-1)
        for j,y in enumerate(X):
            v,w=mn[i],mx[j]
            add([(i,n*w),(j,-n*v)],(n-1)*v-w)
            if d is None:add([(i,q*y),(j,-q*x)],(q-1)*x-y)
        if d is not None:
            add([(i,q*d),(p,-q*x)],-d)
            add([(i,-q*d),(p,q*x)],(q-1)*d)
    weights=(0,)*p
    if d is not None:
        weights+=(1,)
        add([(p,-1)],-1);add([(p,1)],d-1)
    return tuple(tuple(2*a for a in r) for r in M),tuple(2*t+1 for t in M.values()),weights

def fresh():
    return dict(nodes=0,splits=0,width=0,internal=0,rounded=0,calls=0,gcd_tests=0,
                adds=0,refines=0,blocks=0,lines=0,dead=0,depth=0)
def ordered(l,u,p):
    p=min(u,max(p,l))
    if l<=u:yield p
    for r in range(1,max(p-l,u-p)+1):
        if p-r>=l:yield p-r
        if p+r<=u:yield p+r

def search(A,b,w,h,D,st,depth=0):
    n=len(w);m=len(A)
    st['nodes']+=1
    st['depth']=max(depth,st['depth'])
    if gcd(h,D,*w)>1:
        st['dead']+=1
        return None,('gcd',)
    if n==1:
        st['lines']+=1
        if any(not x and y<0 for (x,),y in zip(A,b)):return None,('line',())
        lo=max(ceil(F(y,x)) for (x,),y in zip(A,b) if x<0)
        hi=min(y//x for (x,),y in zip(A,b) if x>0)
        k,B=unit(h,w[0],D,lo,hi,F(lo+hi,2),st)
        if k is None:return None,('line',B)
        return (k,),None
    P=LP(A,b)
    if P.empty is not None:return None,('void',P.empty)
    sums=[F(0)]*n
    for i,(r,t) in enumerate(zip(A,b)):
        v,x,y=P.maximize(tuple(-a for a in r))
        if t+v<=0:
            z=list(y);z[i]+=1
            return None,('void',z)
        sums=[a+c for a,c in zip(sums,x)]
    c=[z/m for z in sums]
    C=[tuple(a/(t-dot(r,c)) for a in r) for r,t in zip(A,b)]
    U,mu=lll(C) # columns
    Z=inv(trans(U));center=mult(Z,c)
    a=mult(U,w)
    gs=[D]
    for e in a:gs.append(gcd(gs[-1],e))
    y=[0]*n;partial=h
    for i in reversed(range(n)):
        goal=center[i]+sum(mu[j][i]*(center[j]-y[j]) for j in range(i+1,n))
        # A complete residue interval in each direction always suffices.
        base=floor(goal)
        k,_=unit(partial,a[i],gs[i],base-gs[i],base+gs[i]+1,goal,st)
        assert k is not None
        y[i]=k
        partial+=a[i]*k
    assert gcd(D,partial)==1
    z=mult(trans(U),y)
    if all(dot(r,z)<=t for r,t in zip(A,b)):
        st['rounded']+=1
        return z,None
    _,_,low=P.maximize(tuple(-t for t in Z[-1]))
    _,_,high=P.maximize(Z[-1])
    l=ceil(-dot(low,b));u=floor(dot(high,b))
    st['splits']+=1
    st['width']=max(st['width'],u-l+1)
    A2=tuple(mult(U,r) for r in A)
    front=tuple(r[:-1] for r in A2)
    kids={}
    for k in ordered(l,u,y[-1]):
        st['internal']+=1
        b2=tuple(t-r[-1]*k for r,t in zip(A2,b))
        x,cert=search(front,b2,a[:-1],h+a[-1]*k,D,st,depth+1)
        if x is not None:return mult(trans(U),x+(k,)),None
        kids[k]=cert
    return None,('split',U,low,high,kids)

def safe(V,t,n):
    a,D=t.numerator,t.denominator
    return 0<a<D and all(n*min(a*v%D,-a*v%D)>=D for v in V)

def solve(V,A,d=None):
    """Solve exactly the common-lap specification. D=None allows any child time."""
    V=tuple(V);A=tuple(A)
    rows,b,w=data(V,A,d)
    stats=fresh()
    z,proof=search(rows,b,w,0,d or 1,stats)
    if z is None:return dict(empty=proof,stats=stats)
    n=len(V)+1;X=sorted(set(A));q=len(X)+1
    s=F(z[-1],d) if d else max(F(q*j+1,q*x) for x,j in zip(X,z))
    J=tuple(a*s.numerator//s.denominator for a in A)
    assert all(j==z[X.index(x)] for x,j in zip(A,J))
    t=max(F(n*j+1,n*v) for j,v in zip(J,V))
    right=min(F(n*j+n-1,n*v) for j,v in zip(J,V))
    assert (not d or s.denominator==d) and safe(A,s,q)
    assert t<=right and safe(V,t%1,n) and all(floor(v*t)==j for v,j in zip(V,J))
    return dict(s=s,t=t%1,left=t,J=J,right=right,stats=stats)


def interval(A,J):
    q=len(set(A))+1
    return (max(F(q*j+1,q*a) for a,j in zip(A,J)),
            min(F(q*j+q-1,q*a) for a,j in zip(A,J)))

def spectrum(V,A):
    """A yes plus a single dyadic decision separates finite from cofinite."""
    r=solve(V,A)
    if 'empty' in r:return dict(kind='empty',free=r)
    q=len(set(A))+1;M=max(A)
    L=2*q*M*M
    D=1<<L.bit_length()
    if interval(A,r['J'])[0]<interval(A,r['J'])[1]:
        return dict(kind='cofinite',free=r)
    test=solve(V,A,D)
    if 'empty' in test:return dict(kind='finite',free=r,D=D,dyadic=test)
    a,b=interval(A,test['J'])
    assert a<b
    return dict(kind='cofinite',free=r,D=D,dyadic=test)

def extend(V,A,positive,d):
    """Single compatible child interval with positive length; no new lattice call."""
    assert type(d)==int and d>=2
    q=len(set(A))+1
    l,u=interval(A,positive['J'])
    assert l<u
    st=fresh()
    b,_=unit(0,1,d,ceil(l*d),floor(u*d),d*(l+u)/2,st)
    if b is None:
        assert d<49*q*q*max(A)**4
        return None
    s=F(b,d)
    assert s.denominator==d and safe(A,s,q)
    assert tuple(floor(a*s) for a in A)==tuple(positive['J'])
    assert safe(V,positive['t'],len(V)+1)
    return s

