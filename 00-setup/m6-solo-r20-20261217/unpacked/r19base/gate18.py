"""PT-019 M6 R18. Deterministic partial construction, only Python stdlib.
No full position scan. A None return means no witness from this rule.
"""
from math import gcd
from fractions import Fraction as F
from gates15 import finish,veto_prefix
from gates17 import primes, row, bisect_positive

def shape(U):
    # U sorted and distinct, len >= 2
    step=gcd(*(w-U[0] for w in U[1:]))
    return step,(U[-1]-U[0])//step

def cap(n,e,U):
    """Exact max vetoed classes over all rational child times, short block only.
    Returns the cap, an attaining child phase modulo 1, and its geometry.
    """
    U=tuple(sorted(set(U)))
    if (not U or min(U)<=0 or e<2 or n<2*e
        or any(gcd(u,e)!=1 for u in U)):
        raise ValueError("invalid block")
    best,s,trip=1,F(0),None
    if len(U)==1:return best,s,trip
    G,B=shape(U)
    if 2*e*B>n:raise ValueError("long block")
    for i,x in enumerate(U):
        for y in U[i+1:]:
            width=(y-x)//G
            # d/G is an integer divisor of width. No speed-sized loop.
            for b in range(1,width+1):
                if width%b:continue
                d,h=G*b,width//b
                g=gcd(x,d)
                if n*h*g>=e*(x+y):continue
                m=len({((z-x)//d)%e for z in U if x<=z<=y and (z-x)%d==0})
                if m<=best:continue
                D=d//g
                b0=pow(x//g,-1,D) if D>1 else 0
                a0=(x*b0-g)//d
                best,s,trip=m,F(2*a0+h*b0,x+y)%1,(x,y,d)
                if best==e:return best,s,trip
    return best,s,trip

def split(n,e,U):
    """Greedy longest short prefix. B never decreases on appending a term."""
    U=sorted(set(U))
    i=0
    while i<len(U):
        j=i+1; G=0
        while j<len(U):
            G=gcd(G,U[j]-U[i])
            if 2*e*((U[j]-U[i])//G)>n:break
            j+=1
        yield tuple(U[i:j])
        i=j

def plan(V,P):
    """V distinct positive ints. Inputs may have any gcd here."""
    if type(P)!=int or P<2 or not V or min(V)<=0 or len(set(V))!=len(V):
        raise ValueError
    n=len(V)+1
    X=[]; groups={}
    for v in V:
        g=gcd(v,P)
        e=P//g
        if e==1:X.append(v//P)
        else:groups.setdefault(e,[]).append(v//g)
    if not groups or not X:return None
    cost=0; blocks=[]
    for e,U in sorted(groups.items()):
        if 2*e>n:
            c=len(U)*((2*e+n-1)//n)
            cost+=c*(P//e)
            blocks.append((e,len(U),c,'wide'))
        else:
            for S in split(n,e,U):
                c,_,_=cap(n,e,S)
                cost+=c*(P//e)
                blocks.append((e,len(S),c,'short'))
        if cost>=P:break
    return dict(P=P,X=tuple(sorted(X)),cost=cost,blocks=blocks,accepted=cost<P,
                partial_cost=cost>=P)

def bridge(V,P,s):
    """Any valid child time for X=F/P, kept exact. Works also on some unplanned grids."""
    V=tuple(V); n=len(V)+1
    X=[v//P for v in V if v%P==0]
    if not X or len(X)==len(V):raise ValueError("not a descent")
    s=finish(X,F(s))
    start=s/P
    short=set(); wide=[]; raw=0
    for v in V:
        if v%P==0:continue
        u=row(v,n,start,P)
        raw+=u.size*(P//u.e)
        if u.size==1:short.add((u.r,u.e))
        elif u.size>1:wide.append(v)
    def score(h):
        return (h-sum((h+e-1-a)//e for a,e in short)
                -sum(veto_prefix(v,n,start,P,h) for v in wide))
    k,z=bisect_positive(P,score)
    record=dict(k=k,steps=z,raw=raw,cost=P-score(P),short=len(short),wide=len(wide))
    if k is None:return None,record
    return finish(V,(s+k)/P),record

def menu(V):
    # Proper divisors from input sizes, gcds and speeds, no factoring.
    n=len(V)+1
    seen=set()
    def pool():
        yield from primes(n//2)
        yield from range(2,n+1)
        for i,v in enumerate(V):
            for w in V[i+1:]:yield gcd(v,w)
        yield from V
    for P in pool():
        if P>1 and P not in seen:
            seen.add(P)
            yield P

def simple(V):
    n=len(V)+1
    for d in range(2,n+1):
        if all(v%d for v in V):
            return finish(V,F(1,d)),'missing'
    u=V[0]
    if V[-1]<=(n-1)*u:return finish(V,F(1,n*u)),'range'
    if len(V)>=2 and V[-2]<=(n-2)*u and V[-1]%(n*u)==0:
        return finish(V,F(1,n*u)+F(1,n*V[-1])),'spike'
    if V[-1]==n:
        h=n*(n+1)//2-sum(V)
        if 2<=h<=n//2:return finish(V,gap_time(n,h)),"one-hole"
    return None,None

def solve(V):
    """Iterative descent. Use first structurally guaranteed split. No backtracking."""
    V=tuple(V)
    if not V or any(type(v)!=int or not v for v in V):raise ValueError
    path=[]; reports=[]; stack=[]
    A=V
    while True:
        g=gcd(*A); U=tuple(sorted({abs(v)//g for v in A}))
        t,kind=simple(U)
        if t is not None:
            t=finish(A,t/g)
            leaf=(len(U)+1,kind); break
        n0=len(U)+1
        for P in menu(U):
            work=plan(U,P)
            if work and work['accepted']:break
        else:
            t=next((z for D in range(n0+1,2*n0+1) if (z:=vacancy(U,D)) is not None),None)
            if t is None:return None,dict(path=path,stopped=U)
            t=finish(A,t/g); leaf=(n0,"vacancy");break
        path.append((len(U)+1,P,len(work['X'])+1,work['cost']))
        stack.append((A,U,g,work))
        A=work['X']
    while stack:
        A,U,g,work=stack.pop()
        t,rec=bridge(U,work['P'],t)
        if t is None or rec['cost']>work['cost']:
            raise ArithmeticError("guaranteed lift failed")
        reports.append(rec)
        t=finish(A,t/g)
    return t,dict(path=path,leaf=leaf,returns=reports)


def gap_time(n,h):
    """1..n except h; also serves any list passing the same mod-D exclusions."""
    if not 2<=h<=n//2:raise ValueError
    m=(n+h-1)//h+1
    return F(m,m*h+1)

def strict_gap(n,h):
    """Classify which divisors admit a stricter child for the one-hole list."""
    if not 2<=h<=n//2:raise ValueError
    for P in range(2,n+1):
        D=P*(n//P+1)
        if D>n+h and gcd(D,h)==1:
            yield P,F(pow(h,-1,D),D)


def vacancy(V,D):
    """For n<D<=2n, find a free +- unit class by counting, without scanning numerators."""
    from bisect import bisect_right
    n=len(V)+1
    if not n<D<=2*n:raise ValueError
    occ=set()
    for v in V:
        r=v%D
        if r==0:return None
        if gcd(r,D)==1:occ.add(min(r,D-r))
    occ=sorted(occ)
    # factors of D only, D <= 2n. Inclusion-exclusion over the prime support.
    terms=[(1,1)]
    x=D;j=2
    while j*j<=x:
        if x%j==0:
            while x%j==0:x//=j
            terms.extend([(d*j,-c) for d,c in terms])
        j+=1
    if x>1:terms.extend([(d*x,-c) for d,c in terms])
    def missing(t):
        return sum(c*(t//d) for d,c in terms)-bisect_right(occ,t)
    lo=0;hi=(D-1)//2
    if not missing(hi):return None
    while hi-lo>1:
        m=(lo+hi)//2
        if missing(m):hi=m
        else:lo=m
    return finish(V,F(pow(hi,-1,D),D))
