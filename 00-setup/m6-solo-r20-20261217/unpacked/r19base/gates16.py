"""PT-019 R16. Integer and rational constructions. Python stdlib only.
None means that this interface returned no certificate. Use the exact flag
on individual grids, never interpret a miss as a counterexample to TF-N.
"""
from fractions import Fraction as F
from math import gcd, lcm, isqrt
from bisect import bisect_left
from gates15 import structure, finish, safe, shifts, order, veto_prefix

def period_options(H,W):
    """One gcd per prefix/suffix, then one per optional release."""
    H=tuple(H)
    left=[W]
    for u in H:
        left.append(gcd(u,left[-1]))
    right=W
    g=left[-1]
    out=[]
    for i in range(len(H)-1,-1,-1):
        P=gcd(left[i],right)
        out.append((H[i],P))
        right=gcd(right,H[i])
    return [(None,g)]+out[::-1]

def intersect(a,d,b,e):
    # CRT for two residue classes
    g=gcd(d,e)
    if (b-a)%g:
        return None
    t=e//g
    z=0 if t==1 else (b-a)//g*pow(d//g,-1,t)%t
    return a+d*z,d*t

def add_mask(terms,b,e):
    update={}
    for (a,d),w in terms.items():
        t=intersect(a,d,b,e)
        if t is not None:
            update[t]=update.get(t,0)-w
    for t,w in update.items():
        terms[t]=terms.get(t,0)+w
        if not terms[t]:
            del terms[t]

def forbidden(v,n,s,P):
    """Return the classes vetoed by v modulo its order. Used for P<=2n."""
    if not 1<=P<=2*n:
        raise ValueError("local domain")
    g=gcd(v,P)
    e=P//g
    a,d=s.numerator,s.denominator
    center=-e*n*v*a
    lo=(center-e*d)//(n*d)+1
    hi=(center+e*d-1)//(n*d)
    if hi<lo:
        return e,()
    if hi-lo>=4:
        raise ArithmeticError("too many forbidden classes per input row")
    inv=pow(v//g,-1,e) if e>1 else 0
    return e,tuple(z*inv%e for z in range(lo,hi+1))

def exact_grid(V,s,P):
    """Exact grid count and least k when P<=2N and at most three distinct
    nonzero small-order veto classes. These hypotheses hold on the R16
    single-release grids. No traversal of k=0,...,P-1.
    """
    n=len(V)+1
    if not 1<=P<=2*n:
        raise ValueError('P must be between 1 and 2N')
    multiples=set()
    small=set()
    exceptions=set()
    for v in V:
        e,res=forbidden(v,n,s,P)
        if 2*e<=n:
            for r in res:
                if r==0:
                    multiples.add(e)
                else:
                    small.add((r,e))
        else:
            if (P//e)*len(res)>6:
                raise ArithmeticError("uncapped exception count")
            for r in res:
                for j in range(P//e):    # at most 3 lifts per class
                    exceptions.add(r+j*e)
    if len(small)>3:
        raise ValueError("more than three small nonzero classes")
    terms={(0,1):1}
    for e in sorted(multiples):
        add_mask(terms,0,e)
    for r,e in sorted(small):
        add_mask(terms,r,e)
    extra=sorted(k for k in exceptions if sum(w for (a,d),w in terms.items() if k%d==a))
    def count(h):
        return sum(w*((h+d-1-a)//d) for (a,d),w in terms.items())-bisect_left(extra,h)
    total=count(P)
    if not 0<=total<=P:
        raise ArithmeticError("count out of range")
    if not total:
        return None,0,None
    lo,hi=0,P
    while hi-lo>1:
        mid=(lo+hi)//2
        if count(mid):
            hi=mid
        else:
            lo=mid
    return finish(V,s+F(lo,P)),total,lo

def one_release(V,audit=False):
    """Input as for R15 structure. Returns a time and a sequence of grid records.
    full=None means unclassified; full=True means exact count on that grid.
    In audit mode also compute other non-redundant grids after the first hit.
    """
    data=structure(V)
    if data is None:
        return None,[]
    v,s,H,B=data
    if not B:
        return finish(v,s),[dict(drop=None,P=1,full=True,count=1,k=0)]
    opts=period_options(H,v[-1])
    base=opts[0][1]
    first=None
    rec=[]
    for u,P in [opts[0]]+sorted((pair for pair in opts[1:] if pair[1]>base),
                                 key=lambda pair:(-pair[1],pair[0])):
        row=dict(drop=u,P=P,full=True)
        lock=next((b for b in B if b%P==0),None)
        if lock is not None:
            t=None
            row.update(count=0,k=None,locked=lock)
        elif P<=2*len(v)+2:
            t,total,k=exact_grid(v,s,P)
            row.update(count=total,k=k)
        else:
            t,c,z=shifts(v,s,P)
            row.update(full=None,votes=c,splits=z)
        rec.append(row)
        if t is not None and first is None:
            first=t
            if not audit:
                break
    return first,rec

def supported(m,f):
    """Largest divisor of m with every prime in f, without factoring f."""
    if m<1 or f<1:
        raise ValueError('positive integers needed')
    z=1
    while True:
        g=gcd(m,f)
        if g==1:
            return z
        z*=g
        m//=g

def clocks(V):
    data=structure(V)
    if data is None:
        return None
    v,s,H,B=data
    N=len(v)+1
    W=v[-1]
    if W%N or len(B)!=1:
        return None
    M=W//N
    b=B[0]
    R=M//gcd(M,b)
    J=tuple(M//u for u in H if M%u==0)
    E=tuple(u for u in H if M%u)
    if len(E)>4 or R<=2*N or any(not 3<=j<=2*N for j in J):
        raise ArithmeticError("R15 domain mismatch")
    return v,s,M,b,R,J,E

def choose_period(M,R,J):
    """Return (period, protected modulus, reason)."""
    L=R//supported(R,210)
    if L>1:
        for j in J:
            a=gcd(j,L)
            if a==1:
                continue
            # Only this integer a, which is no larger than 2N, is factored.
            p=next((t for t in range(2,isqrt(a)+1) if a%t==0),a)
            return supported(M,p),p,'large-shared'
        return supported(M,L),1,'large-disjoint'
    h=7 if R%7==0 else 1
    S=supported(M,30*h)
    return S//gcd(S,360),h,'smooth'

def pick(lo,hi,count):
    """Find a zero of nonnegative integer costs from prefix sums."""
    L=count(lo); U=count(hi)
    if U-L>=hi-lo:
        return None
    while hi-lo>1:
        mid=(lo+hi)//2
        q=count(mid)
        if q-L<mid-lo:
            hi,U=mid,q
        else:
            lo,L=mid,q
    return lo

def one_slow(V):
    """R15 class, one initial failure. Guaranteed by the draft for N>=1260.
    For smaller inputs can still supply a checked answer, else returns None.
    """
    data=clocks(V)
    if data is None:
        return None,{}
    v,s,M,b,R,J,E=data
    N=len(v)+1
    x,y=v[-3:-1]
    P,h,reason=choose_period(M,R,J)
    cut=reason=='smooth' and 2 in (order(x,P),order(y,P))
    if cut:
        P//=2
    core=(x,y,b)+E
    info=dict(mode=reason,P=P,h=h,halve=cut,E=len(E),eb=order(b,P),counts=[])
    if h>=11:
        inv=pow(M//P,-1,h)
        bad=tuple((-i*inv)%h for i in range(1,5))
        grids=((0,1),)
    elif h==7:
        inv=pow(M//P,-1,7)
        bad=()
        grids=tuple(((i*inv)%7,7) for i in (0,1,2))
    else:
        bad=()
        grids=((0,1),)
    for r,step in grids:
        T=P//step
        start=s+F(r,P)
        def prefix(k):
            return (sum(veto_prefix(w,N,start,T,k) for w in core)
                    + sum((k+h-1-a)//h for a in bad))
        c=prefix(T)
        info['counts'].append((r,step,c,T))
        if c<T:
            u=pick(0,T,prefix)
            if u is None:raise ArithmeticError('missing cell')
            k=r+step*u
            info['k']=k
            return finish(v,s+F(k,P)),info
    if N>=309 and R not in (630,720,840,1080,1260,1440,2520):
        raise ArithmeticError('draft-domain contradiction')
    return None,info

def minimum_cut(V):
    """If every H member divides M, compute the minimum number that must move
    just to change b. Seek a certificate attaining the lower bound. No scan
    of denominators, no claim that every such attempt succeeds."""
    data=clocks(V)
    if data is None:
        return None,{}
    v,s,M,b,R,J,E=data
    if E:
        return None,{}
    L=1
    for j in J:
        L=lcm(L,j)
    if L%R:
        t,c,z=shifts(v,s,M//L)
        return t,dict(lower=0,P=M//L)
    # R divides lcm(J), so each exact prime power of R divides an index <=2N.
    powers={}
    rem=R
    for j in J:
        if rem==1:
            break
        a=gcd(rem,j)
        while a>1:
            p=next((t for t in range(2,isqrt(a)+1) if a%t==0),a)
            part=supported(rem,p)
            rem//=part
            powers[p]=part
            a=gcd(rem,j)
    if rem!=1:
        raise ArithmeticError("incomplete factorization")
    scores=sorted((sum(j%r==0 for j in J),p,r) for p,r in powers.items())
    lower=scores[0][0]
    for cost,p,r in scores:
        if cost!=lower:break
        P=supported(M,p)//(r//p)
        t=(s+F(1,P))%1
        if safe(v,t):
            return t,dict(lower=lower,p=p,r=r,P=P)
    return None,dict(lower=lower)

def solve16(V):
    """Partial selector. Preserves all positions and signs at final check."""
    v=tuple(V)
    if not v or any(type(u) is not int or not u for u in v):
        raise ValueError("nonempty integer input, no zero speed")
    g=gcd(*v)
    U=tuple(abs(u)//g for u in v)
    t,_=minimum_cut(U)
    if t is None:
        t,_=one_slow(U)
    if t is None:
        t,_=one_release(U)
    return finish(v,t/g) if t is not None else None
