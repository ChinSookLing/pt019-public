"""PT019-Q130 (Hesper) dom7.py -- CL7 domain checks used at every chain entry (dispatch7, g2cl7.chain_zr, threefcl7.reduce12,
threefcl7.certify).  Q046-A00 sec. 1 domain: N = 7 (six speeds), positive increasing order, primitive (gcd 1), true rank,
E7, all 15 exact not-(d).  E7 / not-(d) / dim L are checked once at dispatch7 (they are properties of u, not of the handler);
the handlers re-check the shape conditions they rely on.  certify does NOT require gcd(u) = 1 (edge mode feeds u = A x with
x primitive but gcd(u) possibly > 1; the signed rank-2 domain of R7 / Q123-A00 sec. 1 asks x primitive, rows nonzero, rank 2).
A violation raises DomainError7 (fail closed, logged apart from None / other exceptions).  TEST harness."""
from math import gcd
from fractions import Fraction as F

class DomainError7(ValueError):
    """input outside the CL7 domain at a chain entry (fail closed)"""

CNT = {}
def _c(site): CNT[site] = CNT.get(site, 0) + 1

def _isint(v): return isinstance(v, int) and not isinstance(v, bool)

def rank(M):
    M = [[F(x) for x in r] for r in M]; r = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r

def check_u(u, site, need_gcd=True):
    _c(site)
    if not isinstance(u, (list, tuple)) or len(u) != 6: raise DomainError7('%s: N = 7 needs six speeds, got %r' % (site, u))
    if not all(_isint(v) for v in u): raise DomainError7('%s: non-integer speed %r' % (site, u))
    if not all(v > 0 for v in u): raise DomainError7('%s: speeds must be nonzero (positive representative) %r' % (site, u))
    if not all(u[k] < u[k + 1] for k in range(5)): raise DomainError7('%s: speeds must be strictly increasing %r' % (site, u))
    if need_gcd:
        g = 0
        for v in u: g = gcd(g, v)
        if g != 1: raise DomainError7('%s: gcd(u) = %d != 1 %r' % (site, g, u))

def check_Ax(u, A, x, r, site, need_gcd):
    check_u(u, site, need_gcd)
    if len(A) != 6 or any(len(row) != r for row in A) or len(x) != r:
        raise DomainError7('%s: shape A 6x%d / x %d expected' % (site, r, r))
    if not all(_isint(a) for row in A for a in row) or not all(_isint(z) for z in x): raise DomainError7('%s: non-integer A/x' % site)
    if not all(any(row) for row in A): raise DomainError7('%s: zero row in A' % site)
    g = 0
    for z in x: g = gcd(g, z)
    if g != 1: raise DomainError7('%s: x not primitive (gcd %d)' % (site, g))
    if [sum(a * z for a, z in zip(row, x)) for row in A] != list(u): raise DomainError7('%s: u != A x' % site)
    if rank(A) != r: raise DomainError7('%s: rank A != %d' % (site, r))
