"""Exact three-integer simultaneous veto test. Standard library, no floats."""
from fractions import Fraction as F
from itertools import combinations
from math import floor,ceil
from collections import Counter
stats = Counter()

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))
def add(x,y,c=1):
    return tuple(a+c*b for a,b in zip(x,y,strict=True))
def det(a,b):
    return a[0]*b[1]-a[1]*b[0]
def rnd(x):
    return floor(x+F(1,2))
def gram(B):
    G=[];Q=[]
    for b in B:
        u=b
        for g,q in zip(G,Q):
            u=add(u,g,-dot(b,g)/q)
        G.append(u);Q.append(dot(u,u))
    return G,Q

def reduce_basis(cols):
    # Columns of U, with B = original_basis * U. All entries of B are Fraction.
    n=len(cols)
    U=[tuple(int(i==j) for i in range(n)) for j in range(n)]
    B=list(cols)
    G,Q=gram(B)
    i=1
    while i<n:
        for j in range(i-1,-1,-1):
            c=rnd(dot(B[i],G[j])/Q[j])
            if c:
                B[i]=add(B[i],B[j],-c)
                U[i]=add(U[i],U[j],-c)
        mu=dot(B[i],G[i-1])/Q[i-1]
        if Q[i]+mu*mu*Q[i-1] < F(3,4)*Q[i-1]:
            for A in (B,U):A[i],A[i-1]=A[i-1],A[i]
            G,Q=gram(B)
            i=max(1,i-1)
        else:i+=1
    return B,U,G,Q

def nearest(cols,target):
    B,U,G,Q=reduce_basis(cols)
    x=(0,)*len(B)
    for b,u,g,q in zip(B[::-1],U[::-1],G[::-1],Q[::-1]):
        h=rnd(dot(target,g)/q)
        target=add(target,b,-h)
        x=add(x,u,h)
    return x,U,G[-1],Q[-1]

def inside(H,x):
    return all(dot(a,x)<=b for a,b in H)

def polygon(H):
    # H: integer rows in two coordinates, a.x <= b, bounded.
    stats['polygon']+=1
    V=set()
    for (a,c),(b,d) in combinations(H,2):
        z=det(a,b)
        if not z:continue
        v=(F(c*b[1]-a[1]*d,z),F(a[0]*d-c*b[0],z))
        if inside(H,v):V.add(v)
    if len(V)<3:return None
    V=sorted(V)
    def area(triple):
        o,a,b=triple
        return abs(det(add(a,o,-1),add(b,o,-1)))
    o,a,b=max(combinations(V,3),key=area)
    a,b=add(a,o,-1),add(b,o,-1)
    z=det(a,b)
    if not z:return None
    # Simplex coordinates y=B(x-o); target y=(1/3,1/3).
    B=[(b[1]/z,-a[1]/z),(-b[0]/z,a[0]/z)]
    target=add(add((F(1,3),)*2,B[0],o[0]),B[1],o[1])
    x,U,_,_=nearest(B,target)
    if inside(H,x):return x
    D=det(*U)
    if abs(D)!=1:raise ArithmeticError('unimodularity')
    vals=[det(U[0],v)/D for v in V]
    lo,hi=ceil(min(vals)),floor(max(vals))
    if hi-lo+1>16:raise ArithmeticError('polygon width')
    stats['max2']=max(stats['max2'],hi-lo+1)
    for j in range(lo,hi+1):
        A=[];C=[]
        for a,b in H:
            r=dot(a,U[0]);s=b-j*dot(a,U[1])
            if r>0:C.append(s//r)
            elif r<0:A.append(-((-s)//r))
            elif s<0:break
        else:
            if max(A)<=min(C):
                return add(tuple(j*t for t in U[1]),U[0],max(A))
    return None

def pair(N,w,u,v,L,R):
    """Return one index in [L,R) vetoed by both u,v, or None iff absent."""
    if not (N>=2 and 0<=L<R<=w and min(u,v)>0):
        raise ValueError('domain')
    stats['pair']+=1
    M=N*w
    # Rows (a,c,h) represent |a.x - c| <= h. All integer hits strictly inside.
    rows=[((2,0,0),L+R-1,R-L),
          ((2*N*u,-2*M,0),-2*u,2*w-1),
          ((2*N*v,0,-2*M),-2*v,2*w-1)]
    B=[tuple(F(a[j],h) for a,c,h in rows) for j in range(3)]
    target=tuple(F(c,h) for a,c,h in rows)
    def verify(x):
        if not all(abs(dot(a,x)-c)<h for a,c,h in rows):
            raise ArithmeticError('pair lift')
        return x[0]
    x,U,g,q=nearest(B,target)
    if all(abs(dot(a,x)-c)<=h for a,c,h in rows):
        stats['nearest']+=1
        return verify(x)
    rad=sum(map(abs,g))/q
    center=dot(target,g)/q
    lo,hi=ceil(center-rad),floor(center+rad)
    if hi-lo+1>6:raise ArithmeticError('cube width')
    stats['max3']=max(stats['max3'],hi-lo+1)
    for j in range(lo,hi+1):
        H=[]
        for a,c,h in rows:
            r=dot(a,U[0]),dot(a,U[1])
            s=c-j*dot(a,U[2])
            H.extend(((r,h+s),((-r[0],-r[1]),h-s)))
        z=polygon(H)
        if z is not None:
            stats['lift']+=1
            return verify(add(add(tuple(j*t for t in U[2]),U[0],z[0]),U[1],z[1]))
    return None
