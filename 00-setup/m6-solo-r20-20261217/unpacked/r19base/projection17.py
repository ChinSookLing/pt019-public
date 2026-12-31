"""PT-019 A00 R17. Adaptive divisor and extension of a supplied core witness.
No brute-force core fallback. The symbolic reader returns unknown on a cap.
"""
from math import gcd, lcm, prod
from fractions import Fraction as F
from gates15 import finish,structure
from gates17 import problem,rows,two_grid,crt,maskpoly,bisect_positive,Sieve,primes

def tail_density(N):
    return prod((F(p-1,p) for p in primes(N) if p>7),start=F(1))

def price(N):
    return min(F(35,4*N),max(F(6,N),F(15,8)*(F(2,N)+F(1,15)),
                             F(35,16)*(F(2,N)+F(1,105))))

def phi(m):
    v=m;j=2
    while j*j<=m:
        if m%j==0:
            v=v//j*(j-1)
            while m%j==0:m//=j
        j+=1
    if m>1:v=v//m*(m-1)
    return v

def project(V,s,P):
    V,s,P=problem(V,s,P)
    E=[u.e for u in rows(V,s,P) if u.offzero]
    N=len(V)+1; r=len(E)
    if N<15 or r*price(N)>=tail_density(N):return None
    D=1; chain=[]
    while True:
        left=[e//gcd(e,D) for e in E if D%e]
        h=len(left)
        if h<=2:
            L=gcd(12*D,P)
            break
        t=min((a for a in left if a<=min(2*h*h,N) and phi(a)<=h),default=None)
        if t is None:
            L=D
            break
        D*=t
        chain.append((h,t))
    return dict(D=D,L=L,initial=r,left=h,chain=chain)

def safe_in_core(R,k,L):
    # Tests the class k mod L only on rows of order dividing L.
    for u in R:
        if L%u.e:continue
        z=k*pow(u.inv,-1,u.e)%u.e if u.e>1 else 0
        if (z-u.z)%u.e<u.size:return False
    return True

def find_core(R,L,N):
    """Exact when L<=72 on N>=15. For larger cases use a bounded mask."""
    for k in (0,1):
        if k<L and safe_in_core(R,k,L):return k,True
    terms0=[]
    for u in R:
        if L%u.e==0:
            if u.size>10:return None,False
            terms0.extend((u.inv*(u.z+j)%u.e,u.e) for j in range(u.size))
    poly,kept=maskpoly(terms0,max(16*N,2628) if L<=72 else 16*N)
    def cnt(b):return sum(w*((b+d-1-a)//d) for (a,d),w in poly.items())
    k,_=bisect_positive(L,cnt)
    if k is None:return None,True # Even the accepted subset covers the core.
    if safe_in_core(R,k,L):return k,True
    if L<=72:raise ArithmeticError('uncompressed small core')
    return None,False

def extend(V,s,P,a):
    """Return a certified k. It need not agree with a modulo L, only modulo D."""
    V,s,P=problem(V,s,P)
    plan=project(V,s,P)
    if plan is None:raise ValueError('outside stated domain')
    R=rows(V,s,P)
    D,L=plan['D'],plan['L']
    if type(a) is not int or not safe_in_core(R,a,L):
        raise ValueError('not a core witness')
    a%=D
    Z=1
    for u in R:
        if u.size==1 and u.r==0 and a%gcd(D,u.e)==0:
            Z=lcm(Z,u.e)
    k0,_=crt(a,D,0,Z)
    T=P//D
    start=s+F(k0,P)
    if plan['left']<=2:
        t,rec=two_grid(V,start,T)
    else:
        t,rec=Sieve(V,start,T).read()
    if t is None:raise ArithmeticError('projection lift failed')
    k=(k0+D*rec['k'])%P
    return finish(V,s+F(k,P)),dict(k=k,base=k0,shift=rec['k'])

def adaptive(V,s,P):
    V,s,P=problem(V,s,P)
    plan=project(V,s,P)
    if plan is None:return None,dict(mode='outside',empty=None,k=None)
    a,exact=find_core(rows(V,s,P),plan['L'],len(V)+1)
    if a is None:return None,dict(plan,empty=True if exact else None,k=None,mode='projection')
    t,meta=extend(V,s,P,a)
    return t,dict(plan,**meta,empty=False,core_k=a,mode='projection')

def integrated(V,s,P,cap=None):
    from gates17 import grid17
    V,s,P=problem(V,s,P)
    t,info=grid17(V,s,P,cap=cap)
    if t is not None or info['empty']:return t,info
    u,plan=adaptive(V,s,P)
    if plan['empty'] is not None:return u,plan
    return None,dict(info,projection=plan)

def select17(V):
    """R15 §2 only. None is always a local miss, never a global assertion."""
    V,_,_=problem(V,0,1)
    g=gcd(*V)
    data=structure(tuple(abs(v)//g for v in V))
    if data is None:return None
    U,s,H,B=data
    P=gcd(U[-1],*H)
    if not B:return finish(V,s/g)
    t,_=integrated(U,s,P)
    return finish(V,t/g) if t is not None else None

def forge17(V):
    """One deterministic combined rule. No scan over possible denominators."""
    from gates17 import prime_power
    V,_,_=problem(V,0,1)
    for p in (2,3,5,7):
        if p<=len(V)+1:
            t,_=prime_power(V,p)
            if t is not None:return t
    return select17(V)
