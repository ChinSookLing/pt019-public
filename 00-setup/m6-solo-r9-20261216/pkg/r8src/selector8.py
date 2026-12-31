"""Direct formulas used in PT-019 R8. No search through a speed interval."""
from math import gcd
from fractions import Fraction as F
from cycle import fold

EXTRA={
 6:('3/11','2/9'),
 7:('5/13','2/9'),
 8:('9/19','3/14'),
 9:('5/17','3/17','5/12','2/11'),
 12:('3/23','4/13','3/22','5/22','8/21','2/15'),
 26:('15/32','13/44','2/33','11/31','2/31')}
def valid(V,t):
    n=len(V)+1;a=t.numerator;d=t.denominator
    return 0<a<d and all(n*fold(a*v,d)>=d for v in V)
def normalize(V):
    assert V and all(type(x) is int and x for x in V)
    g=gcd(*V)
    return g,{abs(x)//g for x in V}
def unitgap(N,S,i,m):
    # preconditions i missing; no positive multiple with coefficient < m
    B=bytearray(i)
    for x in S:
        if x>m*(N-i):B[x%i]=1
    for b in range(1,i):
        if not B[b] and gcd(b,i)==1:
            a=pow(-b,-1,i)
            return F(m*N*a+1,m*N*i)
def bounded(V,expanded=False,*,raw=False):
    g,S=normalize(V);N=len(V)+1
    if raw:
        assert N>=4
        g,S=1,set(map(abs,V))
    W=max(S)
    if N==2: return 'two',F(1,2*g)
    if N==3:
        a,b=sorted(x//g for x in map(abs,V))
        j=(pow(a,-1,a+b)*((a+b)//2))%(a+b)
        t=F(j,(a+b)*g)
        assert valid(V,t)
        return 'three',t
    if W>2*N-2 or (not expanded and W>5*N//3):return 'outside',None
    t=None;label=None
    if 1 not in S:label,t='one',F(1,2*N)
    if not t:
        for i in range(N,1,-1):
            if all(x%i for x in S):
                label,t='direct',F(1,i);break
    if not t:
        for i in range(2,N+1):
            if i in S:continue
            if 2*i<=N:m=2
            elif 2*i not in S:m=3
            else:continue
            t=unitgap(N,S,i,m)
            if t:
                label='shift'+str(m);break
    if not t:
        for frac in EXTRA.get(N,()):
            t0=F(frac)
            if valid(V,t0/g):
                label,t='small',t0;break
    if not t:
        if W<=5*N//3:raise ArithmeticError('bounded theorem contradicted')
        return 'OPEN',None
    assert valid(V,t/g)
    return label,t/g

def vetoes(N,q,s,v):
    # s rational in [0,1), t=(j+s)/q. Third-party denominators need no rounding.
    h,b=s.numerator,s.denominator
    if not v%q:
        return set() if N*fold((v//q)*h,b)>=b else set(range(q))
    if gcd(v,q)!=1:raise ValueError('assume prime q or each noncore is a unit')
    lo=(-q*b-N*v*h)//(N*b)+1
    hi=(q*b-N*v*h-1)//(N*b)
    z=pow(v,-1,q)
    return {j*z%q for j in range(lo,hi+1)}
def fibre(V,s,q=None):
    N=len(V)+1
    if q==None:q=2*N-1
    s=F(s)%1
    used=set()
    for v in V:used.update(vetoes(N,q,s,v))
    k=next((a for a in range(q) if a not in used),None)
    if k==None:return None
    t=(k+s)/q
    assert valid(V,t)
    return t
def near(V):
    # sufficient criterion for q=2N-1 prime, W0 <= all core speeds <= (N-1)*W0, noncore <= W0
    N=len(V)+1;q=2*N-1
    from cycle import prime
    assert N>=4 and prime(q)
    A=[abs(x) for x in V if x%q==0];B=[abs(x) for x in V if x%q]
    w=min(A);assert max(A)<=(N-1)*w and max(B,default=0)<=w
    x=w//q
    M=set(range(1,N))-{fold(v,q) for v in B}
    d=len(M)
    u=sum(min(2,sum(fold(v,q)==fold(2*z,q) and v>x for v in B)) for z in M)
    h=sum(v>(N+1)*x and any(fold(v,q)==fold(3*z,q) for z in M) for v in B)
    assert 2*d-u>=len(A)
    s=F(1,N*x)
    t=fibre(V,s)
    if h<2*d-u:assert t
    return t, (d,u,h,len(A))
def modulus(N):
    from math import lcm
    assert N>=4
    return lcm(6*N*lcm(*range(1,N+1)),*(F(t).denominator for t in EXTRA.get(N,())))
def shrink(V):
    """Complete for the specified compression test, with no scan up to modulus."""
    N=len(V)+1;assert N>=4
    g,_=normalize(V);U=[abs(v)//g for v in V]
    D=modulus(N);B=5*N//3
    d=gcd(U[0],D)
    if d>B:return None
    M=D//d;inv=pow(U[0]//d,-1,M)
    for i in range(1,B//d+1):
        head=i*inv%M
        for j in range(d):
            c=head+j*M
            Z=[fold(c*x,D) for x in U]
            if 0 in Z or max(Z)>B:continue
            kind,s=bounded(Z,raw=True)
            assert D%s.denominator==0
            t=(c*s%1)/g
            assert valid(V,t)
            return t, c, Z, kind, s
    return None
