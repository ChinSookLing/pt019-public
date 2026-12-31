# A03 independent spot checks for RISEZ (does not import solve.py)
import random, sys
from math import gcd, lcm
from fractions import Fraction as Fr
def isprime(s): return s>=2 and all(s%i for i in range(2,int(s**.5)+1))
def ok(n,w,a,D): r=a*w%D; return n*min(r,D-r)>=D
def good(n,V,a,D): return all(ok(n,w,a,D) for w in V)
def cands(n):
    S=n+1
    for d in range(2,n+1):
        yield 1,d
        for k in (2,4): yield k*n+1,k*n*d
        for k in (3,4): yield k*n-1,k*n*d
    for k in range(2,n+1):
        for j in range(k):
            if (S*j+1)%k==0: yield n*j+1,n*k
def find(n,V):
    for a,D in cands(n):
        if 0<a<D and good(n,V,a,D): return a,D
def bnd(n): return max(15*n//7,(9*n-120)//4)
def prime_br(n,V): S=n+1; return len(V)<n and isprime(S) and all(w%S for w in V)
def diff_br(n,V):
    T=set(V); S=n+1
    return n not in T and not any(n//6<=b<n and b+S in T for b in T)
