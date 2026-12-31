"""PT019-Q214-A02 (Opus): drop-in for the R7 exit -- lr7_read(A, x, u) has the interface of plane7.r7_read (6f9d792d) but
builds no family table: the same domain checks (plane7.check_family, x primitive, u = A x nonzero, u == A x), then lr7ip.solve(u).
    (a, D)  0 < a < D, 7*min(a u_k mod D, D - a u_k mod D) >= D for all six k   (canonical: largest left endpoint)
    None    u has NO closed 1/7-safe time (complete exact search; caller fails closed exactly as for R7 None)
    raises plane7.R7DomainError outside the signed domain (unchanged)
Binding (proposal, not applied to any frozen file): d4cl7.witness L28 `r = P7.r7_read(A, x, u)` -> `r = LB.lr7_read(A, x, u)`."""
import os, sys
from math import gcd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # same convention as d4cl7.py L17
import plane7 as P7
import lr7ip

def lr7_read(A, x, u=None):
    P7.check_family(A)                                   # family domain check only; plane7.family_prep is NOT called
    if len(x) != 2 or not all(isinstance(v, int) for v in x) or gcd(x[0], x[1]) != 1:
        raise P7.R7DomainError('x must be a primitive integer pair')
    uu = [a * x[0] + b * x[1] for a, b in A]
    if any(v == 0 for v in uu):
        raise P7.R7DomainError('u = A x has a zero component')
    if u is not None and list(u) != uu:
        raise P7.R7DomainError('u != A x (binding mismatch)')
    r = lr7ip.solve(uu)
    if r['status'] != 'OK':
        return None
    a, D = r['a'], r['D']
    assert 0 < a < D and all(7 * min(a * v % D, D - a * v % D) >= D for v in uu)
    return a, D

if __name__ == '__main__':                               # self-check: python3.12 -I lr7bind.py  (from a dir with plane7, lr7ip)
    for Q in (2 ** 55, 2 ** 60, 2 ** 100):
        A = [(1, 0), (0, 1), (1, 1), (2, 1), (Q - 2, 1), (Q - 1, 1)]
        for x in ((1, 2), (3, 11), (13, 1)):
            print('Q=2^%d x=%s ->' % (Q.bit_length() - 1, x), lr7_read(A, x))
    print(P7._CACHE == {})                               # True: no family table was built
