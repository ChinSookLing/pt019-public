"""General rational-distance decision and exact lift. Standard library only."""
from fractions import Fraction as F
from math import gcd,lcm,floor,ceil
from linear import dot,mult,trans,inv,LP

def basis(u,D):
    # Columns of {r: r = k*u mod D}. Also return a lift for each column.
    g=D;B=[];K=[]
    for i,v in enumerate(u):
        h=gcd(g,v)
        a=g//h
        k=(D//g)*pow(v//h,-1,a) if a!=1 else 0
        K.append(k)
        B.append((0,)*i+(D//a,)+tuple(k*x%D for x in u[i+1:]))
        g=h
    return trans(B),tuple(K)

def lll(A):
    # A rational matrix, columns are independent. U returned as a list of columns.
    B=trans(A);n=len(B)
    U=[tuple(int(i==j) for i in range(n)) for j in range(n)]
    mu=[[F(0)]*n for _ in range(n)]
    norms=[]
    for i in range(n):
        for j in range(i+1):
            q=F(dot(B[i],B[j]))-sum(mu[i][k]*mu[j][k]*norms[k] for k in range(j))
            if j<i:mu[i][j]=q/norms[j]
            else:norms.append(q)
    k=1
    while k<n:
        for j in reversed(range(k)):
            r=floor(mu[k][j]+F(1,2))
            if r:
                U[k]=tuple(a-r*b for a,b in zip(U[k],U[j]))
                for t in range(j):mu[k][t]-=r*mu[j][t]
                mu[k][j]-=r
        u=mu[k][k-1];x=norms[k-1];y=norms[k];z=y+u*u*x
        if z>=F(3,4)*x:k+=1;continue
        U[k-1],U[k]=U[k],U[k-1]
        for j in range(k-1):mu[k][j],mu[k-1][j]=mu[k-1][j],mu[k][j]
        v=u*x/z;mu[k][k-1]=v
        norms[k-1],norms[k]=z,x*y/z
        for j in range(k+1,n):
            t=mu[j][k]
            mu[j][k]=mu[j][k-1]-u*t
            mu[j][k-1]=t+v*mu[j][k]
        k=max(1,k-1)
    return U,mu

def inside(A,b,x):
    return all(dot(r,x)<=s for r,s in zip(A,b))
def nearest(C,center):
    U,mu=lll(C)
    Z=inv(trans(U))
    y=mult(Z,center)
    n=len(y);p=[0]*n
    for i in reversed(range(n)):
        p[i]=floor(y[i]+sum(mu[j][i]*(y[j]-p[j]) for j in range(i+1,n))+F(1,2))
    return mult(trans(U),p),U,Z[-1],p[-1]

def slice_rows(A,b,U,k):
    T=[mult(U,r) for r in A]
    return tuple(r[:-1] for r in T),tuple(a-r[-1]*k for a,r in zip(b,T))

def centered(lo,hi,peak):
    if lo>hi:return
    base=max(lo,min(hi,peak))
    yield base
    for j in range(1,max(base-lo,hi-base)+1):
        if base-j>=lo:yield base-j
        if base+j<=hi:yield base+j

def search(A,b,stats,root=None):
    d=len(A[0]);m=len(A)
    stats['nodes']+=1
    if d==0:
        if min(b)>0:return (),None
        return None,('void',tuple(int(j==b.index(min(b))) for j in range(m)))
    if d==1:
        low=max((F(y,r[0]),i) for i,(r,y) in enumerate(zip(A,b)) if r[0]<0)
        high=min((F(y,r[0]),i) for i,(r,y) in enumerate(zip(A,b)) if r[0]>0)
        if all(y>=0 for r,y in zip(A,b) if not r[0]) and ceil(low[0])<=floor(high[0]):
            return (ceil(low[0]),),None
        return None,('line',)
    if root is not None:
        B,L,H=root
        center=mult(inv(B),[F(l+h,2) for l,h in zip(L,H)])
        C=[tuple(F(2*a,h-l+1) for a in r) for r,l,h in zip(B,L,H)]
    else:
        P=LP(A,b)
        if P.empty is not None:return None,('void',P.empty)
        sums=[F(0)]*d
        for idx,(r,s) in enumerate(zip(A,b)):
            val,pt,dual=P.maximize(tuple(-t for t in r))
            if val+s<=0:
                return None,('flat',dual,idx)
            for j,x in enumerate(pt):sums[j]+=x
        center=tuple(s/m for s in sums)
        C=[]
        for r,s in zip(A,b):
            slack=s-dot(r,center)
            C.append(tuple(a/slack for a in r))
    x,U,last,peak=nearest(C,center)
    if inside(A,b,x):return x,None
    if root is not None:
        # Optimize last.x over the expanded box using the inverse basis.
        h=mult(trans(inv(B)),last)
        rad=sum(abs(v)*F(hh-ll+1,2) for v,ll,hh in zip(h,L,H))
        mid=dot(last,center)
        lo,hi=ceil(mid-rad),floor(mid+rad)
        low=tuple(max(F(0),-v)/2 for v in h)+tuple(max(F(0),v)/2 for v in h)
        high=tuple(max(F(0),v)/2 for v in h)+tuple(max(F(0),-v)/2 for v in h)
    else:
        a,_,low=P.maximize(tuple(-v for v in last))
        c,_,high=P.maximize(last)
        lo,hi=ceil(-a),floor(c)
    stats['splits']+=1
    stats['maxwidth']=max(stats['maxwidth'],hi-lo+1)
    if max(hi-lo,0)**2>m**3*d*2**(d-1):raise ArithmeticError("width invariant")
    kids={}
    for k in centered(lo,hi,peak):
        H2,b2=slice_rows(A,b,U,k)
        y,cert=search(H2,b2,stats)
        if y is not None:
            x=mult(trans(U),y+(k,))
            if not inside(A,b,x):raise ArithmeticError("lift")
            return x,None
        kids[k]=cert
    return None,('split',U,low,high,kids)

def box(u,D,L,H,stats):
    B,K=basis(u,D)
    A=tuple(tuple(2*a for a in r) for r in B)+tuple(tuple(-2*a for a in r) for r in B)
    b=tuple(2*h+1 for h in H)+tuple(1-2*l for l in L)
    z,no=search(A,b,stats,(B,L,H))
    if z is None:return None,no
    k=dot(K,z)%D
    r=mult(B,z)
    if not all(l<=a<=h and (a-k*v)%D==0 for a,v,l,h in zip(r,u,L,H)):
        raise ArithmeticError('box witness')
    return (k,r),None

def fresh():
    return dict(nodes=0,splits=0,maxwidth=0)
def normal(V):
    if not V or any(type(v)!=int or v==0 for v in V):raise ValueError('nonzero integer speeds')
    g=gcd(*V)
    return g,tuple(sorted({abs(v)//g for v in V}))
def accept(V,t,p,q):
    a,D=t.numerator,t.denominator
    return 0<a<D and all(q*min(a*v%D,-a*v%D)>=p*D for v in V)
def recover(V,t):
    # Peak in the cell containing t, using the original speeds.
    u=tuple(map(abs,V))
    f=tuple((v*t)//1 for v in u)
    best=None
    for i,v in enumerate(u):
        for j,w in enumerate(u):
            value=F(v*(f[j]+1)-w*f[i],v+w)
            if best is None or value<best:
                best=value
                x=F(f[i]+f[j]+1,v+w)
    if not accept(V,x,best.numerator,best.denominator):raise ArithmeticError("peak")
    return x
def decide(V,p=1,q=None):
    V=tuple(V);g,u=normal(V)
    if q is None:q=len(V)+1
    if type(p)!=int or type(q)!=int or not 0<2*p<=q:raise ValueError('0<p/q<=1/2')
    stats=fresh();W=max(u);D=2*q*W*W;l=2*p*W*W-W//2
    hit,cert=box(u,D,(l,)*len(u),(D-l,)*len(u),stats)
    if hit is None:return None,cert,stats
    t=recover(V,F(hit[0],g*D))
    if not accept(V,t,p,q):raise ArithmeticError('positive')
    return t,None,stats
