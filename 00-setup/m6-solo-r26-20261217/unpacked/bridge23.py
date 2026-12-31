"""Single release followed by a finite family of windows. No scans."""
from fractions import Fraction as F
from gate22 import first
from lift22 import lift,forge

def safe(n,w,t):
    return n*min(t*w%1,-t*w%1)>=1

def release(n,U,q):
    return max([q]+[F(n*((w*q+F(1,2))//1)+1,n*w) for w in U if not safe(n,w,q)])

def trials(V,q):
    n=len(V)+1
    U=sorted(set(map(abs,V)))
    s=release(n,U,q)
    end=F(1,2)
    if s>end:return
    if all(safe(n,w,s) for w in U):
        yield dict(s=s,t=s,upper=s,R=s)
        return
    cap=min(end-s,F(n,U[-3])) if len(U)>=3 else end-s
    cuts={cap}
    for w in U:
        if safe(n,w,s):
            x=F(n*(s*w//1)+n-1,n*w)-s
            if 0<x<cap:cuts.add(x)
    for T in sorted(cuts,reverse=True):
        u,b=lift(V,s,T)
        row=dict(s=s,R=s+T,upper=u,slack=b['M']+1-b['cost'],size=b['M']+1)
        if u is not None:
            t,e,*_=first(V,L=s,R=u,A=1,B=n)
            assert e and t is not None and s<=t<=u
            row['t']=t
            yield row
            return
        yield row

def solve(V):
    V=tuple(V)
    a,e,q,*_=first(V)
    if e:return a,'first' if a else 'empty'
    for row in trials(V,q):
        if 't' in row:return row['t'],'bridge'
    if a:return a,'witness'
    t,_,_=forge(V)
    return t,'witness' if t else 'OPEN'

def prefix(V):
    """One exact short window per prefix, retaining N by padding."""
    V=tuple(V)
    if not V or any(type(w)!=int or not w for w in V):raise ValueError
    U=sorted(set(map(abs,V)))
    n=len(V)+1
    H=F(1,2)
    s=F(1,n*U[0])
    log=[]
    for j in range(1,len(U)+1):
        W=U[:j]
        s=release(n,W,s)
        if s>H:return None,'empty',log
        R=min(H,s+F(n,W[-3])) if j>=3 else H
        t,e,*_=first(W+[W[0]]*(n-1-j),L=s,R=R,A=1)
        assert e
        log.append((j,s,R,t))
        if t is None and R==H:return None,'empty',log
        s=R if t is None else t
    return (t,'exact',log) if t else (None,'OPEN',log)

def combined(V):
    V=tuple(V)
    t,status=solve(V)
    if status in ('first','bridge','empty'):return t,status
    b,k,_=prefix(V)
    if k=='empty':assert not t
    return (b,k) if k!='OPEN' else (t,status)
