"""Brute endpoints for small templates, TEST only."""
from fractions import Fraction as F
from itertools import product
def exact(V,A):
    n=len(V)+1;q=len(set(A))+1
    S=set()
    for J in product(*(range(x) for x in A)):
        ok=True
        for B,D in ((V,n),(A,q)):
            L=max(F(D*j+1,D*x) for j,x in zip(J,B))
            R=min(F(D*j+D-1,D*x) for j,x in zip(J,B))
            if L>R:ok=False;break
        if ok:
            if L<R:return 'cofinite',set()
            S.add(L.denominator)
    return ('finite' if S else 'empty'),S

