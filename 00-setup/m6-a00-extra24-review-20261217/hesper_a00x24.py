from fractions import Fraction as F
from math import gcd
def dist(x): x%=1; return min(x,1-x)
# N=18 strict-bound counterexample
N,P,s=18,10,F(-1,20); V=[1]+[10]*16
rows=[[v for v in V if N*dist(v*(s+F(k,P)))<1] for k in range(P)]
print('N18 vetoes', [k for k in range(P) if rows[k]], 'units vetoed', [k for k in (1,3,7,9) if rows[k]])
# C_r and N0 table
primerange=lambda a,b:[n for n in range(a,b) if n>1 and all(n%q for q in range(2,n))]
def tab(r):
    C=1;bs=[]
    for p in primerange(2,r+2):
        C*=p**(r//(p-1)); b=p
        while b<=r: b*=p
        bs.append(b)
    return C,max(4*r+2,2*max(bs))
print([ (r,)+tab(r) for r in range(1,7)])
