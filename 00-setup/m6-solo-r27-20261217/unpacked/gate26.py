from fractions import Fraction as F
from math import lcm
from itertools import combinations
from cones26 import count
from gate25 import norm,ok,bands,setup,trim,C
if not __debug__:raise RuntimeError('assertions required')

def box(A,b,h,low,high):
    A.extend([tuple(h),tuple(-x for x in h)])
    b.extend([high,-low])

def rectangular(m,tests,stats=None):
    """tests (a,b,P,s): 0 <= (ai+b)%P < s."""
    if m<=0 or any(s<=0 for a,b,P,s in tests):return 0
    rows=[r for r in tests if r[3]<r[2]]
    if not rows:return m
    d=1+len(rows);A=[];b=[]
    box(A,b,[1]+[0]*(d-1),0,m-1)
    for i,(a,B,P,s) in enumerate(rows,1):
        h=[a]+[0]*(d-1);h[i]=-P
        box(A,b,h,-B,s-1-B)
    return count(A,b,stats)

def piece(H,tests,stats=None):
    m,a,b,c,d=H
    if any(s<=0 for P,B,s in tests):return 0
    if m==1:return rectangular(d-b+1,[(1,b+B,P,s) for P,B,s in tests],stats)
    if a==c and b==d:return rectangular(m,[(a,b+B,P,s) for P,B,s in tests],stats)
    rows=[r for r in tests if r[2]<r[0]]
    if not rows:return m*(d-b+1)+(c-a)*C(m)
    e=len(rows);A=[];y=[]
    box(A,y,[1,0]+[0]*e,0,m-1)
    A.extend([(a,-1)+tuple([0]*e),(-c,1)+tuple([0]*e)])
    y.extend([-b,d])
    for i,(P,B,s) in enumerate(rows,2):
        h=[0,1]+[0]*e;h[i]=-P
        box(A,y,h,-B,s-1-B)
    return count(A,y,stats)

def tree(weights,n):
    parent=list(range(n))
    def root(i):
        while parent[i]!=i:i=parent[i]
        return i
    edges=[]
    for i,j in sorted(weights,key=lambda e:-weights[e]):
        x,y=root(i),root(j)
        if x!=y:
            edges.append((i,j));parent[x]=y
    return edges

def search(n,M,base,pair,exact=None):
    """Integer domain [0,M), base gives support size and individual vetoes."""
    info={}
    size,votes=base(0,M)
    raw=size-sum(votes)
    if exact is not None:
        def score(l,r):return exact(l,r)
        total=score(0,M)
        info['exact']=True
    else:
        weights={(i,j):pair(0,M,i,j) for i,j in combinations(range(n),2)}
        edges=tree(weights,n)
        def score(l,r):
            s,z=base(l,r)
            return s-sum(z)+sum(pair(l,r,i,j) for i,j in edges)
        total=raw+sum(weights[e] for e in edges)
        info.update(edges=edges,weights=weights,exact=n<=2)
    info.update(size=size,votes=votes,raw=raw,total=total,steps=0)
    if total<=0:
        info['state']='empty' if info['exact'] or not size else 'OPEN'
        return None,info
    l=0;r=M
    while r-l>1:
        m=(l+r)//2
        if score(l,m)>0:r=m
        else:l=m
        info['steps']+=1
    assert score(l,r)==1
    info['state']='first' if info['exact'] else 'witness'
    return l,info

def train(V,paid,start,K,M,T,full=False):
    """Assumes all other rows safe throughout each window."""
    V=tuple(V);N,U=norm(V)
    start,T=F(start),F(T)
    assert K>0 and M>=1 and T>=0 and 0<=start and start+F(M-1,K)+T<1
    D=lcm(N,K,start.denominator,T.denominator);g=D//N
    bad=[];good=[]
    for w in paid:
        a=w*(D//K);e=int(D*T*w);B=int(start*w*D)
        bad.append((a,B+g+e-1,D,2*g+e-1))
        good.append((a,B-g,D,D-2*g-e+1))
    def test(l,r,rows):
        return rectangular(r-l,[(a,b+a*l,P,s) for a,b,P,s in rows])
    def base(l,r):return r-l,[test(l,r,[v]) for v in bad]
    def pair(l,r,i,j):return test(l,r,[bad[i],bad[j]])
    z,info=search(len(bad),M,base,pair,(lambda l,r:test(l,r,good)) if full else None)
    if z is None:return None,info
    t=start+F(z,K)
    assert all(F(1,N)<=w*t%1<=1-F(1,N)-w*T for w in U)
    return t,info

def slab(V,W,L,R,full=False):
    V=tuple(V);N,U=norm(V)
    W=set(W);assert W and W<=set(U)
    tail=sorted(set(U)-W)
    end,rows=bands(N,W,L,R)
    D,score=setup(N,U,tail,rows)
    data=[(m,int(a*D),int(b*D),int(c*D),int(d*D)) for m,a,b,c,d in rows]
    bad=[];good=[]
    for w in tail:
        P=D//w;g=P//N
        bad.append((P,g-1,2*g-1));good.append((P,-g,P-2*g+1))
    def test(l,r,tests):
        return sum(piece(G,tests) for H in data for G in trim(H,l,r-1))
    def base(l,r):return score(l,r-1)[:2]
    def pair(l,r,i,j):return test(l,r,[bad[i],bad[j]])
    q,info=search(len(tail),D,base,pair,(lambda l,r:test(l,r,good)) if full else None)
    info.update(D=D,end=end)
    if q is None:return None,info
    t=F(q,D)
    assert ok(N,V,t) and L<=t<=end
    return t,info

def decide(V):
    """Exact half-period count and first time. Exponential or worse in dimension."""
    V=tuple(V);N,U=norm(V);D=N*lcm(*U);g=D//N
    def prefix(h):
        return rectangular(h,[(w,-g,D,D-2*g+1) for w in U])
    l=0;r=D//2+1
    size=prefix(r)
    if not size:return None,0
    while r-l>1:
        m=(l+r)//2
        if prefix(m):r=m
        else:l=m
    t=F(l,D)
    assert ok(N,V,t) and 0<t<=F(1,2)
    return t,size

def starts(V):
    """Partition safe components by the least active left endpoint."""
    V=tuple(V);N,U=norm(V)
    totals=[];best=None
    for v in U:
        D=N*v
        tests=[(N*w,w-v-int(w<v),D,D-2*v+1-int(w<v)) for w in U if w!=v]
        h=rectangular(v,tests)
        totals.append(h)
        if not h:continue
        l=0;r=v
        while r-l>1:
            m=(l+r)//2
            if rectangular(m,tests):r=m
            else:l=m
        t=F(N*l+1,D)
        assert ok(N,V,t)
        best=t if best is None else min(best,t)
    return best,totals
