"""PT-019 A00. Structural sufficient branches. Integer arithmetic. None means no claim."""
from fractions import Fraction as F
from math import gcd

def check(V,t):
    n=len(V)+1
    a,d=t.numerator,t.denominator
    return 0<a<d and all(d<=n*(a*v%d)<=(n-1)*d for v in V)

def order(P,v):
    return P//gcd(P,v)

def part(m,f):
    if min(m,f)<1:
        raise ValueError("positive arguments")
    rem=m
    while (g:=gcd(rem,f))>1:
        rem//=g
    return m//rem

def small_prime(n):
    # Called only on a divisor of j <= 2N, never on an arbitrary large speed.
    assert n>1
    d=2
    while d*d<=n:
        if n%d==0:
            return d
        d+=1
    return n

def floor_total(n,m,a,b):
    """sum floor((a*i+b)/m) for i in [0,n), by transposing the finite rectangle."""
    ans,sign=0,1
    while n:
        qa,a=divmod(a,m)
        qb,b=divmod(b,m)
        ans+=sign*(qa*n*(n-1)//2+qb*n)
        top=(a*(n-1)+b)//m
        if not top:
            break
        ans+=sign*n*top
        n,m,a,b=top,a,m,m-b+a-1
        sign=-sign
    return ans

def charge(n,s,P,v,width=1):
    # Floor difference for the open symmetric arc. Prefix [0,j).
    d=s.denominator
    mod=P*d
    a,b=(v*d)%mod,(v*s.numerator*P)%mod
    h=(width*mod-1)//n
    def count(j):
        return floor_total(j,mod,a,b+h)-floor_total(j,mod,a,b-h-1)
    return count

def reduce_H(n,J,Q):
    """Exact union for the selected prime-power or 2,3-smooth grid."""
    out={}
    for j in J:
        f=gcd(j,Q)
        e=j//f
        if e==1:
            continue
        for i in (1,2,3,4):
            if i%f or abs((2-i)*n*n+1)>=j*n:
                continue
            r=-pow(Q//f,-1,e)*(i//f)%e
            if i in out:
                u,d=out[i]
                assert (d%e==0 and u%e==r) or (e%d==0 and r%d==u)
                if e>=d:
                    continue
            out[i]=(r,e)
    return out

def select_P(n,M,J,b,x,y):
    R=order(M,b)
    L=R//part(R,6)
    if L!=1:
        for j in sorted(J):
            if (g:=gcd(L,j))>1:
                p=small_prime(g)
                return part(M,p),str(p),1
        return part(M,L),"free",1
    S=part(M,6)
    base=S//gcd(S,12)
    assert order(base,b)>6
    P=base
    for z,w in ((x,y),(y,x)):
        if (u:=order(P,z)) in (2,3):
            P//=u
            if order(P,w)==2:
                P//=2
            break
    assert order(P,b)>1
    return P,"smooth",base//P

def prep(V):
    if not V or any(type(v)!=int or v==0 for v in V):
        raise ValueError("nonempty tuple of nonzero integers required")
    n=len(V)+1
    g=gcd(*V)
    U=sorted(abs(v)//g for v in V)
    if n<36 or len(set(U))!=n-1:
        return None
    x,y,W=U[-3:]
    if W%n or n*x<=W or W*(y-x)>x*y or not (3*n-2)*x*y<2*W*(x+y)<4*(n-1)*x*y:
        return None
    A=2*n*n+1
    M=W//n
    J,Z,B=[],set(),[]
    for v in U[:-3]:
        if v==M or v*2==M:
            return None
        z=next((z for z in (W,x,y) if z%(n*v)==0),None)
        if z is None:
            return None
        if A*v<W:
            B.append(v)
        elif z==W:
            j=M//v
            assert 3<=j<=2*n
            J.append(j)
        else:
            assert z//(n*v) in (1,2)
            Z.add(z//n)
    if len(B)!=1:
        return None
    return n,g,F(A,n*W),M,x,y,B[0],J,sorted(Z)

def single(V):
    """A00 N>=36 variant. Makes at most one choice modulo 5 before bisection."""
    V=tuple(V)
    data=prep(V)
    if data is None:
        return None
    n,g,s,M,x,y,b,J,Z=data
    P,kind,cut=select_P(n,M,J,b,x,y)
    Q=M//P
    H=reduce_H(n,J,Q)
    mains=[x,y,b]
    c,stride=0,1
    m=sum(order(P,v)==5 for v in mains)
    if kind=="5" and m>=2:
        blocked={-2*pow(Q,-1,5)%5}
        for v in mains:
            if order(P,v)==5:
                # For k mod 5 the phase is v*s + a*k/5, with a a unit mod 5.
                a=v//(P//5)
                target=-5*v*s
                left=target-F(5,n)
                r=left.numerator//left.denominator+1
                if r<target+F(5,n):
                    blocked.add(r*pow(a,-1,5)%5)
        for r in sorted(blocked):
            if r==c:
                c+=1
        assert c<5 and c not in blocked
        stride=5
    T=P//stride
    s1=s+F(c,P)
    classes=[]
    for i,(r,e) in sorted(H.items()):
        assert P%e==0
        d=gcd(e,stride)
        if (r-c)%d:
            continue
        ext=e//d
        v=(r-c)//d*pow(stride//d,-1,ext)%ext
        classes.append((v,ext))
    if stride==5:
        assert len(classes)<=1 and all(e>=5 for r,e in classes)
    counters=[charge(n,s1,T,v) for v in mains]+[charge(n,s1,T,v,2) for v in Z]
    def credit(j):
        return j-sum(f(j) for f in counters)-sum((j+e-1-u)//e for u,e in classes)
    lo,hi=0,T
    left,right=0,credit(T)
    margin=right
    assert margin>0,(n,kind,cut,P,c,H,margin)
    count=0
    while hi-lo>1:
        mid=(hi+lo)//2
        val=credit(mid)
        if val>left:
            hi,right=mid,val
        else:
            lo,left=mid,val
        count+=1
    assert right-left==1 and count<=(T-1).bit_length()
    k=c+stride*lo
    t=(s+F(k,P))%1/g
    if not check(V,t):
        raise ArithmeticError("final certificate rejected")
    return t,dict(N=n,P=P,k=k,R=order(M,b),mode=kind,cut=cut,classes=H,
                  coarse=m,stride=stride,c=c,credit=margin,grid=T,steps=count)

# A universal six-index table for ANY modulus, without factoring large inputs.
SIGNS=(1,-1,11,-11,67,-67)
OTHERS=(1,-1,2,-2,3,-3)
def candidates(D):
    if D<2:
        raise ValueError("D >= 2")
    A=part(D,30)
    H=D//A
    inv=pow(A,-1,H)
    return tuple((a+A*((b-a)*inv%H))%D for a,b in zip(SIGNS,OTHERS))

def max_repeat(e):
    if e==2:
        return 6
    if e in (3,4,6):
        return 3
    if e in (5,8,10,12):
        return 2
    return 1

def budget(n,s,v,D):
    e=order(D,v)
    a,d=s.numerator,s.denominator
    r=min(a*v%d,-a*v%d)
    bad=n*r<d
    if e==1:
        return 6 if bad else 0
    if bad and n*(d-e*r)>=e*d:
        return 0
    count=(2*e+n-1)//n-int(bad)
    if e%2==0 and e<=n:
        count=min(1,count)
    return min(6,count*max_repeat(e))

def six(V,s,D):
    """No anchor hypothesis. Supplied s,D. Returns None outside the sufficient budget."""
    V=tuple(V)
    n=len(V)+1
    if n<3 or not all(type(v)==int and v for v in V) or type(D)!=int or D<2 or not isinstance(s,(int,F)):
        raise ValueError("N>=3, nonzero integer speeds, rational s, integer D>=2")
    s=F(s)
    cap=sum(budget(n,s,v,D) for v in V)
    if cap>5:
        return None
    for j,k in enumerate(candidates(D)[:cap+1],1):
        t=(s+F(k,D))%1
        if check(V,t):
            return t,dict(N=n,D=D,k=k,attempt=j,cap=cap)
    raise ArithmeticError("unit budget violated")

def half(V):
    """One input-derived choice for an anchor-free gate. Failure makes no negative claim."""
    V=tuple(V)
    n=len(V)+1
    if n<4 or not all(type(v)==int and v for v in V):
        return None
    g=gcd(*V)
    U=tuple(abs(v)//g for v in V)
    D=n//2
    A=min((u for u in U if u%D==0),default=None)
    if A is None:
        t=F(1,D*g)
        assert check(V,t)
        return t,dict(N=n,D=D,k=1,attempt=1,cap=0,A=None,g=g)
    ans=six(U,F(1,n*A),D)
    if ans is None:
        return None
    t,log=ans
    assert check(V,t/g)
    return t/g,dict(log,A=A,g=g)
