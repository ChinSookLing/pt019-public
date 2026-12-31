"""A00 R19. Conditional selector with deterministic gate order. No scan over speeds' periods."""
from fractions import Fraction as F
from math import gcd
from gates15 import finish,select15,structure
from gates16 import solve16
from gates17 import rows,prime_power,primes
from projection17 import integrated
from construct import single,half
from gate18 import simple,menu,plan,bridge,vacancy
from lift24 import fixed24
from pivot19 import pivot
if not __debug__:raise RuntimeError("assertions required")

def normalized(V):
    V=tuple(V)
    if not V or any(type(v)!=int or v==0 for v in V):raise ValueError
    g=gcd(*V)
    return g,tuple(sorted({abs(v)//g for v in V}))

def orbit(V,P,d):
    """Find a compatible reduced denominator d on the gcd-normalized child."""
    V=tuple(V);Q=tuple(x for x in V if x%P==0)
    if P<2 or not 0<len(Q)<len(V):raise ValueError
    G=gcd(*Q)
    if not 2<=d<=len(Q)+1 or any((x//G)%d==0 for x in Q):raise ValueError
    t,rec=pivot(V,0,G*d,d)
    out=dict(rec,P=P,G=G,d=d)
    if t is not None:
        k=int(t*P); s=finish([x//P for x in Q],t*P-k)
        assert (s+k)/P==t
        out.update(s=s,shift=k)
    return t,out

def supplied(V,P,u):
    """All lifts of a supplied normalized child phase u."""
    V=tuple(V);Q=tuple(x for x in V if x%P==0)
    if P<2 or not 0<len(Q)<len(V):raise ValueError
    G=gcd(*Q)
    u=finish([x//G for x in Q],F(u))
    t,rec=pivot(V,u/G,G)
    out=dict(rec,P=P,G=G,u=u)
    if t is not None:
        k=int(t*P); s=finish([x//P for x in Q],t*P-k)
        assert (s+k)/P==t
        out.update(s=s,shift=k)
    return t,out

def anchor(V,W):
    """Earliest endpoint candidate grid; empty=True only applies to this grid."""
    V=tuple(V);n=len(V)+1
    if W not in V or W<1:raise ValueError
    return pivot(V,F(1,n*W),W)

def early(U):
    t,kind=simple(U)
    if t is not None:return t,kind
    t=select15(U)
    if t is not None:return t,"R15"
    t=solve16(U)
    if t is not None:return t,"R16"
    out=single(U)
    if out is not None:return out[0],"prime-single"
    out=half(U)
    if out is not None:return out[0],"prime-half"
    data=structure(U)
    if data is not None:
        A,s,H,B=data
        P=gcd(A[-1],*H)
        if len(U)+1>=18 and sum(r.offzero for r in rows(U,s,P))<=3:
            t,_=fixed24(U,s,P)
            if t is not None:return t,"24"
        t,_=integrated(U,s,P)
        if t is not None:return t,"R17-grid"
    for p in primes(len(U)+1):
        t,_=prime_power(U,p)
        if t is not None:return t,"R17-power"
    return None,None

def last(U,meta):
    n=len(U)+1
    for D in range(n+1,2*n+1):
        t=vacancy(U,D)
        if t is not None:return t,"vacancy"
    seen=set()
    for P in menu(U):
        Q=tuple(v for v in U if v%P==0)
        if not 0<len(Q)<len(U):continue
        G=gcd(*Q)
        if G in seen:continue
        seen.add(G)
        X=tuple(v//G for v in Q)
        for d in range(len(X)+1,1,-1):
            if any(x%d==0 for x in X):continue
            meta['orbits']+=1
            t,r=orbit(U,P,d)
            if t is not None:
                meta['lift']=r
                return t,'orbit'
        u,_=simple(X)
        if u is not None and u.denominator>len(X)+1:
            meta['supply']+=1
            t,r=supplied(U,P,u)
            if t is not None:
                meta['lift']=r
                return t,'supplied'
    for w in U:
        if any(v%(n*w)==0 for v in U):continue
        meta['anchors']+=1
        t,r=anchor(U,w)
        if t is not None:
            meta['anchor']=(w,r)
            return t,"anchor"
        if r['empty'] is None:meta['unknown'].append(w)
    return None,None

def core19(V):
    """Partial selector. A stopped child triggers all local fallback gates as we unwind."""
    V=tuple(V)
    A=V
    meta=dict(stages=[],orbits=0,supply=0,anchors=0,unknown=[],leaf=None)
    stack=[]
    while True:
        g,U=normalized(A)
        t,kind=early(U)
        if t is not None:break
        for P in menu(U):
            cert=plan(U,P)
            if cert and cert['accepted']:break
        else:
            t,kind=last(U,meta)
            break
        meta['stages'].append((len(U)+1,P,len(cert['X'])+1))
        stack.append((A,g,U,P))
        A=cert['X']
    if t is not None:t=finish(A,t/g)
    while stack:
        A,g,U,P=stack.pop()
        if t is not None:
            t,_=bridge(U,P,t)
            if t is None:raise ArithmeticError('promised bridge')
        else:
            meta['unknown']=[]
            t,kind=last(U,meta)
        if t is not None:t=finish(A,t/g)
    meta['leaf']=kind
    if t is None and not meta['unknown']:
        meta['isolate_all_empty']=True
    return t,meta

def forge(V):
    """One tentatively selected scale child per level, then core19 if needed."""
    from scale19 import choose,transfer,bands
    A=tuple(V)
    stack=[];path=[];miss=0
    while True:
        g,U=normalized(A)
        t=bands(U)
        if t is not None:
            t=finish(A,t/g);meta=dict(leaf="bands",stages=[]);break
        t,kind=simple(U)
        if t is not None:
            t=finish(A,t/g)
            meta=dict(leaf=kind,stages=[])
            break
        z=choose(U)
        if z is None:
            t,meta=core19(A)
            break
        B,log=z
        child=tuple(sorted(set(B)))
        assert (len(child),max(child))<(len(U),max(U))
        stack.append((A,g,U,B,log))
        A=child
    while stack:
        A,g,U,B,log=stack.pop()
        if t is not None:
            t,proof=transfer(U,B,t)
            if t is not None:
                t=finish(A,t/g)
                path.append(dict(log,**proof))
                continue
            if log['mode']!='ratio':raise ArithmeticError('margin proof violation')
        miss+=1
        t,meta=core19(A);path=[]
    return t,dict(meta,scale=path,scale_misses=miss)
