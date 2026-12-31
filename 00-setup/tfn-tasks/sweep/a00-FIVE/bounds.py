"""Exact arithmetic checks for the displayed constants and finite domains."""
from fractions import Fraction as Q
from math import gcd,prod

def primes():
    a=[]
    v=2
    while True:
        if all(v%p for p in a if p*p<=v):
            yield v
            a.append(v)
        v+=1

def example(k,h,K):
    m=h+2
    n=m+1
    assert h>12*(k+1) and k%3==0
    for p in primes():
        if p>3*(k+1):
            break
        assert h%p==0
    Y=k*m
    B=(k+1)*h
    assert h+1<=2*m-14*K<Y<B
    r=0
    W=Q(1)
    f=1
    for p in primes():
        if p==2:
            continue
        if f*p>2*m:
            break
        r+=1
        f*=p
        W*=Q(p,p-1)
    A=2**r+128*2
    assert K%2==0 and 64*K<=m and K>=max(32*(1+(2*m).bit_length()),16*A,6*A*W)
    # Each low row: use monotone endpoint bounds. Check both high rows directly.
    assert m*3>=2*n+2
    for v,l in ((Y,k),(B,k+1)):
        w=v-(v+1)//3
        a,b=divmod(3*w,2*n+2)
        c,d=divmod(v,n)
        assert a==c==l-1 and m*min(b,2*n+2-b)>=2*n+2 and d!=0
    assert k*n-(Y+1)==k-1
    print('m,K,R,W,A,k,H,r',m,K,r,W,A,k,k,k-1)

a=sum(Q(1,2*i*(2*i+1)) for i in range(1,13) if i not in (4,7,10,12))+Q(1,48)
assert a<Q(2,7)
assert (Q(11,10)**8-1)*10<12
assert all(1+(Q(p,p-1)**8-1)/p<q for p,q in [(3,10),(5,2),(7,Q(3,2))])
assert 257*16384<17*2**18
assert 20*(17+64)*2**14<2**27
print('Euler product log upper',a)
example(3,2310*432,12000)
example(6,9699690,100000)
