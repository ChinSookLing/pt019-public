"""M5 round 2. Positive gate and separate rigorous window decisions."""
from itertools import combinations
from math import gcd
from gate_reference import inputs,accept,bad
from m5 import gate5,window,middle
from pair import pair

def vetoes(N,U,w,k):
    a=N*k+1;M=N*w
    return [v for v in U if min(a*v%M,-a*v%M)<w]

def duplicate(N,U,w,L,R):
    if R-L<1:return None
    active=[u for u in U if u!=w and bad(N,(u,),w,L,R)>0]
    for u,v in combinations(active,2):
        k=pair(N,w,u,v,L,R)
        if k is not None:return k
    return None

def descend(N,U,w,L,R):
    while R-L>1:
        mid=(L+R)//2
        if bad(N,U,w,L,mid)<mid-L:R=mid
        else:L=mid
    if vetoes(N,U,w,L):raise ArithmeticError('pigeonhole')
    return L

def decide(N,U,w,L,R,trace=None):
    """Nonempty index window. Return (hit,k), (empty,None), or (skip,None)."""
    if not (0<=L<R<=w):raise ValueError('window')
    excess=bad(N,U,w,L,R)-(R-L)
    if trace is not None:trace.append(('start',w,L,R,excess))
    if excess>(R-L).bit_length()-1:return 'skip',None
    if excess<0:return 'hit',descend(N,U,w,L,R)
    # Split at a duplicate. Search each interval once, preserving disjointness.
    remaining=excess
    pending=[(L,R)];clean=[]
    while pending and remaining>=0:
        l,r=pending.pop()
        k=duplicate(N,U,w,l,r)
        if k is None:
            clean.append((l,r))
            continue
        offenders=vetoes(N,U,w,k)
        if len(offenders)<2:raise ArithmeticError('pair')
        remaining-=len(offenders)-1
        if trace is not None:trace.append(('debit',k,offenders,remaining))
        if k+1<r:pending.append((k+1,r))
        if l<k:pending.append((l,k))
    if remaining<0:
        for l,r in sorted(clean+pending):
            if bad(N,U,w,l,r)<r-l:return 'hit',descend(N,U,w,l,r)
        raise ArithmeticError('accounting')
    if remaining!=0:raise ArithmeticError('remaining')
    return 'empty',None

def windows(N,U):
    e=next((u for u in U if u%2==0),None)
    for w in U:
        l,r=window(N,U[0],w)
        mid=(l+r)//2
        ranges=[(l,r),(l,mid),(mid,r)]
        if e is not None:ranges+=list(middle(N,e,w,l,r))
        for a,b in dict.fromkeys(ranges):
            if a<b:yield w,a,b

def gate2(V,trace=None):
    """Combine R1's sufficient cases, R2, then R1's optional choice."""
    V=tuple(V)
    N,W=inputs(V)
    g=gcd(*W);U=sorted({v//g for v in W})
    old=gate5(V)
    if old and old[-1]!='choice':return old
    todo=[]
    for w,l,r in windows(N,U):
        E=bad(N,U,w,l,r)-(r-l)
        if E<=(r-l).bit_length()-1:
            todo.append((E,l-r,w,l,r))
    for E,_,w,l,r in sorted(todo):
        status,k=decide(N,U,w,l,r,trace)
        if status=='hit':
            a=N*k+1;D=N*w*g
            if not accept(V,a,D):raise ArithmeticError('certificate')
            return a,D,w,k,'overlap'
    return old
