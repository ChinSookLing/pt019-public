"""Integer directions and rational lifts. No external packages or random choices."""
from fractions import Fraction as F
from math import floor,gcd,lcm,prod,factorial,isqrt
from itertools import combinations
from linear import inv, mult, trans, dot
from decide import accept,decide,basis,search,fresh

def check(ok):
    if not ok: raise ValueError('failed exact check')

def harmonic(n):
    return sum((F(1,i) for i in range(1,n+1)),F(0))

def bounds(N):
    # strict sum bounds. B2sq is the exact square of a real bound
    n=N-1;d=n-1;h=harmonic(2*n)
    a=[F(0)]+[max(F(4,k),F(2,h))*F(k,N*(N-k))**2 for k in range(1,d+1)]
    inc=[y-x for x,y in zip(a,a[1:])]
    check(inc==sorted(inc) and min(inc)>0)
    v=F(4**d,prod(inc))
    b0=(N*(N-1)//2)**d
    b1=factorial(N)*factorial(N-1)//2
    return b0,b1,v,min(b0-1,b1-1,isqrt((v.numerator-1)//v.denominator))

def null(A,n):
    # return rational row basis of kernel of A
    mat=[list(map(F,r)) for r in A]
    piv=[]
    for col in range(n):
        i=len(piv)
        j=next((a for a in range(i,len(mat)) if mat[a][col]),None)
        if j is None:continue
        piv.append(col)
        mat[i],mat[j]=mat[j],mat[i]
        p=mat[i][col]
        mat[i]=[t/p for t in mat[i]]
        for j in range(len(mat)):
            if j!=i and mat[j][col]:
                p=mat[j][col]
                mat[j]=[x-p*y for x,y in zip(mat[j],mat[i])]
    out=[]
    for col in range(n):
        if col not in piv:
            z=[0]*n;z[col]=1
            for i,t in enumerate(piv):z[t]=-mat[i][col]
            den=lcm(*(v.denominator for v in z))
            out.append(tuple(int(x*den) for x in z))
    return out

def possible(u,orth,rho):
    D=lcm(*u)*rho.denominator
    R=D*rho.numerator//rho.denominator
    n=len(u)
    B,K=basis(u,D)
    A=tuple(tuple(2*a for a in r) for r in B)+tuple(tuple(-2*a for a in r) for r in B)
    b=(2*R+1,)*(2*n)
    for w in orth:
        row=tuple(-2*v for v in mult(trans(B),w))
        z,neg=search(A+(row,),b+(-1,),fresh())
        if z is None:continue
        t=dot(K,z)%D
        r=mult(B,z)
        m=tuple((t*v-e)//D for v,e in zip(u,r))
        check(max(abs(x) for x in r)<=R and dot(w,m)!=0 and
            all(a*D+e==t*v for a,e,v in zip(m,r,u)))
        return F(t,D),m
    return None

def next_direction(u,cols):
    orth=null([u]+cols,len(u))
    if not orth:return None
    W=max(u)
    lo=F(0);hi=F(1)
    while hi-lo>=F(1,4*W*W):
        mid=(hi+lo)/2
        if possible(u,orth,mid) is None:lo=mid
        else:hi=mid
    rho=((lo+hi)/2).limit_denominator(2*W)
    check(lo<rho<=hi)
    a,m=possible(u,orth,rho)
    check(max(abs(a*v-x) for v,x in zip(u,m))==rho)
    return a,m,rho

def successive(u):
    cols=[]
    for j in range(len(u)-1):
        a,m,r=next_direction(u,cols)
        cols.append(m)
        yield a,m,r

def compress(u,cols):
    # move in the positive cone until k+1 independent constraints are tight
    A=trans([u]+cols);d=len(cols)+1
    c=[F(1,min(u))]+[F(0)]*(d-1)
    for _ in range(d):
        y=mult(A,c)
        check(min(y)==1)
        dirs=null([r for r,v in zip(A,y) if v==1],d)
        if not dirs:break
        h=dirs[0]
        slope=mult(A,h)
        if min(slope)>=0:
            h=tuple(-v for v in h)
            slope=tuple(-v for v in slope)
        t=min((v-1)/(-s) for v,s in zip(y,slope) if s<0)
        check(t>0)
        c=[v+t*x for v,x in zip(c,h)]
    check(not dirs and y.count(1)>=d)
    q=lcm(*(x.denominator for x in c))
    w=tuple(int(x*q) for x in y)
    return tuple(int(x*q) for x in c),w

def cosh_lower(x,k):
    # relative error <= 1/(4k), using ratio of consecutive even terms
    val=term=F(1);j=0
    while True:
        ratio=(x*x)/((j+1)*(j+2))
        if ratio<=F(1,2) and 8*k*term*ratio<=val:return val
        term*=ratio
        val+=term
        j+=2

def nearest(c):
    return [floor(x+F(1,2)) for x in c]

def balanced(c,err,R):
    k=len(c);n=len(err[0]);h=harmonic(2*n)
    check(h*sum(max(map(abs,e))**2 for e in err)<=2*R**2)
    theta=2*h/R
    z=[F(0)]*n;p=[]
    for x,e in zip(c,err):
        candidates=[]
        for r in {floor(x),-floor(-x)}:
            v=[zi+(x-r)*ei for zi,ei in zip(z,e)]
            cost=sum(cosh_lower(theta*xi,k) for xi in v)
            candidates.append((cost,r,v))
        _,r,z=min(candidates)
        p.append(r)
    check(max(map(abs,z))<R)
    return p

def lift(u,steps,solver=decide):
    # caller supplies independent (alpha,m) directions. u distinct, positive, primitive
    u=tuple(u);n=len(u);N=n+1;k=len(steps)
    check(1<=k<n and len(set(u))==n and min(u)>0 and gcd(*u)==1)
    alpha=[F(a) for a,m in steps]
    cols=[tuple(m) for a,m in steps]
    check(all(type(x)==int for m in cols for x in m))
    check(len(null([u]+cols,n))==n-k-1)
    err=[tuple(a*v-b for v,b in zip(u,m)) for a,m in zip(alpha,cols)]
    R=F(1,N-k)-F(1,N)
    row=max(sum(map(abs,t)) for t in trans(err))
    S=sum(max(map(abs,t))**2 for t in err)
    if row<=2*R:mode='row'
    elif harmonic(2*n)*S<=2*R**2:mode='balanced'
    else:return None
    C,w=compress(u,cols)
    V=tuple(sorted(set(w)))
    check(len(V)<=n-k)
    if len(V)==1:s=F(1,2*V[0])
    else:
        s,cert,_=solver(V)
        if s is None:return dict(mode=mode,sub=V,cert=cert)
    check(accept(w,s,1,N-k))
    c=[s*x for x in C[1:]]
    p=nearest(c) if mode=='row' else balanced(c,err,R)
    def time(p):return (s*C[0]+sum((x-r)*a for x,r,a in zip(c,p,alpha)))%1
    t=time(p)
    check(accept(u,t,1,N))
    return dict(mode=mode,sub=V,s=s,t=t,nearest=time(nearest(c)),p=p)
