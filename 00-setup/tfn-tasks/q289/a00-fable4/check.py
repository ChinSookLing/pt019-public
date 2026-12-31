#!/usr/bin/env python3
"""A00 independent arithmetic checks. Python 3.9+, no external packages or files."""
from fractions import Fraction as F
from math import gcd, lcm, floor, ceil
from itertools import product
from collections import Counter

if not __debug__:
    raise RuntimeError("run without -O")


def dist(t):
    return abs(t - floor(t + F(1, 2)))


def margin(v, n, t):
    return min(dist(a*t) for a in v) - F(1, n)


def grid(n):
    return (F(k, q) for q in range(2, 2*n+1) for k in range(1, q) if gcd(k, q) == 1)


def window(v, n, s):
    k = [floor(a*s) for a in v]
    return (max(F(n*b+1, n*a) for a, b in zip(v, k)),
            min(F(n*b+n-1, n*a) for a, b in zip(v, k)))


def source_case():
    n = 8
    T = lcm(*range(1, 17))
    v = [1, 2, 3, 4, 5, T, 2*T+1]
    counts = Counter()
    for s in grid(n):
        assert T*s % 1 == 0 and margin(v, n, s) < 0
        fixed = [a for a in v if (a*s) % 1 == 0]
        moving = [a for a in v if (a*s) % 1 != 0]
        lo, hi = window(moving, n, s)
        if not lo <= s <= hi:
            counts['unsafe'] += 1
        else:
            assert 2*gcd(*fixed)*max(s-lo, hi-s) < 1
            counts['short'] += 1
    assert counts == {'unsafe': 52, 'short': 27}
    lo, hi = window(v[:5], n, F(1, 6))
    assert (lo, hi) == (F(1, 8), F(7, 40))
    assert sum(F(2,n)*(1+1/((hi-lo)*a)) for a in v[5:]) < 1
    for a in (4, 6):
        t = F(1,6) + F(1,a*T)
        assert lo <= t <= hi and margin(v,n,t)>0
    print("F4.1", T, sum(counts.values()), sorted(counts.items()), lo, hi)
    lo, hi = F(1,3)-F(1,100), F(1,3)+F(1,100)
    assert window([1,2],4,F(1,3))[0] < lo < hi < window([1,2],4,F(1,3))[1]
    assert 3*lo>F(3,4) and 3*hi<F(5,4)


def fable_g5():
    rows = [(1,0),(2,1),(3,1),(5,2),(7,3),(11,4),(13,6),(17,7),(19,9),(23,10)]
    for n, x in zip((8,10,12,16,20),(3,4,1,7,2)):
        q = n//2
        T = lcm(*range(1, 2*n+1))
        slow = list(range(1,q))
        fast = rows[:q]
        eps = margin(slow, n, F(1,q))
        assert T % q == 0 and eps>0 and T*eps >= q*max(slow)
        veto = []
        for a,b in fast:
            assert T*(F(1,q)-F(1,n)) >= q*abs(b)
            z = {u for u in range(q) if (a*u+b)%q==0}
            g = gcd(a,q)
            assert len(z) == (0 if b%g else g)
            veto.append(z)
        assert sum(map(len,veto))<q
        assert x==min(set(range(q))-set().union(*veto))
        t = F(1,q)+F(x,q*T)
        assert margin(slow+[a*T+b for a,b in fast],n,t)>0
        print("G5 N Q k x t", n,q,1,x,t)


def correct(T,C,y,n):
    assert T[0]==1 and all(u<v for u,v in zip(T,T[1:]))
    def dot(c,u):
        return sum(a*b for a,b in zip(c,u))
    t = y[0]
    delta = []
    for a,b in zip(T[1:],y[1:]):
        u = (floor(a*t-b+F(1,2))+b)/a
        assert abs(u-t)<=F(1,2*a) and (a*u-b)%1==0
        delta.append(u-t)
        t=u
    E=[]
    for c in C:
        v = dot(c,T)
        z = dot(c,y)
        prefixes = [dot(c[:s],T[:s]) for s in range(1,len(T))]
        err = dot(prefixes,delta)
        bound = sum(F(abs(b),2*a) for b,a in zip(prefixes,T[1:]))
        assert (v*t-z-err)%1==0 and abs(err)<=bound
        assert dist(z)>=F(1,n)+bound and dist(v*t)>=F(1,n)
        E.append(bound)
    return t%1,max(E)


def interference():
    for H in (100,1000):
        A = 8*H
        B = 4*H*(8*H+1)
        v = [1,A,A+1,A+2,B,B+2]
        C = [(1,0,0),(0,1,0),(1,1,0),(2,1,0),(0,0,1),(2,0,1)]
        assert [b+a*A+c*B for b,a,c in C]==v
        assert [x for x in range(4) if all((x+b)%4 for b in (0,1,2))]==[1]
        assert [y for y in range(4) if all((y+b)%4 for b in (0,2))]==[1,3]
        failures = 0
        for k,x,y in product((1,3),range(4),range(4)):
            s=F(k,4)+F(k*x,4*A)+F(k*y,4*B)
            assert margin(v,7,s)<0
            assert margin(v[1:4] if x!=1 else v[4:],7,s)<0
            failures+=1
        t,E=correct([1,A,B],C,[F(1,4)]*3,7)
        assert failures==32 and t==F(1,4)+F(1,4*A)+F(1,8*B) and margin(v,7,t)>0
        print("interference H misses corrected maxE strict_margin",H,failures,t,E,margin(v,7,t))


def dense():
    for m in (6,8,10,16):
        n=2*m
        D=lcm(*range(1,2*n+1))
        C=[(0,j) for j in range(m,2*m)]+[(-1,j) for j in range(1,m-1)]+[(-2,2)]
        v=sorted(c+j*D for c,j in C)
        assert len(set(v))==n-1 and gcd(*v)==1 and v[-1]>(n-1)*v[0]
        assert max(F(b,a) for a,b in zip(v,v[1:]))==2
        for s in grid(n):
            assert all(j*D*s%1==0 for j in range(m,2*m))
            assert ((m-2)*D-1)*s%1 != 0
        assert F(n-2,n*((m-2)*D-1))<F(1,2*D)
        assert F(n-2,n*(D-1))<F(1,D)
        for q in range(2,n):
            eta=(F(1,q)-F(1,n))/q
            assert 4*eta<1 and (3*m-1)*eta < m-1
            j=q*ceil(F(m,q))
            assert m<=j<2*m and D%q==0
        t = F(2*(n-1),n*(2*D-1))
        for c,j in C:
            assert n*((j*D+c)*t%1)==n-j+F((n-1)*(j+2*c),2*D-1)
        assert margin(v,n,t)==F(n-1,n*(2*D-1))>0
        print("dense N D t strict_margin",n,D,t,margin(v,n,t))


def many_levels():
    # Deliberately nonnested carrier periods and signed coefficients.
    n=14
    T=[1]
    for i in range(1,8):
        T.append(1000*T[-1]+i)
    C=[]
    for j in range(8):
        c=[0]*8
        c[j]=1
        if j:
            c[j-1]=-2
        C.append(c)
    for j in range(3,8):
        c=[0]*8
        c[j]=2
        c[j-2]=1
        C.append(c)
    y=[F(1,7)]*8
    t,E=correct(T,C,y,n)
    assert len(C)==n-1 and E<=F(3,2*(1000-1))
    print("seven corrections N rows maxE t",n,len(C),E,t)


def repeat_direction():
    b = list(range(1,8))
    a = [1,0,1,1,2,0,2]
    c = [0,1,1,1,0,2,2]
    A,B,C = 5,5000,5000000
    v = [i+(A+B)*j+C*k for i,j,k in zip(b,a,c)]
    z = [F(j+k,5) for j,k in zip(a,c)]
    e1 = F(1,5*B)
    alpha = F(1,5)-C*e1
    e2 = (alpha-floor(alpha+F(1,2)))/C
    t=e1+e2
    assert t==F(1,25000)+F(1,25000000)
    E=[]
    for i,j,w,u in zip(b,a,v,z):
        p=i+A*j
        r=i+(A+B)*j
        err=p*e1+r*e2
        E.append(F(p,2*B)+F(r,2*C))
        assert (w*t-u-err)%1==0 and abs(err)<=E[-1]
        assert dist(u)>=F(1,8)+E[-1]
    assert max(E)==F(27017,10000000)
    assert margin(v,8,t)>0
    print("repeated direction t maxE strict_margin",t,max(E),margin(v,8,t))


if __name__ == '__main__':
    source_case()
    fable_g5()
    interference()
    dense()
    many_levels()
    repeat_direction()
    print("A00 FABLE4 exact checks OK")

