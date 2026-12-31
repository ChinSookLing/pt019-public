"""Only an exact local test for the order of the two choices. No search over N."""
from fractions import Fraction as F
from math import gcd, lcm
from params import primelist
from check import norm

def demo(n,r=4):
    R=len(primelist(4*n))-1
    Z=2**(R+1)
    S=1024*r*r*Z*Z
    U=16*r*Z
    assert n>=12*S+10 and 10*r*U<S
    assert F(S,Z)-Z>2*r*(F(S,U)+1)
    d,e=n-2,n
    v=lcm(d,e)
    s0=next(i for i in range(S,2*S) if gcd(i,d)==1)
    j0=pow(s0,-1,d)
    E=[v,n*v,n*v//2+d//2,v+d-s0]
    assert len(set(E))==r and all(n<z for z in E)
    assert [d//gcd(w,d) for w in E]==[1,1,2,d]
    assert all(w>=v for w in E if w%d==0) and v%d==v%e==0
    # The closed boundary shift for the first exceptional row.
    def t(s,l):
        return F(pow(s,-1,d),d)+l/(n*v)
    def fail(s,l):
        return [i for i,w in enumerate(E) if norm(w*t(s,l))<F(1,n)]
    assert 1 in fail(s0,F(1))
    L=1+F(3,n)
    assert L<=1+F(S,2*n)
    for w in E[1:3]:
        b=d//gcd(w,d)
        assert norm(b*w*L/(n*v))>=F(b,n)
    assert fail(s0,L)==[3]
    s1=next(i for i in range(s0+1,2*S) if gcd(i,d)==1 and not fail(i,L))
    # C=1,...,n-5. Every row passes by the two displayed envelope bounds.
    assert n-5<d and 2*d-s1>n-5
    assert F(n-5)*L/v<1
    assert (d-s1)*L*d<=(n-d)*v
    assert all(norm(w*t(s1,L))>=F(1,n) for w in E)
    print("n",n,"d",d,"S",S,"U",U)
    print("s0, s1",s0,s1,"failed row indices",fail(s0,F(1)),fail(s0,L),fail(s1,L))
    print("lambda",L,"time",t(s1,L))
    print("local arithmetic only; no large-parameter tau calculation")
if __name__=="__main__":
    demo(10**24)
