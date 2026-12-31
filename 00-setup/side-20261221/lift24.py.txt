"""A00. Prime-layer lift. Python 3.12 standard library. No range(P) reader.
The fixed 24 decision and the general supplied-witness interface are separate.
"""
from fractions import Fraction as F
from math import gcd, prod
from gates15 import finish, veto_prefix
from gates17 import problem, primes, rows, row, bisect_positive

def bounds(r):
    if type(r) is not int or r < 1:
        raise ValueError("positive exception budget required")
    C=1
    n=4*r+2
    for p in primes(r+1):
        C*=p**(r//(p-1))
        z=p
        while z<=r:
            z*=p
        n=max(n,2*z)
    return C,n

def active_ok(R,d,k):
    return all((pow(u.inv,-1,u.e)*k-u.z)%u.e>=u.size
               for u in R if d%u.e==0 and u.size)

def _read(B,n,t,q,stats):
    # Local k = base + step*j, 0<=j<q. B is the scaled list of charged speeds.
    def score(h):
        return h-sum(veto_prefix(v,n,t,q,h) for v in B)
    if score(q)<=0:
        raise ArithmeticError("nonpositive credit")
    j,steps=bisect_positive(q,score)
    stats["splits"]+=steps
    return j

def lift(V,s,P,r,a):
    """Given a residue a passing the C_r core, return (time, metadata)."""
    V,s,P=problem(V,s,P)
    C,n0=bounds(r)
    n=len(V)+1
    R=rows(V,s,P)
    d=gcd(P,C)
    if n<n0 or sum(u.offzero for u in R)>r:
        raise ValueError("outside general theorem")
    if type(a) is not int or not 0<=a<d or not active_ok(R,d,a):
        raise ValueError("invalid supplied core witness")
    stats=dict(d=d,a=a,layers=0,paid=0,free=0,wide=0,large=0,tail=0,splits=0)
    for p in primes(n):
        while (P//d)%p==0:
            new=d*p
            stats["layers"]+=1
            if any(new%u.e==0 and d%u.e for u in R):
                scale=P//new
                B=tuple(u.v//scale for u in R if new%u.e==0)
                q=p**(1+r//(p-1))
                assert new%q==0
                step=new//q
                base=a%step
                while True:
                    t=(s+F(base,P))*scale
                    # Every active row has v divisible by scale.
                    A=[row(v,n,t,q) for v in B]
                    # Fixed rows at this depth are old and safe.
                    if any(x.e==1 and x.size for x in A):
                        raise ArithmeticError("lost reference witness")
                    tags={x.r%p for x in A if x.size==1}
                    if 2*p>n:
                        # Here q=p>2r+1, each exceptional row vetoes <=2.
                        assert q==p
                        stats["large"]+=1
                        tags.update(x.inv*(x.z+j)%p for x in A if x.size>1
                                    for j in range(x.size))
                    if len(tags)<p:
                        c=0
                        while c in tags:
                            c+=1
                        base+=step*c
                        step*=p
                        q//=p
                        multi=[x.v for x in A if x.size>1]
                        stats["free"]+=1
                        if multi and q>1:
                            stats["wide"]+=1
                            j=_read(multi,n,(s+F(base,P))*scale,q,stats)
                            base+=step*j
                        break
                    if q==p:
                        raise ArithmeticError("last layer blocked")
                    # Enter the child containing the old witness.
                    base+=step*(((a-base)//step)%p)
                    step*=p
                    q//=p
                    stats["paid"]+=1
                a=base%new
            d=new
            if not active_ok(R,d,a):
                raise ArithmeticError("layer failed")
    T=P//d
    if T>1:
        pending=[u.v for u in R if d%u.e]
        stats["tail"]=len(pending)
        a+=d*_read(pending,n,s+F(a,P),T,stats)
    return finish(V,s+F(a,P)),dict(stats,k=a)

def fixed24(V,s,P):
    V,s,P=problem(V,s,P)
    R=rows(V,s,P)
    if len(V)+1<18 or sum(u.offzero for u in R)>3:
        raise ValueError("requires N>=18 and at most three off-zero rows")
    d=gcd(P,24)
    mask=live=(1<<d)-1
    for x in R:
        if d%x.e:
            continue
        pattern=mask//((1<<x.e)-1)
        for j in range(x.size):
            live &= ~(pattern<<(x.inv*(x.z+j)%x.e))
    if not live:
        return None,dict(empty=True,k=None,d=d)
    a=(live&-live).bit_length()-1
    t,info=lift(V,s,P,3,a)
    return t,dict(info,empty=False)

