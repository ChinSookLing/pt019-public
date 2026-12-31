from math import gcd, log
from fractions import Fraction as F
from sympy import factorint, primefactors, totient, isprime
def psi(m):
    r=F(m)
    for p in primefactors(m): r*=F(p+1,p)
    return r
def lpf(m): return min(primefactors(m))
N=2000
# B(n) by direct scan
B={}
best=[0]*(N+1)
for m in range(2,N):
    s=psi(m); l=lpf(m)
    for n in range(m+1, min(N+1, int(s) + (0 if s.denominator>1 else 0) +1)):
        if psi(m)>n: best[n]=max(best[n],l)
for n in range(5,N+1): B[n]=best[n]
# thresholds table
for p,n0 in [(3,16),(5,50),(7,120),(11,290)]:
    bad=[n for n in range(n0,N+1) if B[n]<p]
    print('p',p,'n0',n0,'B(n0-1)',B[n0-1],'violations>=n0 upto2000',bad[:3])
print('B samples',[(n,B[n]) for n in (10,26,100,1000,2000,1073)])
mn=min((F(B[n]**2,n),n) for n in range(1000,2001)); print('min B^2/n',mn)
# U(n)
def U(n):
    w=len(primefactors(n)); comp=0 if isprime(n) else 1
    return F(3,2)*totient(n)+comp*w
print('U',[(n,U(n)) for n in (5,7,9,13,8,12,14,15)])
print('noodd', [n for n in range(5,30) if n!=6 and not (B[n]%2==1 and B[n]>0) and not (n%2==1 and U(n)>n)])
# (B) table: smallest b with b*L1*H_{P-1} >= log P
from mpmath import mp, mpf, log as mlog
mp.dps=50
for n,P,exp in [(10,3,4),(26,5,11),(50,7,20),(122,11,50),(530,23,226),(1000,23,425),(2000,41,868)]:
    L1=mlog(mpf(n+1)/(n-1)); H=sum(mpf(1)/k for k in range(1,P))
    b=1
    while b*L1*H<mlog(P): b+=1
    print('B-table',n,P,b,'expected',exp,'OK' if b==exp else 'MISMATCH')
