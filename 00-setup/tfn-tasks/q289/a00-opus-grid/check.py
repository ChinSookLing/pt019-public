"""Finite checks for the arithmetic in the paper. No floating grid search."""
from fractions import Fraction as F
from math import gcd, lcm

def folded(a,d):
    return min(a%d,(-a)%d)

def check(n,h):
    C=F(1,4**h)
    assert n>=4*h*4**h
    B=5*n*n
    T=lcm(*range(1,B+1))
    V=(*range(1,n-1),T)
    assert all(T%j==0 for j in range(1,B+1))
    assert len(V)==n-1 and gcd(*V)==1
    Q=n*T
    a=T+2
    r=(Q-1)//n
    assert 0<a<Q and Q>B and T>2*(n-2)
    assert min(folded(a*v,Q) for v in V)==T+2
    assert all(n*folded(a*v,Q)>Q for v in V)
    assert F(r,Q) > (1-F(1,5*n))/n
    assert F(10,(n-1)**2)<F(1,16)
    assert F(1,16**h)<=C/4
    assert (1-F(6,5*n))**(2*h)>=1-F(3,5)*C
    exact=(1-F(3,5)*C)*(1+F(3,4)*C)
    assert exact==1+3*C*(1-3*C)/20 and exact>1
    assert F(n-1,n*(n-2))-F(1,n)==F(1,n*(n-2))
    print("N",n,"h",h,"Q <=",B,"all divide T; bits",T.bit_length(),
          "Q=NT strict gap (numerator)",2,"analytic factor >=",exact)

if __name__=="__main__":
    if not __debug__: raise RuntimeError("Run without -O")
    check(16,1)
    check(128,2)
    print("Arithmetic TEST only; no enumeration over every grid.")

