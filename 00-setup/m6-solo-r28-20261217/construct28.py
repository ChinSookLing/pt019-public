from fractions import Fraction as F
from math import gcd
from itertools import combinations
from collections import Counter
H=F(1,2)
Q=F(1,4)
def det(a,b): return a[0]*b[1]-a[1]*b[0]
def add(a,b,s=1): return tuple(x+s*y for x,y in zip(a,b))
def triple(v):
    a,b,c=[abs(z)//gcd(*v) for z in v]
    odds=[z for z in (a,b,c) if z%2]
    evens=[z for z in (a,b,c) if z%2==0]
    if not evens: return H,'odd'
    if len(odds)==1:
        m=min((z&-z) for z in evens)
        t=F(1,2*m) if all(z//m%2 for z in evens) else None
        if t is None:
            l,r=sorted(evens,key=lambda z:z&-z)
            t=F(1,2*(r&-r))
            if not Q<=l*t%1<=1-Q: t+=F(1,2*m)
        return (t if Q<=odds[0]*t%1<=1-Q else t+H),'oneodd'
    e=evens[0]
    for a in odds:
        if e%(4*a):
            g=gcd(e,4*a)
            d=4*a//g
            j=d//2
            k=j*pow(e//g,-1,d)%d
            if k%2==0:k+=d
            t=F(k,4*a)
            return (t if all(Q<=z*t%1<=1-Q for z in odds) else t+H),'boundary'
    return H+Q/e,'multiple'
def solve(C):
    I=[i for i,c in enumerate(C) if c!=(0,0)]
    x=[H]*len(C)
    def finish(tag):
        assert all(Q<=t<=1-Q for t in x),(C,x,tag)
        assert all(sum(t*c[j] for t,c in zip(x,C))%1==0 for j in (0,1))
        return tag,x
    if len(I)==3:
        a,b,c=[C[i] for i in I]
        v=det(b,c),det(c,a),det(a,b)
        t,tag=triple(v)
        for i,z in zip(I,v): x[i]=z//gcd(*v)*t%1
        return finish(tag)
    def line(D,rest,tag):
        g=gcd(*D)
        p=tuple(z//g for z in D)
        L=sum(abs(det(p,C[i])) for i in rest)
        assert g>=2 and L>=2
        for i in rest:
            h=det(p,C[i])
            if L%2 and h:x[i]+=F(1 if h>0 else -1,2*L)
        a,b=p
        if b:
            u=pow(a,-1,abs(b))
            v=(1-u*a)//b
        else:u,v=a,0
        z=sum(x[i]*(u*C[i][0]+v*C[i][1]) for i in rest)
        t=Q+((-z-g*Q)%1)/g
        return t
    for i in I:
        if gcd(*C[i])>=2:
            x[i]=line(C[i],set(I)-{i},'even')
            return finish('long')
    for i,j in combinations(I,2):
        a,b=C[i],C[j]
        R=set(I)-{i,j}
        for s in [1,-1]:
            D=add(a,b,s)
            if gcd(*D)<2:continue
            p=tuple(z//gcd(*D) for z in D)
            if sum(abs(det(p,C[k])) for k in R)<2:continue
            t=line(D,R,'pair')
            x[i],x[j]=t,t if s==1 else 1-t
            return finish('pair')
    assert len(I)==4
    for i,j in combinations(I,2):
        a,b=C[i],C[j]
        P,M=add(a,b),add(a,b,-1)
        if not det(a,b) or gcd(*P)%2:continue
        k,l=set(I)-{i,j}
        if det(P,C[k]):k,l=l,k
        def ratio(D,c):
            h=int(c[0]==0)
            return F(D[h],2*c[h])
        h,r=ratio(P,C[k]),ratio(M,C[l])
        x[k]=x[l]=Q
        x[i]=H-Q/(2*h)-Q/(2*r)
        x[j]=H-Q/(2*h)+Q/(2*r)
        return finish('diagonal')
    raise AssertionError(C)
