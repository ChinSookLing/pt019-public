"""PT-019 R22. Conflict-driven exact selection on a rank-two anchor grid.
Public API: first(V,B=None,A=2) for a chronological result or certified lower
frontier. Exact integers. No solver from R19--21 is called.
"""
from math import gcd,ceil,floor
from fractions import Fraction as F
from collections import Counter,defaultdict
if not __debug__:raise RuntimeError("assertions required")

def fs(n,m,a,b):
    # R15 signed floor sum, Euclidean descent
    total=0
    while True:
        q,a=divmod(a,m);total+=q*n*(n-1)//2
        q,b=divmod(b,m);total+=q*n
        v=a*n+b
        if v<m:return total
        n,b=divmod(v,m);m,a=a,m

def center(x,v):return (x+v//2)%v-v//2
def cd(a,b):return -((-a)//b)

def windows(r,v,B,T):
    """All integer W in [0,v-1] with |r-aW|_v <= T for some |a|<=B."""
    if abs(center(r,v))<=T:return [(0,v-1)]
    tmp=[]
    for m in range(1,B+1):
        for u in {r%v,-r%v}:
            for h in range(m):
                l=cd(u+h*v-T,m);z=(u+h*v+T)//m
                if l<=z:tmp.append((l,z))
    out=[]
    for l,z in sorted(tmp):
        if out and out[-1][1]+1>=l:
            out[-1]=(out[-1][0],max(out[-1][1],z))
        else:out.append((l,z))
    return out

def intersect(P,Q):
    i=j=0;out=[]
    while i<len(P) and j<len(Q):
        l=max(P[i][0],Q[j][0]);u=min(P[i][1],Q[j][1])
        if l<=u:out.append((l,u))
        if P[i][1]<Q[j][1]:i+=1
        else:j+=1
    return out

def guide(V,v,d,B,J):
    T=min(v//2,B*v//max(1,J))
    P=[(0,v-1)]
    for w in V:
        P=intersect(P,windows(d*w,v,B,T))
        if not P:return None
    # first endpoint is enough, a few legal alternatives reduce work
    options={P[0][0],P[-1][1]}
    for w in V:
        for W in (d*w%v,-d*w%v):
            if any(l<=W<=r for l,r in P):options.add(W)
    def rep(w,W):
        pairs=((a,center(d*w-a*W,v)) for a in range(-B,B+1))
        return min(((a,b) for a,b in pairs if abs(b)<=T),
                   key=lambda p:(abs(p[0])*v+abs(p[1])*J,abs(p[0]),p))
    def choice(W):
        pairs=tuple(rep(w,W) for w in V)
        return sum(abs(a)*v+abs(b)*J for a,b in pairs),W,pairs
    _,W,pairs=min(choice(W) for W in options)
    return W,pairs

def line(a,b,d):
    if d<0:a,b,d=-a,-b,-d
    g=gcd(a,b,d)
    return a//g,b//g,d//g
def value(f,t):return F(f[0]*t+f[1],f[2])

def hits(W,v,L,U,s,t):
    """Sum lattice hits for j=s,...,t inclusive between affine bounds."""
    if s>t:return 0
    a,b,c=L;d,e,f=U;n=t+1-s
    A=W*c-a;B=d-W*f
    return n+fs(n,v*c,A,A*s-b)+fs(n,v*f,B,B*s+e)
def read(W,v,L,U,s,t):
    if not hits(W,v,L,U,s,t):return None
    while s<t:
        m=(s+t)//2
        if hits(W,v,L,U,s,m):t=m
        else:s=m+1
    assert value(L,s)<=W*s%v<=value(U,s)
    return s

def strips(N,V,v,k0,d,J,model,stats):
    """Earliest j in [0,J] meeting the active rows on k=k0+d*j."""
    W,pairs=model
    rows=[];cuts={0,J+1};lines=set()
    base=(line(0,0,1),line(0,v-1,1))
    lines.update(base)
    for w,(a,b) in zip(V,pairs,strict=True):
        assert (a*W+b-d*w)%v==0
        beta=w*(N*k0+1)
        low=min(0,a*(v-1))+min(0,b*J)
        high=max(0,a*(v-1))+max(0,b*J)
        bands=[]
        for p in range(cd(N*low+beta-(N-1)*v,N*v),(N*high+beta-v)//(N*v)+1):
            l=p*v+cd(v-beta,N);u=p*v+((N-1)*v-beta)//N
            if l>u:continue
            if a:
                ll=line(-b,l,a);rr=line(-b,u,a)
                if a<0:ll,rr=rr,ll
                bands.append((ll,rr))
            elif b:
                i,j=(cd(l,b),u//b) if b>0 else (cd(u,b),l//b)
                i=max(i,0);j=min(j,J)
                if i<=j:cuts.update((i,j+1));bands.append((i,j))
            elif l<=0<=u:bands.append((0,J))
        if not bands:return None
        if a:
            for ll,rr in bands:lines.update((ll,rr))
        rows.append((a,bands))
    lines=sorted(lines)
    stats['max_lines']=max(stats['max_lines'],len(lines))
    for i,(a,b,c) in enumerate(lines):
        for e,f,g in lines[:i]:
            det=a*g-e*c
            if det:
                x=(f*c-b*g)//det
                if 0<=x<=J:cuts.update((x,x+1))
    cuts=sorted(cuts)
    for s,u in zip(cuts,cuts[1:]):
        stats['cells']+=1
        ranges=[base];need=1
        for a,bands in rows:
            if a:
                ranges.extend(bands);need+=1
            elif not any(i<=s<=j for i,j in bands):break
        else:
            # Intervals of a row are disjoint. Closed ends start before removal.
            marks=defaultdict(list)
            for L,U in ranges:
                marks[L].append(1);marks[U].append(-1)
            level=0;left=None;best=None
            groups=defaultdict(list)
            for z in marks:groups[value(z,s)].append(z)
            for x in sorted(groups):
                G=groups[x];z=G[0]
                on=sum(marks[f].count(1) for f in G)
                off=sum(marks[f].count(-1) for f in G)
                if level+on==need:
                    if left is None:left=z
                    if off:
                        stats['bands']+=1
                        j=read(W,v,left,z,s,u-1)
                        if j is not None and (best is None or j<best):best=j
                        left=None
                level+=on-off
            assert level==0
            if best is not None:return best
    return None

def bad(N,v,k,V):
    D=N*v
    return [w for w in V if min(w*(N*k+1)%D,-w*(N*k+1)%D)<v]

def block(N,V,v,k0,d,J,B,stats):
    active=[];log=[];j=0
    while True:
        failed=bad(N,v,k0+d*j,V)
        if not failed:return 'hit',j,log
        # Choose the deepest failure, tie by smaller velocity.
        w=min(failed,key=lambda w:(min((N*(k0+d*j)+1)*w%(N*v),-(N*(k0+d*j)+1)*w%(N*v)),w))
        assert w not in active
        active.append(w);stats['conflicts']+=1
        if j==J:
            log.append((j,w,None,None));return 'empty',None,log
        m=guide(active,v,d,B,J)
        if not m:
            log.append((j,w,None,None));return 'open',j+1,log
        new=strips(N,active,v,k0,d,J,m,stats)
        log.append((j,w,m[0],new))
        if new is None:return 'empty',None,log
        assert new>j and not bad(N,v,k0+d*new,active)
        j=new

def anchor(N,V,v,L,R,B,A,stats):
    lo=max(0,cd(N*v*L.numerator-L.denominator,N*L.denominator))
    hi=min(v-1,(N*v*R.numerator-R.denominator)//(N*R.denominator))
    if hi<lo:return None,None,[]
    logs=[];uncertain=lo;ans=None
    for d in range(1,min(A,hi-lo+1)+1):
        if d>1 and d>=hi-lo+1:break
        pending=[];hits=[];lines=[]
        for k0 in range(lo,min(lo+d,hi+1)):
            state,j,hist=block(N,V,v,k0,d,(hi-k0)//d,B,stats)
            lines.append((k0,state,hist))
            if state=='hit':hits.append(k0+d*j)
            if state=='open':pending.append(k0+d*j)
        logs.append((d,lines))
        if hits:ans=min([*hits]+([] if ans is None else [ans]))
        if not pending:return ans,None,logs
        uncertain=max(uncertain,min(pending))
        if ans is not None and ans<=uncertain:return ans,None,logs
    return ans,uncertain,logs

def first(V,B=None,A=2,L=F(0),R=F(1,2)):
    """Retain original N when merging equal absolute speeds. No gcd division."""
    V=tuple(V)
    if not V or any(type(v)!=int or not v for v in V):raise ValueError
    if not 0<=L<=R<1 or type(L) not in (int,F) or type(R) not in (int,F):raise ValueError
    N=len(V)+1
    if B is None:B=N
    if type(B)!=int or B<1 or type(A)!=int or A<1:raise ValueError
    U=sorted(set(map(abs,V)))
    L=max(F(L),F(1,N*U[0]));R=F(R)
    stats=Counter();ans=None;pending=[];record=[]
    def time(v,k):return F(N*k+1,N*v)
    if L<=R:
        if all(N*min(L*w%1,-L*w%1)>=1 for w in U):ans=L
        for v in U:
            if ans==L:break
            a,q,log=anchor(N,U,v,L,R if ans is None else ans,B,A,stats)
            record.append((v,log))
            if a is not None:ans=min(time(v,a),ans) if ans else time(v,a)
            if q is not None:pending.append(time(v,q))
    if ans is not None:assert all(N*min(ans*w%1,-ans*w%1)>=1 for w in U)
    q=min(pending,default=None)
    exact=q is None or (ans is not None and ans<=q)
    return ans,exact,q,dict(stats),record

