"""Reduction plus direct exact decision at the remaining core. No speed scan."""
from fractions import Fraction as F
from math import lcm,floor
from decide import accept,decide,fresh,normal,box,recover
from check_no import check

def collision(u):
    # Only for primitive positive distinct speeds, length >=2.
    n=len(u);N=n+1;H=N*(N-1)//2
    A=lcm(*u);D=H*A;stats=fresh()
    for i in range(n):
        for j in range(n):
            if i==j:continue
            L=[-A]*n;R=[A]*n
            L[i]=1;R[j]=0
            hit,_=box(u,D,L,R,stats)
            if hit:
                k,r=hit
                m=tuple((k*v-t)//D for t,v in zip(r,u))
                s=F(k,D)
                if not (min(r)<=0<max(r) and max(map(abs,r))<=A and all(s*v-h==F(t,D) for v,h,t in zip(u,m,r))):
                    raise ArithmeticError('collision identity')
                return s,m
    if sum(u)>=H**(n-1):raise ArithmeticError('volume lemma')
    return None

def merge(u,m):
    val=[F(x,v) for x,v in zip(m,u)]
    a,b=sorted(set(val))[:2]
    i=val.index(a);j=val.index(b)
    P=u[i]+u[j];Q=m[i]+m[j]
    v=tuple(Q*w-P*x for w,x in zip(u,m))
    if 0 in v or v[i]!=-v[j]:raise ArithmeticError('merge')
    return P,Q,v[:j]+v[j+1:]

def forge(V,trace=None,try_small=False):
    # A smaller-input negative certificate is never treated as proof for its parent.
    V=tuple(V)
    g,u=normal(V)
    N=len(V)+1;n=len(u)
    if n==1:
        t=F(1,2*g)
        if trace is not None:trace.append(('base',N,t))
    else:
        t=None
        if n<len(V):
            if trace is not None:trace.append(('duplicate',N,n+1))
            y,_=forge(u,trace,try_small)
            if y is not None:t=y/g
        elif try_small or sum(u)>=(N*(N-1)//2)**(n-1):
            hit=collision(u)
            if hit:
                alpha,m=hit;P,Q,V1=merge(u,m)
                if trace is not None:trace.append(('drop',N,alpha,m,P,Q,V1))
                s,_=forge(V1,trace,try_small)
                if s is not None:
                    z=floor(P*s+F(1,2))
                    t=((Q*s+(z-P*s)*alpha)%1)/g
                    if trace is not None:trace.append(('lift',N,t))
        if t is None:
            t,no,stats=decide(V)
            if trace is not None:trace.append(('direct',N,t,stats))
            if t is None:
                check(V,1,N,no)
                return None,no
    if not accept(V,t,1,N):raise ArithmeticError('lift failed')
    t=recover(V,t)
    if not accept(V,t,1,N):raise ArithmeticError("final peak")
    return t,None
