"""PT-019 M6 R21. Partial construction. Exact arithmetic only."""
from fractions import Fraction as F
from math import ceil,floor,gcd
if not __debug__:raise RuntimeError("assertions required")
def ok(N,V,t):
    a,d=t.numerator,t.denominator
    return all(N*min(a*v%d,-a*v%d)>=d for v in V)

def horizon(N,r):
    if not 0<=2*r<=N or N<2:raise ValueError('half condition')
    if r==0:return F(0)
    if 2*r<N:return F(2*r*(N-2),N*(N-2*r))
    if r==1:return F(1)
    return F(5*(8*r**(r+1))**(r-1))

def cap(N,r):
    steps=0
    for j in range(1,r+1):
        m=floor(horizon(N,j))+1
        steps=m+(m+1)*steps
    return steps

def walk(N,V,start=0,ph=None):
    """First feasible time >= start. At most half. ph unwrapped initial offsets."""
    V=tuple(V);r=len(V)
    if N<2 or 2*r>N or any(type(v)!=int or v<1 for v in V):raise ValueError
    if ph is None:ph=[0]*r
    if len(ph)!=r:raise ValueError
    pairs=sorted(zip(V,map(F,ph)))
    start=t=F(start);a=F(1,N);steps=0
    while True:
        for v,f in pairs:
            u=(t*v+f)%1
            if a<=u<=1-a:continue
            t+=((a-u)%1)/v
            steps+=1
            break
        else:
            assert not r or (t-start)*min(V)<=horizon(N,r)
            assert steps<=cap(N,r)
            return t,steps

def slab(N,V,L,R):
    """First safe point up to first change of cyclic order, incl. both ends."""
    L,R=F(L),F(R)
    if not V or not L<=R or N<2 or min(V)<=0:raise ValueError
    a=F(1,N)
    p=sorted(set(V),key=lambda v:(v*L%1,v))
    gaps=[];end=R
    for i,x in enumerate(p):
        y=p[(i+1)%len(p)]
        h=floor(y*L)-floor(x*L)-int(i+1==len(p))
        E=y-x
        if E<0:end=min(end,F(h,E))
        gaps.append((x,y,h))
    assert end>=L and (end>L or R==L)
    winners=[]
    for x,y,h in gaps:
        E=y-x
        l,u=L,end
        if E>0:l=max(l,(h+2*a)/E)
        if E<0:u=min(u,(h+2*a)/E)
        if l>u or (E==0 and -h<2*a):continue
        z=ceil(x*l+a)
        t=max(l,(z+h+a)/y)
        if t<=u:
            assert x*t+a<=z<=y*t-h-a
            winners.append((t,x,y,h,z))
    if not winners:return None,end,None
    t,x,y,h,z=min(winners)
    assert ok(N,V,t)
    return t,end,(x,y,h,z)

def window(N,V,L,R,budget=1):
    if budget<1:raise ValueError
    for j in range(1,budget+1):
        t,end,edge=slab(N,V,L,R)
        if t is not None:return t,t,j,edge
        if end==R:return None,end,j,None
        L=end
    return None,end,budget,None

def join(N,S,B,s):
    """Transfer the entire slow cell to the fast set, limited to half."""
    s=F(s);a=F(1,N)
    if len(B)*2>N or not S or not ok(N,S,s):raise ValueError
    L=max((floor(v*s)+a)/v for v in S)
    R=min((floor(v*s)+1-a)/v for v in S)
    t,ct=walk(N,B,L)
    if t<=R:
        assert ok(N,S+B,t)
        return t,(L,R,ct)
    return None,(L,R,ct)

def middle(U):
    """For normalized positive list U. No recursion, no small-N oracle."""
    N=len(U)+1;k=N//2
    if N<3:raise ValueError
    S,B=U[:-k],U[-k:]
    s,j=walk(N-1,S)
    t,meta=join(N,S,B,s)
    flag=2*B[0]>=N*(N-1)*horizon(N,k)*S[-1]
    assert t is not None or not flag
    return t,(flag,s,j,meta)

def forge(V):
    V=tuple(V)
    if not V or any(type(v)!=int or v==0 for v in V):raise ValueError
    g=gcd(*V)
    U=tuple(sorted(set(abs(v)//g for v in V)))
    N=len(U)+1
    if N==2:t,name,meta=F(1,2),'single',()
    else:
        u=U[0];L=F(1,N*u)
        j=sum(v<=max(1,N-3)*u for v in U)
        R=min(F(N-1,N*U[j-1]),F(1,2))
        if j==len(U):t,meta=L,()
        else:t,*meta=window(N,U[j:],L,R,1+(len(U)-j)*(len(U)-j-1)//2)
        name='order'
        if t is None:
            t,meta=middle(U)
            name='middle'
        if t is None:
            t,through,j,e=window(N,U,L,F(1,2),1+len(U)*(len(U)-1)//2)
            meta=(meta,through,j,e)
            if t is None:return None,'OPEN',meta
            name='full-order'
    assert 0<t<1 and ok(N,U,t) and ok(len(V)+1,V,t/g)
    return t/g,name,meta

def hard(N,K):
    if N<5 or K%N:raise ValueError
    m=N//2+1
    l=N-m
    D=l*(N-2)
    if K<D+2*N*N:raise ValueError
    slow=tuple(range(1,l))
    fast=tuple(K-i*(N-2) for i in range(l+1))
    if N%2==0:fast+=(K-1,)
    return slow,tuple(sorted(fast))

def closed(N,K):
    S,B=hard(N,K)
    a=B[0];b=K-int(N%2==0)
    E=b-a
    h=(E-1)//N
    t0=F(E+1,N*E)
    z=ceil(a*t0+F(1,N))
    t=(z+h+F(1,N))/b
    assert t0<=t<F(1,N-2) and ok(N,S+B,t)
    return t


def prefix(N,U,r):
    """Earliest prefix time in the first slab, then attach the withheld r fast runners."""
    if not (1<=r<=N//2 and r<len(U)):raise ValueError
    S,B=U[:-r],U[-r:]
    u=S[0];L=F(1,N*u)
    j=sum(v<=max(1,N-3)*u for v in S)
    R=min(F(N-1,N*S[j-1]),F(1,2))
    if j==len(S):s=L;edge=None
    else:s,_,edge=slab(N,S[j:],L,R)
    if s is None:return None,None
    t,info=join(N,S,B,s)
    return t,(r,s,edge,info)

def combined(V):
    """R21 including first-slab prefix lifting. Never asserts global nonexistence."""
    V=tuple(V)
    t,name,meta=forge(V)
    if t is not None:return t,name,meta
    g=gcd(*V);U=tuple(sorted(set(abs(v)//g for v in V)));N=len(U)+1
    for r in range(1,min(N//2,len(U)-1)+1):
        t,info=prefix(N,U,r)
        if t is not None:
            assert 0<t<1 and ok(len(V)+1,V,t/g)
            return t/g,'prefix',info
    return None,'OPEN',meta

