"""PT-019 RETURN -- rational bounds only."""
from fractions import Fraction as F
from math import isqrt,prod
Z=10**6
M=50_000_000
n0=2**17
ps=[p for p in range(3,16385,2) if all(p%j for j in range(3,isqrt(p)+1,2))]
D=prod(F(p-1,p) for p in ps)
assert D>F(11,100)
small=D*(1-F(n0+1,14*16384))
print('odd primes',len(ps),'product ppm >=',int(D*Z),'small n ppm >=',int(small*Z))
assert small>F(1,25)
# C192 bound: copied only as an input from LEDGER (recomputed in ledger/tail.py).
j=10**92*F(21,1000)**188*240**4*4
assert j<F(1,10**200)
bad=F(10**92*M*2**16,5**192)
assert bad<F(1,10**28)
print('J/ell < 10^-200 / R, bad/ell < 10^-28 / A^176')
assert 2*240**2*4<500_000
assert 4096*3**2*3<n0
assert 4096*3+1 < 10*4**6
# n>=n0 : 10^6 * 2^(5n/6+2) A^2 <= ell
# A^2 <= n+1, ell> 2^n/(500000*(n+1)^2).
assert 4*Z*500_000*(n0+1)**3 < 2**(n0//6)
assert F(n0+2,n0+1)**18<2
print('floor error uniform, n>=',n0)
# Ticket costs vs candidate counts in units of P/A or P/A^2.
assert F(800,40)>16*(1+F(1,Z))+F(1,Z)
assert 6*800*8192<M
slack=F(1,400)-F(1,Z)-16*(F(1,8192)+F(1,Z))
assert slack>F(1,2000)
print('filtered slack strictly exceeds',slack,'(units P/A^2), in ppm >=',int(slack*Z))
# tight branch. Small n uses W<25 and Delta<=3 sqrt(N).
assert F(25*128,M)+F(25*24,isqrt(M))<F(1,8)
# n>=n0. Delta<=3 sqrt(N), W<=sqrt(2n+1)<2 sqrt(n+1)
assert 2**(n0//2)>100000*(n0+1)**2
assert F(n0+2,n0+1)**4<2
assert F(256,500000)+F(48,100000)<F(1,1000)
assert 396*50<1000*isqrt(n0+1)
assert max(2**21,50*(n0+1))**2*4<2**n0
assert F(n0+2,n0+1)**2<2
print('tight extension and optional prime cutoff bounds OK')
