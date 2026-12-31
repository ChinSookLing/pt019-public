"""Upper bounds, exact rational checks. The factor 2 is omitted from W."""
from fractions import Fraction as F
from math import isqrt,prod
from mix.large import up,UNIT

def primes(M):
    return [p for p in range(3,M+1,2)
            if all(p%d for d in range(3,isqrt(p)+1,2))]
ps=primes(16384)
for k,cap in [(1,F(4,3)),(8,36),(192,10**92)]:
    y=UNIT
    for p in ps:
        if p>4000:break
        d=(p-1)**k
        y=up(y*(p*d+p**k-d),p*d)
    eta=F(k*4001**(k-1),4000**k)
    assert eta<1
    b=F(y,UNIT)/(1-eta)
    assert b<cap
    print('k',k,'upper times 10^6 (ceil)',up(b.numerator*10**6,b.denominator),'below',cap)
u=prod(F(p-1,p) for p in ps)*(1-F(4097,16384))
print('odd primes to 16384',len(ps),'U floor ppm for s<=2^4097',u.numerator*10**6//u.denominator)
assert u>F(71,1000)

l=F(1,50_000_000)
for o,cap in [(F(1,100),F(71,1000)),(F(1,10**7),F(21,1000))]:
    assert 5*(o+F(4,1000)+F(1,8192)) < cap
    assert 4*(o+F(4,5000)+F(2,2**21)+7505*l) < cap
    assert F(10,3)*(2*o+20*l+F(2,2048)) < cap
assert 36*F(71,1000)**8+l<F(1,10**7)
assert 10**92*240**2*F(21,1000)**190 < F(1,10**220+1)
# r=sqrt(eta)<1/3000, tau=2r; epsilon=r
assert 5*(5+39+2+F(6,3000))<240
assert 4*(4+F(3,2)+F(8,3000))<240
assert F(10,3)*(F(22,3000)+6)<240
print('sigma * (10^220+1) < o+ell if no strict point and ell>0')
# (denominator/N bounds, coefficient of e, lambda bound, maximum occupancy)
for a,b,m,lam,cap in [(F(3,4),1,1,F(1,2)+F(1,1250),11),
                      (2,3,2,F(1,1250),12),
                      (F(3,2),2,1,F(1,1250),10)]:
    H=F(b,2)+lam
    lower=(m-H/2)/b
    upper=(m+H/2)/a
    assert lower>0 and upper*(1+2*H/lower)<cap
    print('q/N',a,b,'H',H,'L/z between',lower,upper,'count/z <',cap)
print('tail bounds TEST OK')
