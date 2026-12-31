"""PT-019 R61-E constructive transcription. No sample driver.

A caller may supply a single N and a single i<j, sign, b and h to
counter(N,i,j,sign,b,h). b is the folded value, h is positive.
For parameter access use g = geometry(N,i,j,sign), then g.allowed().
This file does not test or search choices of N, D, a, b, h or child windows.
All input indices are one-based. Use normal assertions, not python -O.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from math import factorial, gcd, prod, lcm

def norm(x):
    return abs(x-round(x))

def fold(x,D):
    return min(x%D,(-x)%D)

def bound(z,D,N):
    g=gcd(z,D)
    return g*((D-1)//(N*g))

def triples(q):
    def cyc(k):
        return (k-1)%q+1
    return sorted({tuple(sorted(cyc(k+t) for t in offsets))
                   for k in range(1,q+1)
                   for offsets in ((0,1,3),(0,4,8))})

def construct(N):
    assert __debug__ and isinstance(N,int) and N>=13
    I=range(1,N)
    J=1024*N**2
    fact=factorial(4*N)
    K=J**3*fact
    blocks={T:1+no*K for no,T in enumerate(triples(N-1),1)}
    assert len(blocks)<=2*(N-1)
    # Incremental CRT, with F as the initial modulus.
    R={i:int(i!=1) for i in I}
    M=fact
    for T,P in blocks.items():
        inv=pow(M,-1,P)
        for i in I:
            target=J**T.index(i) if i in T else 0
            R[i]+=M*((target-R[i])*inv%P)
        M*=P
    assert min(R.values())>0
    A={i:2*N+2*i+1 for i in I}
    delta=[]
    for i in (1,3,5):
        u=R[i]
        while (g:=gcd(u,M))!=1:
            u//=g
        if u>1:
            R[i+1]+=M*((1-R[i+1])*pow(M,-1,u)%u)
        assert (R[i+1]-1)%u==0
        delta.append(A[i+1]*R[i]-A[i]*R[i+1])
    assert all(delta)
    U=1024*N**3*(1+max(R.values()))*abs(prod(delta))
    V={i:M*U*A[i]+R[i] for i in I}
    assert all(V[i]<V[i+1] for i in range(1,N-1))
    assert gcd(*V.values())==1
    for T,P in blocks.items():
        assert all(V[i]%P==(J**T.index(i) if i in T else 0) for i in I)
    return V,blocks,M*U

@dataclass
class Geometry:
    N:int
    V:dict
    blocks:dict
    scale:int
    D:int
    z0:int
    outer:dict
    Z:tuple

    def allowed(self):
        return tuple(z for z in self.Z if z>2*bound(z,self.D,self.N))

def geometry(N,i,j,sign):
    assert 1<=i<j<N and sign in (-1,1)
    V,blocks,scale=construct(N)
    D=V[j]+sign*V[i]
    assert D>N and all(gcd(v,D)>1 and v%D for v in V.values())
    outside={T:P for T,P in blocks.items() if i not in T and j not in T}
    z0=fold(V[i],D)
    outer={k:fold(v,D) for k,v in V.items() if k not in (i,j)}
    Z=tuple(sorted({z0,*outer.values()}))
    assert z0==fold(V[j],D) and len(Z)==N-2 and min(Z)*2*N>D
    periods={z:D//gcd(z,D) for z in Z}
    assert all(lcm(*(periods[w] for w in Z if w!=z))==D for z in Z)
    g=Geometry(N,V,outside,scale,D,z0,outer,Z)
    assert g.allowed()
    return g

def digit_lift(J,P,xi):
    """Simultaneous target adjustment for three unsigned coordinates."""
    assert P>J**3 and len(xi)==3
    digits=[int((x%1)*J) for x in xi]
    numerator=digits[0]*J**2+digits[1]*J+digits[2]
    t=round(F(P*numerator,J**3))
    assert all(norm(F(J**i*t,P)-xi[i])<F(3,2*J) for i in range(3))
    return t

def approximate(g,target):
    """Lemma (8). The triple correction only targets one row at a time."""
    D,V,z0=g.D,g.V,g.z0
    J=1024*g.N**2
    m=gcd(z0,D)
    tau=D//m
    assert tau*4*g.N>J**3
    p=round(target[z0]*tau)*pow(z0//m,-1,tau)%tau
    for k,z in g.outer.items():
        T=next(T for T in g.blocks if k in T)
        P=g.blocks[T]
        assert D%P==0
        correction=[F(0),F(0),F(0)]
        sign=1 if V[k]%D==z else -1
        assert (z-sign*V[k])%D==0
        correction[T.index(k)]=sign*(target[z]-F(z*p,D))
        t=digit_lift(J,P,correction)
        p=(p+t*(D//P))%D
    assert all(norm(F(z*p,D)-target[z])<F(1,512*g.N) for z in g.Z)
    return p

def place_three(R,X=None):
    if X is None:
        a=(1+R%1)/3
        assert F(1,3)<=a<=F(2,3)
        row=(a,a,a)
    else:
        a=(F(1,2)+(R-X-F(1,2))%1)/2
        assert F(1,4)<=a<=F(3,4)
        row=(X,a,a)
    assert (sum(row)-R)%1==0
    return row

def three(g,b,tau0):
    """Three child times adding to tau0 modulo one. tau0 must be rational."""
    D,N,Z=g.D,g.N,g.Z
    assert b in g.allowed() and isinstance(tau0,F) and 0<=tau0<1
    Y=tuple(z for z in Z if z!=b)
    pairs=tuple((Y[2*i],Y[2*i+1]) for i in range(3))
    n=D*tau0//1-1
    lam=(1+(D*tau0)%1)/3
    assert F(1,3)<=lam<F(2,3)
    X=[{}, {}, {}]
    for z in Z:
        R=F(z*(2*n+3),2*D)
        if z==b:
            row=place_three(R)
        else:
            slot=0
            value=F(1,2)
            for col,(r,s) in enumerate(pairs):
                if z==r or z==s:
                    slot=col
                    value=(1 if z==r else -1)*(F(63,64*N)+F(z,2*D))
            row=list(place_three(R,value))
            row[slot],row[0]=row[0],row[slot]
        for col in range(3):
            X[col][z]=row[col]
    p=[approximate(g,{z:x[z]-F(z,2*D) for z in Z}) for x in X[:2]]
    p.append((n-sum(p))%D)
    u=tuple((k+lam)/D for k in p)
    assert (sum(u)-tau0)%1==0
    for x,k in zip(X,p):
        assert all(norm(F(z*(2*k+1),2*D)-x[z])<F(1,128*N) for z in Z)
    return u,pairs

def verify_three(g,b,tau0,u,pairs):
    """No approximation calls. Direct rational and integer acceptance."""
    N,D,Z=g.N,g.D,g.Z
    assert len(u)==len(pairs)==3 and (sum(u)-tau0)%1==0
    assert b in Z and b>2*bound(b,D,N)
    C=len(Z)+1
    for t,(r,s) in zip(u,pairs):
        p=D*t//1
        assert 0<t<1 and p<D*t<p+1 and {r,s}<=set(Z)-{b} and r!=s
        assert all(C*norm(z*t)>1 for z in Z)
        assert all(N*fold(b*k,D)>D for k in (p,p+1))
        assert N*fold(r*p,D)<D and N*fold(s*(p+1),D)<D
        assert all(any(N*fold(v*k,D)<D for v in g.V.values()) for k in (p,p+1))
        assert all((C-1)*norm(F(z*(2*p+1),2*D))>1 for z in Z)

def counter(N,i,j,sign,b,h):
    """Return the three-point certificate and a failing child for one fixed h."""
    assert __debug__ and isinstance(h,int) and h>0
    g=geometry(N,i,j,sign)
    tau0=F(1,2*h)
    u,pairs=three(g,b,tau0)
    verify_three(g,b,tau0,u,pairs)
    assert any(6*norm(h*t)>=1 for t in u)
    t=next(t for t in u if 6*norm(h*t)>=1)
    p=g.D*t//1
    assert (N-1)*norm(h*t)>1
    # Only now verify the independent safe mother time from section 8.
    assert all(N*fold(v,2*g.scale)>2*g.scale for v in g.V.values())
    return dict(V=tuple(g.V.values()), D=g.D, a=1, b=b, h=h,
                three=u, blockers=pairs, child=t, p_minus=p, p_plus=p+1,
                repeated_h_child=F(2*p+1,2*g.D) if h in set(g.Z)-{b} else None)
