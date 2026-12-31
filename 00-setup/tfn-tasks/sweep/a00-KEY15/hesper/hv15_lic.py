"""A03 own brute check of Licence 7 p p 2 4 for small p (bitmask over k in [1,7p))."""
import sys
def masks(p):
    d = 7 * p
    def m(v):
        x = 0
        for k in range(1, d):
            r = (k * v) % d
            if 7 * min(r, d - r) >= d:
                x |= 1 << k
        return x
    A = {a: m(7 * a) for a in range(1, p)}
    U = sorted({m(u) for u in range(1, d) if u % 7})
    return A, U
def licence(p):
    A, U = masks(p)
    worst = None
    for a in range(1, p):
        for b in range(a, p):
            M0 = A[a] & A[b]
            us = sorted({u & M0 for u in U})
            if 0 in us: return False, (a, b, 'single')
            pairs = sorted({x & y for i, x in enumerate(us) for y in us[i:]})
            if 0 in pairs: return False, (a, b, 'pair')
            # need: no two pair-ANDs with zero AND
            ps = pairs
            for i, x in enumerate(ps):
                for y in ps[i:]:
                    if x & y == 0:
                        return False, (a, b, 'quad')
    return True, None
for p in map(int, sys.argv[1:]):
    A, U = masks(p)
    print("p", p, "distinct outer masks", len(U), "licence", licence(p), flush=True)
