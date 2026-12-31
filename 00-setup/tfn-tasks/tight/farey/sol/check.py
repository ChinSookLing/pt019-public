from fractions import Fraction as F
from math import gcd


def lcm_range(n):
    out = 1
    for a in range(1, n+1):
        out = out*a//gcd(out,a)
    return out


def units(q):
    return [j for j in range(q) if gcd(j,q)==1]


def folded(V,t):
    a,q=t.numerator,t.denominator
    return [min(a*v%q,-a*v%q) for v in V]


def good(V,t):
    return (len(V)+1)*min(folded(V,t))>=t.denominator


def inputs(V):
    n=len(V)+1
    assert len(set(V))==n-1 and min(V)>0 and max(V)>max(2*n,(n-1)*min(V))
    assert gcd(*V)==1
    m={b:min(v//b for v in V if v%b==0) for b in range(1,n+1)}
    D=set(range(1,n))-set(V)
    U={b for b in D if m[b]*(n-b)>=n}
    assert 0<len(U)<len(D)
    assert all(not good(V,F(j,q)) for q in range(2,2*n+1) for j in units(q))
    assert all(not good(V,F(n*m[b]*j+1,n*m[b]*b)) for b in U for j in units(b))
    return n,U


def gate(V,b):
    n,U=inputs(V)
    assert b in U and gcd(b,n)==1
    M=[v for v in V if v%n==0]
    Y=min(M)
    j=pow(b,-1,n)
    elsewhere=[v for v in V if v%n]
    for v in elsewhere:
        g=gcd(v,n)
        d=n//g
        c=len(units(n))*sum(g*u<=(v+Y-1)//Y for u in units(d))//len(units(d))
        assert c==sum(v>(a*v%n-1)*Y for a in units(n))
    if max(M)>(n-1)*Y or any(v>(j*v%n-1)*Y for v in elsewhere):
        return None
    p=(b*j-1)//n
    d=n-b
    q=j-p
    t=F(j*Y-1,n*Y)
    assert b*q-d*p==1 and F(p,b)<t<F(q,d) and good(V,t)
    return t,(F(p,b),F(q,d))


V=[8,35,40,45]
assert gate(V,1)==(F(34,175),(F(0),F(1,4)))
print('original 5-runner case:',gate(V,1),folded(V,F(34,175)))
for n,mult in [(12,1),(14,1),(20,3)]:
    B=mult*lcm_range(2*n)
    V=sorted((set(range(1,n))-{1,n-4,n-2})|{2*(n-4),2*(n-2),B})
    assert inputs(V)[1]=={1}
    assert gate(V,1)==(F(B-1,n*B),(F(0),F(1,n-1)))
    print('unbounded family:',n,'B',B,'certificate',F(B-1,n*B))
V=[1,8,15,63]
assert all(gate(V,b) is None for b in (2,3))
assert F(1,4)<F(7,25)<F(1,3) and good(V,F(7,25))
print('boundary of S-L: both fail; 7/25 is safe',folded(V,F(7,25)))
