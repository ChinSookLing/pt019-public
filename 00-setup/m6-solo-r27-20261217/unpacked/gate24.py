"""R24. All public solvers use exact arithmetic. No spatial grids."""
from fractions import Fraction as F
from math import ceil,floor
from gate21 import walk,ok,horizon
from gate22 import first
from bridge23 import release,combined

def norm(V):
    if not V or any(type(w)!=int or not w for w in V):raise ValueError
    return len(V)+1,tuple(sorted(set(map(abs,V))))

def reset(V,s,K):
    """s must be a certified lower bound for the earliest claim."""
    n,U=norm(V)
    s=F(s)
    if type(K)!=int or K<=0 or not 0<=s<=F(1,2):raise ValueError
    b=F(ceil(s*K),K)
    if b>F(1,2) or not ok(n,U,b):return None
    if len(U)>2 and (b-s)*U[-3]>n:return None
    t,e,*_=first(V,L=s,R=b,A=1)
    assert e and t is not None and ok(n,V,t)
    return t

def repair(V):
    """Two releases then center reset. Fall back to one exact window."""
    n,U=norm(V)
    H=F(1,2)
    s=F(1,n*U[0])
    for _ in range(2):
        s=release(n,U,s)
        if s>H:return None,'empty'
        if ok(n,U,s):return s,'exact'
    K=U[-1]-n
    if K>0:
        t=reset(V,s,K)
        if t is not None:return t,'reset'
    R=min(H,s+F(n,U[-3])) if len(U)>2 else H
    t,e,*_=first(V,L=s,R=R,A=1)
    assert e
    return t,('exact' if t else 'empty' if R==H else 'OPEN')

def charge(n,W,T):
    P=[F(2,n)+w*T for w in W]
    if sum(P)>1-F(1,n):return None
    if len(W)==1:return P[0]/W[0]
    return (1-F(2,n))*sum(p/w for p,w in zip(P,W))/(1-sum(P))

def plan(V):
    """Minimize the sufficient horizon over contiguous strict blocks."""
    n,U=norm(V)
    a=F(2,n)
    dp={len(U):(F(0),())}
    for i in reversed(range(len(U))):
        total=inv=0
        for j in range(i+1,min(len(U),i+(n-1)//2)+1):
            total+=U[j-1]
            inv+=F(1,U[j-1])
            if j not in dp:continue
            T,path=dp[j]
            r=j-i
            gap=1-r*a-total*T
            if gap<F(1,n):continue
            L=a*inv+T if r==1 else (1-a)*(a*inv+r*T)/gap
            if i not in dp or L+T<dp[i][0]:
                dp[i]=(L+T,((U[i:j],T,L),)+path)
    return dp.get(0)

def place(n,W,T,start):
    assert charge(n,W,T) is not None
    t=start
    steps=0
    bound=0
    for j in range(1,len(W)+1):
        M=j*n//4+1
        bound=M+(M+1)*bound
    while True:
        for w in W:
            y=w*t%1
            if F(1,n)<=y<=1-F(1,n)-w*T:continue
            t+=((F(1,n)-y)%1)/w
            steps+=1
            assert steps<=bound
            break
        else:return t,steps,bound

def blocks(V,start=0):
    n,U=norm(V)
    z=plan(V)
    if z is None:return None,[]
    t=F(start);log=[]
    for W,T,L in z[1]:
        x,k,b=place(n,W,T,t)
        assert t<=x<=t+L
        assert all(F(1,n)<=v*x%1<=1-F(1,n)-v*T for v in W)
        log.append((x,k,b))
        t=x
    assert F(start)<=t<=F(start)+z[0] and ok(n,V,t)
    return t,log

def forge(V):
    V=tuple(V)
    t,c=repair(V)
    if c!='OPEN':return t,c
    t,_=blocks(V)
    if t is not None:return t%1,'blocks'
    return combined(V)

def family(n,m):
    assert n>=6 and m>=n*n
    K=n*(n-2)*m
    return (*range(1,n-4),n-1,K+1,K+2,K+n)

def trap(K):
    assert K>=1000 and K%5==0
    return (1,K-6,K-3,K)

def trap_time(K):
    V=trap(K)
    return F(5*ceil(F(7*(K-6),30)+F(1,5))+6,5*K)
