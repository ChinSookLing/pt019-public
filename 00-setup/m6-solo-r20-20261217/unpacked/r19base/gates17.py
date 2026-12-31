"""PT-019 M6 R17. A00, offline standard library. See the accompanying derivation.
The two readers never traverse range(P). None is not a counterexample to TF-N.
Index intervals are [a,b). All correctness checks on output use the original V.
"""
from fractions import Fraction as F
from math import gcd, lcm, isqrt, prod
from typing import NamedTuple
from gates15 import floor_sum, veto_prefix, finish, structure

def problem(V,s,P):
    V=tuple(V)
    if not V or any(type(v) is not int or v==0 for v in V):
        raise ValueError('need N-1 nonzero integer speeds')
    if type(P) is not int or P<=0 or not isinstance(s,(int,F)):
        raise ValueError('need positive integer P and exact rational s')
    return V,F(s)%1,P

class Row(NamedTuple):
    v:int
    e:int
    inv:int
    z:int
    size:int
    @property
    def r(self):
        return self.inv*self.z%self.e
    @property
    def offzero(self):
        return self.size>1 or (self.size==1 and self.r!=0)

def row(v,N,s,P):
    """Forbidden k = inv*z mod e for z in a consecutive integer interval."""
    v=abs(v); g=gcd(v,P); e=P//g
    d=s.denominator
    center=-e*N*((s.numerator*v)%d)
    z=(center-e*d)//(N*d)+1
    z1=(center+e*d-1)//(N*d)
    return Row(v,e,pow(v//g,-1,e) if e>1 else 0,z,z1-z+1)

def rows(V,s,P):
    return tuple(row(v,len(V)+1,s,P) for v in V)

def crt(a,d,b,e):
    g=gcd(d,e)
    if (b-a)%g:
        return None
    q=e//g
    u=((b-a)//g*pow(d//g,-1,q))%q if q>1 else 0
    return a+d*u,d*q

def less_mod(m,z,w,c,q,h):
    """Number of z<=j<z+m for which (c+w*j) mod q < h."""
    return floor_sum(m,q,w,c+w*z)-floor_sum(m,q,w,c+w*z-h)

def pair_total(A,B,T):
    """Both vetoes on a complete common grid T. Not used on truncated prefixes."""
    if not A.size or not B.size:return 0
    g=gcd(A.e,B.e)
    c=A.inv*pow(B.inv,-1,g)%g if g>1 else 0
    n=(floor_sum(A.size,g,-c,B.z+B.size-1-c*A.z)
       -floor_sum(A.size,g,-c,B.z-1-c*A.z))
    return n*(T//lcm(A.e,B.e))

def prune(items):
    # Keep only inclusion-maximal classes. Each item is (residue, modulus).
    kept=[]
    for a,d in sorted(set(items),key=lambda it:(it[1],it[0])):
        if not any(d%e==0 and a%e==b for b,e in kept):
            kept.append((a,d))
    return kept

def maskpoly(items,cap):
    """Product of (1-indicator) with a bounded number of nonzero terms.
    A rejected update does not mask its class. Its owner's vote must remain.
    """
    terms={(0,1):1}
    kept=[]
    for b,e in prune(items):
        t=terms.copy()
        for (a,d),w in terms.items():
            m=crt(a,d,b,e)
            if m is not None:
                t[m]=t.get(m,0)-w
                if t[m]==0:del t[m]
        if len(t)<=cap:
            terms=t
            kept.append((b,e))
    return terms,kept

def bisect_positive(T,prefix):
    """prefix(h) is a signed sum on [0,h). Never assume monotonicity."""
    a=0;b=T;f=prefix(0);steps=0
    if prefix(T)<=f:return None,0
    while b-a>1:
        c=(a+b)//2; u=prefix(c)
        if u>f:b=c
        else:a,f=c,u
        steps+=1
    return a,steps

class Mask:
    """Bounded CRT subtraction with an optional exact whole-grid count."""
    def __init__(self,V,s,P,cap=None):
        self.V,self.s,self.P=problem(V,s,P)
        self.N=len(self.V)+1
        self.cap=16*self.N if cap is None else cap
        if type(self.cap) is not int or self.cap<1:raise ValueError('invalid cap')
        self.R=rows(self.V,self.s,P)
        narrow={}; atoms=[]
        for i,u in enumerate(self.R):
            if u.size<=4:
                narrow[i]=[(u.inv*(u.z+j)%u.e,u.e) for j in range(u.size)]
                atoms.extend(narrow[i])
            elif -u.z%u.e < u.size:
                # For a broad row, also try its entire class k=0 mod e if vetoed.
                atoms.append((0,u.e))
        self.terms,self.kept=maskpoly(atoms,self.cap)
        def covered(a,d):
            return any(d%e==0 and a%e==b for b,e in self.kept)
        self.rem=[u for i,u in enumerate(self.R)
                  if i not in narrow or not all(covered(*p) for p in narrow[i])]
        self.lines=[(r,d,w,self.s+F(r,P),P//d) for (r,d),w in self.terms.items()]
    def credit(self,h):
        """Signed lower bound for safe cells in [0,h); differences work on every interval."""
        if not 0<=h<=self.P:raise ValueError('prefix outside the grid')
        total=0
        for r,d,w,start,T in self.lines:
            count=(h+d-1-r)//d
            if count:
                total+=w*(count-sum(veto_prefix(u.v,self.N,start,T,count) for u in self.rem))
        return total
    def total(self):
        """Exact if at most two rows remain. None means unknown."""
        if not self.terms:return 0
        if len(self.rem)>2:return None
        t=self.credit(self.P)
        if len(self.rem)==2:
            for r,d,w,s,T in self.lines:
                a,b=(row(u.v,self.N,s,T) for u in self.rem)
                t+=w*pair_total(a,b,T)
        if not 0<=t<=self.P:raise ArithmeticError('count out of range')
        return t
    def read(self):
        k,steps=bisect_positive(self.P,self.credit)
        return (finish(self.V,self.s+F(k,self.P)) if k is not None else None,
                dict(k=k,steps=steps,terms=len(self.terms),residual=len(self.rem),
                     credit=self.credit(self.P),exact_total=self.total(),
                     prefix_exact=not self.terms or len(self.rem)<=1))

def primes(N):
    mark=bytearray([1])*(N+1)
    for p in range(2,isqrt(N)+1):
        if mark[p]:
            mark[p*p:N+1:p]=b'\0'*((N-p*p)//p+1)
    return tuple(p for p in range(2,N+1) if mark[p])

def core(V,s,P):
    """Check exactly the rows whose order divides 12, using a CRT product."""
    D=gcd(P,12)
    R=rows(V,s,P)
    atoms=[(u.inv*(u.z+j)%u.e,u.e) for u in R if D%u.e==0 for j in range(u.size)]
    terms,_=maskpoly(atoms,28)  # sum of divisors of 12
    def cnt(h):return sum(w*((h+d-1-r)//d) for (r,d),w in terms.items())
    k,_=bisect_positive(D,cnt)
    return D,cnt(D),k

def lift_residue(r,D,P):
    """k=r mod D, gcd(k,P)=gcd(r,D); no factorization of P."""
    c=gcd(r,D);m=D//c;b=P//c
    while (g:=gcd(m,b))>1:b//=g
    j,_=crt(r//c,m,1%b,b)
    return (c*j)%P

def wide_band(v,N,s,P,r,d,p,a,b):
    """Bad count on k=r mod d and a<=k mod p<b. No restriction for p=1, [0,1)."""
    if a>=b:return 0
    if d%p==0 and not a<=r%p<b:return 0
    T=P//d
    A=row(v,N,s+F(r,P),T)
    if d%p==0:return A.size*(T//A.e)
    if A.e%p:
        return (b-a)*A.size*(T//(A.e*p))
    return (T//A.e)*(less_mod(A.size,A.z,d*A.inv,r,p,b)
                     -less_mod(A.size,A.z,d*A.inv,r,p,a))

class Sieve:
    """Score = unit count - single-class votes on units - broad votes on Q-units."""
    def __init__(self,V,s,P):
        self.V,self.s,self.P=problem(V,s,P)
        self.N=len(self.V)+1
        self.R=rows(self.V,self.s,P)
        self.ps=tuple(p for p in primes(self.N) if P%p==0)
        self.D=prod(self.ps)
        self.Q=prod(p for p in self.ps if p<=7)
        # e <= N for a singleton veto. On units only coprime residues can hit.
        self.small=prune((u.r,u.e) for u in self.R if u.size==1 and gcd(u.r,u.e)==1)
        self.wide=tuple(u.v for u in self.R if u.size>1)
        self.qmask,_=maskpoly([(0,p) for p in self.ps if p<=7],16)
    def unit_count(self,r,d,p=1,a=0,b=1):
        """Count k on one class, coprime to D, optionally in a next-prime band."""
        if d%p==0 and not a<=r%p<b:return 0
        t=self.P//d
        for q in self.ps:
            if d%q==0:
                if r%q==0:return 0
            else:
                t=t//q*((b-a) if q==p else q-1)
        return t
    def score(self,r=0,d=1,p=1,a=0,b=1):
        # When p>1 it is a new prime of D and 1<=a<=b<=p.
        if a>=b:return 0
        t=self.unit_count(r,d,p,a,b)
        for x,y in self.small:
            u=crt(r,d,x,y)
            if u is not None:t-=self.unit_count(*u,p,a,b)
        for (x,y),w in self.qmask.items():
            u=crt(r,d,x,y)
            if u is not None:
                t-=w*sum(wide_band(v,self.N,self.s,self.P,*u,p,a,b) for v in self.wide)
        return t
    def read(self):
        r,d,steps=0,1,0
        initial=self.score()
        meta=dict(credit=initial,primes=len(self.ps),wide=len(self.wide),
                  single=len(self.small),k=None,steps=0)
        if initial<=0:return None,meta
        for p in self.ps:
            # Discard residue 0: its score is nonpositive.
            lo=1;hi=p
            while hi-lo>1:
                m=(lo+hi)//2
                if self.score(r,d,p,lo,m)>0:hi=m
                else:lo=m
                steps+=1
            r,d=crt(r,d,lo,p)
        T=self.P//d
        s=self.s+F(r,self.P)
        def credit(h):
            t=h-sum(veto_prefix(v,self.N,s,T,h) for v in self.wide)
            for a,e in self.small:
                u=crt(r,d,a,e)
                if u is not None:
                    v,q=u
                    t-=(h+q//d-1-(v-r)//d)//(q//d)
            return t
        j,z=bisect_positive(T,credit)
        if j is None:raise ArithmeticError('sieve lost strict credit')
        k=r+d*j
        meta.update(k=k,steps=steps+z,splits_primes=steps,splits_tail=z)
        return finish(self.V,self.s+F(k,self.P)),meta

def two_grid(V,s,P):
    """Exact grid feasibility on the stated N>=15, <=2-exception domain.
    Returns status info.empty True only when the specified grid is known empty.
    If >2 rows are exceptional, other wins still give checked certificates.
    """
    V,s,P=problem(V,s,P)
    N=len(V)+1
    J=sum(u.offzero for u in rows(V,s,P))
    info=dict(scope=N>=15 and J<=2,exceptions=J,k=None,empty=None)
    D,ncore,_=core(V,s,P)
    info.update(d=D,core=ncore)
    if not ncore:
        return None,dict(info,empty=True,mode='core')
    mult=1
    while True:
        T=P//mult
        R=rows(V,s,T)
        d,c,r=core(V,s,T)
        if not c:
            if info['scope']:raise ArithmeticError('unexpected new obstruction')
            return None,dict(info,empty=True,mode='forced-empty',factor=mult)
        if all(not u.offzero or 12%u.e==0 for u in R):
            k=mult*lift_residue(r,d,T)
            return finish(V,s+F(k,P)),dict(info,k=k,empty=False,mode='lift',factor=mult)
        if not any(u.e==2 and u.size==1 and u.r==1 for u in R):break
        mult*=2
    t,proof=Sieve(V,s,T).read()
    if t is None:
        if info['scope']:raise ArithmeticError('contradiction to 12 criterion')
        return None,dict(info,mode='no-credit',factor=mult,trace=proof)
    k=mult*proof['k']
    return finish(V,s+F(k,P)),dict(info,k=k,empty=False,mode='sieve',factor=mult,trace=proof)

def grid17(V,s,P,cap=None):
    """Try the unit sieve if the bounded mask cannot read a certificate."""
    V,s,P=problem(V,s,P)
    t,a=Mask(V,s,P,cap).read()
    if t is not None or a['exact_total']==0:
        return t,dict(mode='mask',empty=t is None,**a)
    t,info=two_grid(V,s,P)
    if t is None and info['empty'] and a['exact_total'] is not None and a['exact_total']>0:
        raise ArithmeticError('contradictory count')
    return t,dict(info,mask=a)

def solve17(V):
    """R15 three-anchor input, G=gcd(W,H). Partial selector for TF-N."""
    V,_,_=problem(V,0,1)
    g=gcd(*V)
    U=tuple(abs(v)//g for v in V)
    data=structure(U)
    if data is None:return None
    A,s,H,B=data
    P=gcd(A[-1],*H)
    if not B:t=s
    else:t,_=grid17(A,s,P)
    return finish(V,t/g) if t is not None else None

def prime_power(V,p=2):
    """Prime from the input-size list. A uniform partial selector, no given s,P.
    Returns a signed positive-deficit witness, not necessarily the least numerator.
    """
    V,_,_=problem(V,0,1)
    N=len(V)+1
    if type(p) is not int or p not in primes(N):raise ValueError('prime p<=N required')
    def val(u):
        m=0
        while u%p==0:
            u//=p;m+=1
        return m
    X=[val(abs(v)) for v in V]
    height=1+max(X);P=p**height
    votes=0;heavy=[]
    for v,x in zip(V,X):
        e=p**(height-x)
        if e>N:
            h=(e-1)//N
            votes+=2*(h-h//p)*(P//e)
            heavy.append(v)
    units=P-P//p
    info=dict(P=P,p=p,units=units,votes=votes,r=len(heavy),k=None,steps=0)
    if votes>=units:
        return None,info
    def credit(h):
        z=(h+p-1)//p
        return h-z-sum(veto_prefix(v,N,F(0),P,h)-veto_prefix(v,N,F(0),P//p,z)
                       for v in heavy)
    if credit(P)!=units-votes:raise ArithmeticError('unit vote mismatch')
    k,b=bisect_positive(P,credit)
    if k is None or k%p==0:raise ArithmeticError('missing unit')
    info.update(k=k,steps=b)
    return finish(V,F(k,P)),info
