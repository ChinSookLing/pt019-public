"""A03 independent checks for KEY-15 (own code; no author module imported)."""
import random, sys
from itertools import product
from math import lcm, isqrt, prod, gcd
from fractions import Fraction

T = (5, 13, 17, 19, 29, 31, 37, 41, 43)

def d3(n, V, a, d):
    """integer D3: n*min(av mod d, d - av mod d) >= d for every row"""
    for v in V:
        m = (a * v) % d
        if n * min(m, d - m) < d:
            return False
    return True

def grid_ok(n, V, d):
    return [k for k in range(1, d) if d3(n, V, k, d)]

out = []
P = lambda *a: (out.append(" ".join(map(str, a))), print(*a))

# 1. all 2^9 ordered assignments of the nine factors to two rows
best = None; vals = []
for where in product((0, 1), repeat=9):
    rows = [1, 1]
    for w, p in zip(where, T):
        rows[w] = lcm(rows[w], p)
    vals.append((max(rows), tuple(rows)))
vals.sort()
P("assignments", len(vals), "min over assignments of max row LCM", vals[0][0], "rows", vals[0][1])
P("distinct max values <= 1110265:", sorted(set(v for v, _ in vals if v <= 1110265)))
P("next best max", sorted(set(v for v, _ in vals))[1])
cut = vals[0][0] - 1
P("cutoff (largest B with no partition)", cut)
pr = prod(T)
P("prod T", pr, "isqrt(prod-1)", isqrt(pr - 1), "gain", cut - isqrt(pr - 1))
# all primes => LCM = product, check
assert all(gcd(a, b) == 1 for i, a in enumerate(T) for b in T[i + 1:])

# places(B, r, T) by brute force of my own (assign each factor to one of r rows)
def places(B, r, Tl):
    if r == 0:
        return len(Tl) == 0
    for where in product(range(r), repeat=len(Tl)):
        rows = [1] * r
        for w, p in zip(where, Tl):
            rows[w] = lcm(rows[w], p)
        if max(rows) <= B:
            return True
    return False
P("places(1110264,2,T)", places(1110264, 2, list(T)), "places(1110265,2,T)", places(1110265, 2, list(T)))

# 2. failure table and 2/11
W = (7 * 1110265, 7 * 1108927, 1, 2, 3, 4)
assert W == (7771855, 7762489, 1, 2, 3, 4)
for p in T:
    s = grid_ok(7, W, 7 * p)
    P("denominator", 7 * p, "safe k count", len(s))
    assert not s
P("2/11 residues", [(2 * v) % 11 for v in W], "D3", d3(7, W, 2, 11),
  "min fold", min(Fraction(min((2 * v) % 11, 11 - (2 * v) % 11), 11) for v in W))
# blocking reason: each 7p has a row 7a with p | a
for p in T:
    assert 1110265 % p == 0 or 1108927 % p == 0
# least safe denominator for the failure table
for d in range(2, 200):
    s = grid_ok(7, W, d)
    if s:
        P("least safe denominator for failure table", d, "first k", s[0]); break
# just-inside tables: (x,y) <= 1110264 -> some p in T with p∤x, p∤y and grid 7p has a safe time
random.seed(15)
bad = 0; cnt = 0
for _ in range(300):
    x = random.randint(1, 1110264); y = random.randint(1, 1110264)
    U = [random.choice([u for u in range(1, 10**9) if True]) if False else random.randint(1, 10**12) for _ in range(4)]
    U = [u if u % 7 else u + 1 for u in U]
    V = (7 * x, 7 * y, *U)
    ps = [p for p in T if x % p and y % p]
    assert ps  # partition impossible => some p avoids both
    ok = any(grid_ok(7, V, 7 * p) for p in ps[:3]) or any(grid_ok(7, V, 7 * p) for p in ps)
    cnt += 1; bad += (not ok)
P("random inside-box tables (x,y<=1110264, U to 1e12 non-mult-7)", cnt, "failures", bad)

# 3. places_iff semantics on small inputs, both sides brute force
def rhs(B, r, Tl):
    for Wt in product(range(1, B + 1), repeat=r):
        if all(any(w % p == 0 for w in Wt) for p in Tl):
            return True
    return False
random.seed(1)
tests = 0; mism = 0; emptyT = 0
for _ in range(4000):
    r = random.randint(0, 3)
    L = random.randint(0, 4)
    Tl = [random.randint(1, 12) for _ in range(L)]
    B = random.randint(0, 30) if r <= 2 else random.randint(0, 14)
    a = places(B, r, Tl); b = rhs(B, r, Tl)
    tests += 1; mism += (a != b); emptyT += (L == 0)
P("places_iff random tests", tests, "mismatches", mism, "(empty T cases", emptyT, ")")
# edge: B=0, r>0, T empty -> both false (lean: join [] = 1 > 0)
P("edge B=0 r=1 T=[]:", places(0, 1, []), rhs(0, 1, []), "; r=0 T=[]:", places(5, 0, []), rhs(5, 0, []))
P("noncoprime [4,6,9] two rows min max", min(max(lcm(*[p for w, p in zip(wh, [4, 6, 9]) if w == i] or [1]) for i in (0, 1)) for wh in product((0, 1), repeat=3)))

# 4. complete_iff reverse construction: outer rows all 1 (repeated); test distinct-outer variants
# For the N=7 edge, a distinct-outer blocked table exists (edge table, U=1,2,3,4). Check for general small
# instances whether "places true" still gives a blocked table with distinct primitive outer rows.
P("edge table outer rows distinct:", len(set(W[2:])) == 4, "gcd(table)", gcd(*W))
out_path = sys.argv[1] if len(sys.argv) > 1 else None
if out_path:
    open(out_path, "w").write("\n".join(out) + "\n")
