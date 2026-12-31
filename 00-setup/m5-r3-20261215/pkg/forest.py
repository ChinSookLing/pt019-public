"""PT-019 M5 R3. Exact integer counts. No scan over candidate times."""
from math import gcd,isqrt
from itertools import combinations
from gate_reference import inputs,accept,floor_sum,bad
from round2 import windows,gate2

def affine_sum(n,m,a,b):
    """Allow signed slopes and offsets."""
    qa,a=divmod(a,m);qb,b=divmod(b,m)
    return qa*n*(n-1)//2+qb*n+floor_sum(n,m,a,b)

def cycle(N,w,u,v,start=0,step=1):
    """Exact joint veto count over k=start+step*j, j=0..w/step-1."""
    if w%step or not 0<=start<step:raise ValueError('coset')
    h=w//step
    def row(x):
        g=gcd(x,h)
        f=N*step*g
        b=x*(N*start+1)
        return h//g,x//g,-((w-1+b)//f),(w-1-b)//f
    p,a,l,r=row(u);q,b,s,t=row(v)
    if l>r or s>t:return 0
    d=gcd(p,q)
    c=(b*pow(a,-1,d))%d if d>1 else 0
    n=r-l+1
    pairs=affine_sum(n,d,-c,t-c*l)-affine_sum(n,d,-c,s-1-c*l)
    return pairs*(h//((p//d)*q))

def stride(w,u,m):
    """Convergent via Euclidean remainders. q<=floor(sqrt(m))."""
    cap=isqrt(m)
    a,b=w,u%w
    p,q=0,1
    while b:
        t,r=divmod(a,b)
        h=p+t*q
        if h>cap:break
        a,b,p,q=b,r,q,h
    e=u*q%w
    if e*2>w:e-=w
    if abs(e)*(cap+1)>w:raise ArithmeticError('stride bound')
    return q,e

def runs(N,w,u,L,R):
    """Disjoint k progressions (start, step, length) for one veto set."""
    q,e=stride(w,u,R-L)
    A=N*abs(e); M=N*w
    for i in range(q):
        k=L+i
        n=(R-k+q-1)//q
        x=(u*(N*k+1)*(1 if e>=0 else -1))%M
        if A==0:
            if min(x,M-x)<w:yield k,q,n
            continue
        first=-((w-1-x)//M)
        last=(x+A*(n-1)+w-1)//M
        for z in range(first,last+1):
            lo=max(0,-((x+w-1-M*z)//A))
            hi=min(n-1,(M*z+w-1-x)//A)
            if lo<=hi:yield k+q*lo,q,hi-lo+1

def intersect(N,w,parts,v):
    M=N*w;ans=0
    for k,q,n in parts:
        b=(N*k+1)*v%M
        if n==1:
            ans+=int(b<w or b>M-w)
        else:
            a=(N*v*q)%M
            ans+=n+floor_sum(n,M,a,b+w-1)-floor_sum(n,M,a,b+M-w)
    return ans

def common(N,w,u,v,L,R):
    if not 0<=L<R<=w:raise ValueError('window')
    if L==0 and R==w:return cycle(N,w,u,v)
    return intersect(N,w,runs(N,w,u,L,R),v)

def edges(N,U,w,L,R):
    active=[u for u in U if u!=w]
    if L==0 and R==w:
        return [(cycle(N,w,u,v),u,v) for u,v in combinations(active,2)]
    rows=[]
    for u in active:
        P=list(runs(N,w,u,L,R))
        if P:rows.append((len(P),u,P))
    rows.sort()
    return [(intersect(N,w,P,v),u,v) for (_,u,P),(_,v,_) in combinations(rows,2)]

def maxforest(weighted):
    """Maximum weight, omit all zero edges."""
    parent={}
    def root(x):
        while x in parent:x=parent[x]
        return x
    chosen=[]
    for weight,u,v in sorted(weighted,reverse=True):
        if weight<=0:break
        a,b=root(u),root(v)
        if a!=b:
            parent[a]=b
            chosen.append((weight,u,v))
    return chosen

def tree_sum(N,w,F,L,R):
    return sum(common(N,w,u,v,L,R) for _,u,v in F)

def recover(N,U,w,L,R,F):
    # F must satisfy the strict root inequality. Keep it fixed.
    while R-L>1:
        H=(L+R)//2
        if bad(N,U,w,L,H)-tree_sum(N,w,F,L,H)<H-L:R=H
        else:L=H
    if bad(N,U,w,L,R)!=0:raise ArithmeticError('recovery failed')
    return L

def solve(V,split=1):
    """New gate only. split=1 uses the R2 windows. split>1 uses separate leaf trees."""
    V=tuple(V)
    N,W=inputs(V);g=gcd(*W)
    U=sorted({v//g for v in W})
    if split not in (1,2,4):raise ValueError('split')
    for w,L,R in windows(N,U):
        E=bad(N,U,w,L,R)-(R-L)
        if E<0:
            parts=[(L,R,[])]
        else:
            parts=[]
            for i in range(split):
                l=L+(R-L)*i//split;r=L+(R-L)*(i+1)//split
                if l<r:parts.append((l,r,maxforest(edges(N,U,w,l,r))))
        debit=sum(c for _,_,F in parts for c,u,v in F)
        if debit>E:
            for l,r,F in parts:
                if bad(N,U,w,l,r)-sum(c for c,u,v in F)<r-l:
                    k=recover(N,U,w,l,r,F)
                    a,D=N*k+1,N*w*g
                    if not accept(V,a,D):raise ArithmeticError('original certificate')
                    return (a,D,w,k,L,R,E,debit,parts)
            raise ArithmeticError('forest partition')
    return None

def coset_recover(V,w):
    """Optional full-anchor gate for normalized w with prime factors <=7."""
    V=tuple(V)
    N,W=inputs(V);g=gcd(*W);U=sorted({x//g for x in W})
    if w not in U:raise ValueError('anchor')
    h=w;ps=[]
    for p in (2,3,5,7):
        while h%p==0:
            h//=p;ps.append(p)
    if h!=1:return None
    F=maxforest(edges(N,U,w,0,w))
    def score(a,b):
        return (sum(cycle(N,w,u,u,a,b) for u in U)-
                sum(cycle(N,w,u,v,a,b) for _,u,v in F))
    if score(0,1)>=w:return None
    a,b=0,1
    for p in ps:
        for j in range(p):
            if score(a+j*b,b*p)<w//(b*p):
                a,b=a+j*b,b*p
                break
        else:raise ArithmeticError('coset invariant')
    A,D=N*a+1,N*w*g
    if not accept(V,A,D):raise ArithmeticError('coset verification')
    return A,D
