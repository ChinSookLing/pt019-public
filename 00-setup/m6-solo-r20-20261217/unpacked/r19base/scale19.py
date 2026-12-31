"""Exact ratio compression with a certified small-cluster branch. No external packages."""
from fractions import Fraction as F
from math import gcd
from gates15 import finish

def nearest(a,b):
    return (2*a+b)//(2*b)

def gram(B):
    ort=[]; mu=[]; norms=[]
    for v in B:
        w=list(map(F,v)); line=[]
        for u,L in zip(ort,norms):
            a=sum(x*y for x,y in zip(v,u))/L
            line.append(a)
            w=[x-a*y for x,y in zip(w,u)]
        ort.append(w);mu.append(line)
        norms.append(sum(x*x for x in w))
    return mu,norms

def first_lll(B):
    """Full exact size reduction, delta=3/4. Integer rows. Input full rank."""
    k=1;swaps=0
    mu,norms=gram(B)
    while k<len(B):
        for j in range(k-1,-1,-1):
            t=mu[k][j]
            a=nearest(t.numerator,t.denominator)
            if a:
                B[k]=[x-a*y for x,y in zip(B[k],B[j])]
                for i in range(j):mu[k][i]-=a*mu[j][i]
                mu[k][j]-=a
        if norms[k]<(F(3,4)-mu[k][k-1]**2)*norms[k-1]:
            B[k-1],B[k]=B[k],B[k-1]
            mu,norms=gram(B)
            swaps+=1;k=max(1,k-1)
        else:k+=1
    return B[0],swaps

def constants(n,m):
    # Q >= 1/delta, delta = 1/(m+1) - 1/n.
    Q=(n*(m+1)+n-m-2)//(n-m-1)
    R=1<<((m+2)//4)
    return Q,R,Q*R

def groups(U,m,D):
    """Greedy intervals of diameter <= U[0]/D. May split ties between blocks."""
    seg=[]
    for v in U:
        if not seg or (v-seg[-1][0])*D>U[0]:
            if len(seg)==m:return None
            seg.append([])
        seg[-1].append(v)
    while len(seg)<m:
        i=next(i for i,x in enumerate(seg) if len(x)>1)
        t=seg[i].pop()
        seg.insert(i+1,[t])
    return seg

def compress(U,m):
    """U strictly increasing positive. m blocks, at least one merger."""
    n=len(U)+1
    if not 1<=m<n-1:raise ValueError
    u=U[0]; Q,R,C=constants(n,m)
    if m*(C.bit_length()-1)>=u.bit_length():return None
    D=C**m
    seg=groups(U,m,D)
    if seg is None:return None
    reps=[x[0] for x in seg]
    B=[[u]+[D*(x%u) for x in reps[1:]]]
    for j in range(1,m):
        v=[0]*m;v[j]=D*u;B.append(v)
    b,swaps=first_lll(B)
    h=abs(b[0])//u
    assert b[0]%u==0 and 1<=h<=R*C**(m-1)
    coeff=[nearest(h*x,u) for x in reps]
    assert all(Q*abs(h*x-u*a)<=u for x,a in zip(reps,coeff))
    A=tuple(a for a,z in zip(coeff,seg) for _ in z)
    err=max(abs(h*v-u*a) for v,a in zip(U,A))
    assert Q*err<=2*u and min(A)>0
    return A,dict(mode='cluster',h=h,m=m,Q=Q,C=C,swaps=swaps,err=err)

def choose(U):
    n=len(U)+1
    u=U[0]
    if u==1 or n<3:return None
    A=tuple(nearest(v,u) for v in U)
    m=len(set(A))
    err=max(abs(v-u*a) for v,a in zip(U,A))
    base=dict(mode='ratio',h=1,m=m,err=err)
    if m<n-1 and n*(m+1)*err<=2*u*(n-m-1):
        return A,dict(base,mode='margin')
    for l in range(1,n-1):
        _,_,C=constants(n,l)
        if l*(C.bit_length()-1)>=u.bit_length():break
        z=compress(U,l)
        if z is not None:return z
    if max(A)>=max(U):raise ArithmeticError('no descent')
    return A,base

def cell(U,A,s):
    if len(A)!=len(U) or not 0<s<1:raise ValueError
    n=len(U)+1
    J=tuple(a*s.numerator//s.denominator for a in A)
    L=max(F(n*j+1,n*v) for j,v in zip(J,U))
    R=min(F(n*j+n-1,n*v) for j,v in zip(J,U))
    return L,R,J

def transfer(U,A,t):
    t=finish(tuple(sorted(set(A))),t)
    for s in sorted({t,1-t}):
        L,R,J=cell(U,A,s)
        if L<=R:return finish(U,L),dict(s=s,L=L,R=R,J=J)
    return None,None

def bands(U):
    """One step on two bands, or direct when the maximum is small."""
    n=len(U)+1
    u=U[0];W=U[-1]
    if W<=(n-1)*u:return finish(U,F(1,n*u))
    if n<3:return None
    b=next(x for x in U if 2*x>(n-1)*u)
    if 2*(W-b)>(n-3)*u:return None
    k=(W+u-1)//(n*u)
    return finish(U,max(F(1,n*u),F(n*k+1,n*b)))
