#!/usr/bin/env python3
"""gridcompare.py -- Fable's own checks for card PT019-Q289-FABLE-3.
1. my lattice criterion G2 (card PT019-Q289-FABLE-2) is the same inequality as A00's (A);
2. A00's family (1,...,N-2,T), N = 16, T = lcm(1..5N^2): strictly safe time, but G2 = (A) fails on every lattice tried;
3. lemma G3 (a low-shell lattice point for the rows not divisible by Q, plus a small shift for the rows divisible by Q).
No input files, no network. Python 3 standard library + numpy.  Lattice averages are float; times are checked in exact arithmetic."""
import math, random, sys, itertools
from fractions import Fraction as F
from functools import reduce
import numpy as np

checks = {}; names = []
def chk(name, cond):
    if name not in checks:
        checks[name] = [0, 0]; names.append(name)
    checks[name][1] += 1
    if cond: checks[name][0] += 1
    return bool(cond)
def residues(v, Q):
    r = (np.arange(Q)[:, None] * np.array([x % Q for x in v], dtype=np.int64)[None, :]) % Q
    return np.minimum(r, Q - r)
def safe_exact(v, N, t): return all(N * min((x * t) % 1, 1 - (x * t) % 1) >= 1 for x in v)

# ---------------- Part 1: G2 and (A) ----------------
print("== Part 1: G2 (weights 1 - cos, averages) against A00's (A) (weights sin^2, sums) ==")
rng = random.Random(1); okprop = True; oksame = True
for _ in range(400):
    d = rng.randrange(3, 10); N = d + 1; v = sorted(rng.sample(range(1, 61), d)); Q = rng.randrange(2, 90); h = rng.choice((1, 2, 3))
    r = residues(v, Q); m = -(-Q // N) - 1
    xc = 1.0 - np.cos(2 * np.pi * r / Q); a = 2 * math.sin(math.pi * m / Q) ** 2
    g2 = (2.0**h - a**h + d * a**h) * (xc**h).prod(1).mean() - (2 * a)**h * sum(np.delete(xc**h, j, 1).prod(1).mean() for j in range(d))
    xs = np.sin(np.pi * r / Q) ** 2; lam = math.sin(math.pi * m / Q) ** 2
    Z = (xs**h).prod(1).sum(); Zi = sum(np.delete(xs**h, j, 1).prod(1).sum() for j in range(d))
    A = Z - lam**h * (Zi - (d - 1) * Z)
    scale = 2.0**(h * (d + 1)) / Q
    okprop = okprop and abs(g2 - scale * A) <= 1e-9 * max(abs(g2), abs(scale * A), 1e-300) + 1e-12
    if abs(A) > 1e-9 * max(Z, 1e-300): oksame = oksame and (g2 > 0) == (A > 0)
chk("1: G2 margin = 2^(h(d+1))/Q times the (A) margin  (400 random cases)", okprop)
chk("1: G2 and (A) decide the same  (400 random cases)", oksame)

# ---------------- Part 2: A00's family ----------------
print()
print("== Part 2: A00's family V = (1,...,N-2,T), N = 16, T = lcm(1..1280), power h = 1 ==")
N = 16; B = 5 * N * N; T = reduce(lambda x, y: x * y // math.gcd(x, y), range(1, B + 1)); V = list(range(1, N - 1)) + [T]; d = len(V)
chk("2: every Q <= 5N^2 divides T, so the row T is at home on all those lattices (Z = 0)", all(T % Q == 0 for Q in range(1, B + 1)))
t = F(T + 2, N * T)
chk("2: t = (T+2)/(NT) is strictly safe for the whole list", all(N * min((x * t) % 1, 1 - (x * t) % 1) > 1 for x in V))
nsafe = nhold = nzero = 0; minfac = None; qs = list(range(B + 1, 3001)) + [10007, 20011, 40009, 65537]
for Q in qs:
    r = residues(V, Q); m = -(-Q // N) - 1; lam = math.sin(math.pi * m / Q) ** 2
    nsafe += bool((r > m).all(1).any())
    xs = np.sin(np.pi * r / Q) ** 2; Wv = xs.prod(1); pos = Wv > 0
    Z = Wv.sum(); Zi = sum(np.delete(xs, j, 1).prod(1).sum() for j in range(d))
    nhold += Z > lam * (Zi - (d - 1) * Z)
    nzero += not pos.any()
    if pos.any():
        fac = lam * (1 + (1.0 / xs[pos] - 1).sum(1)).min()
        minfac = fac if minfac is None else min(minfac, fac)
print("lattices tried: Q = %d..3000 and four larger primes (%d in all) ; Q still dividing T (weight zero everywhere): %d ; with a safe lattice point: %d ; on which G2 = (A) holds: %d" % (B + 1, len(qs), nzero, nsafe, nhold))
print("smallest value of lambda_Q (1 + sum(1/x_i - 1)) over all lattice points with W > 0: %.6f  (A00's bound 323/320 = %.6f)" % (minfac, 323 / 320))
chk("2: G2 = (A) holds on none of these lattices, although many of them contain safe points", nhold == 0 and nsafe > 0)
chk("2: at every lattice point with W > 0 the right side of (A) exceeds the left by the factor >= 323/320", minfac >= 323 / 320)

# ---------------- Part 3: lemma G3 ----------------
print()
print("== Part 3: lemma G3 (lattice point k/Q for the rows not divisible by Q, then a shift of at most 1/(2 gcd) for the rows divisible by Q) ==")
def sub_solution(w):
    """sigma in (0, 1/2] with ||w_i sigma|| >= 1/(len(w)+1) for all i (smaller instance), by search over small denominators"""
    n = len(w) + 1
    if len(w) == 1: return F(1, 2)
    for Qp in range(2, 40 * n):
        for k in range(1, Qp // 2 + 1):
            if all(n * min((x * k) % Qp, Qp - (x * k) % Qp) >= Qp for x in w): return F(k, Qp)
    return None
def classify(v, Qmax_factor=2):
    """'point': a reduced k/Q with Q <= 2N is safe for all rows;  'G3': lemma G3 gives a safe time;  else None"""
    g = reduce(math.gcd, v); v = [x // g for x in v]; N = len(v) + 1; g3 = None
    for Q in range(2, Qmax_factor * N + 1):
        for k in range(1, Q):
            if math.gcd(k, Q) != 1: continue
            Fr = [x for x in v if x % Q == 0]; S = [x for x in v if x % Q]
            pos = [F((x * k) % Q, Q) for x in S]
            if any(N * min(p, 1 - p) < 1 for p in pos): continue
            if not Fr: return 'point', F(k, Q)
            if g3 is None:
                Lp = min((1 - F(1, N) - p) / x for p, x in zip(pos, S)); Lm = min((p - F(1, N)) / x for p, x in zip(pos, S))
                gF = reduce(math.gcd, Fr)
                if 2 * gF * max(Lp, Lm) >= 1:
                    sig = sub_solution([x // gF for x in Fr])
                    if sig is not None:
                        tt = F(k, Q) + sig / gF if 2 * gF * Lp >= 1 else F(k, Q) - sig / gF
                        chk("3: the time produced by G3 is safe for every row (exact arithmetic)", safe_exact(v, N, tt))
                        g3 = ('G3', tt)
    return g3 if g3 else (None, None)
kind, tt = classify(V)
base = [F(k, Q) for Q in range(2, 2 * N + 1) for k in range(1, Q) if abs(tt - F(k, Q)) == F(1, 2 * T)]
chk("3: G3 certifies A00's list with a lattice point of denominator <= 2N and a shift of 1/(2T)", kind == 'G3' and len(base) >= 1 and safe_exact(V, N, tt))
chk("3: t = 1/N + 1/(2T) is also strictly safe for A00's list", all(N * min((x * (F(1, N) + F(1, 2 * T))) % 1, 1 - (x * (F(1, N) + F(1, 2 * T))) % 1) > 1 for x in V))
print("A00's list (N = 16): %s at lattice point %s, shifted by 1/(2T)" % (kind, base[0] if base else None))
def in_H(v, N): return all(any(x % q == 0 for x in v) for q in range(2, N + 1))
def family(lists, label):
    cnt = {'point': 0, 'G3': 0, None: 0}; byN = {}
    for v in lists:
        c = classify(v)[0]; cnt[c] += 1
        if c is None: byN[len(v) + 1] = byN.get(len(v) + 1, 0) + 1
    if byN: label = label + " [neither, by N: %s]" % sorted(byN.items())
    print("%-56s lists %-5d safe reduced point with Q <= 2N: %-5d G3 with Q <= 2N: %-4d neither: %d" % (label, len(lists), cnt['point'], cnt['G3'], cnt[None]))
family([list(c) for dd in range(3, 9) for c in itertools.combinations(range(1, 13), dd)], "every subset of 1..12 of size 3..8")
rngf = random.Random(2026)
for NN in (10, 11, 12, 13, 14):
    L = []
    while len(L) < 150:
        v = sorted(rngf.sample(range(1, 2 * NN + 5), NN - 1))
        if in_H(v, NN): L.append(v)
    family(L, "hard class, subsets of 1..%d, N=%d" % (2 * NN + 4, NN))
for NN in (8, 10, 12):
    lc = reduce(lambda x, y: x * y // math.gcd(x, y), range(1, 2 * NN + 1))
    family([[lc] + sorted(rngf.sample(range(1, 61), NN - 2)) for _ in range(60)], "one speed = lcm(1..2N), others random <= 60, N=%d" % NN)
for NN in (16, 20, 24):
    TT = reduce(lambda x, y: x * y // math.gcd(x, y), range(1, 5 * NN * NN + 1))
    family([list(range(1, NN - 1)) + [TT]], "A00's list (1..N-2, lcm(1..5N^2)), N=%d" % NN)

print()
print("== Summary of checks (passed / cases) ==")
allok = True
for name in names:
    p, t_ = checks[name]; allok = allok and p == t_
    print("%-4s %6d / %-6d  %s" % ("OK" if p == t_ else "FAIL", p, t_, name))
print("ALL OK" if allok else "SOME CHECKS FAILED")
sys.exit(0 if allok else 1)
