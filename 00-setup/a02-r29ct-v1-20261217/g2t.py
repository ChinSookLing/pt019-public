"""PT019-R29-A02-v1 TEST for R29-E sec. 5 (G2, 'carry one mover'): exact Fractions, standard library only.
1) the R29-E sec. 5 worked example; 2) random instances: N = 3b-1, d = N+1, fixed rows = multiples of d,
b movers coprime to d; subproblem (fixed/d + one mover v, threshold N' = N-b+1) solved by an exact reference scan
(test harness only, not a rule); lift t = (s+k)/d, first k in 0..d-1 that passes D3 on the ORIGINAL row.
python3 -I g2t.py  (deterministic LCG)"""
from fractions import Fraction as F
from math import gcd, floor

def dist(y): y = y - floor(y); return min(y, 1 - y)
def accept(V, N, t):                                   # D3 on the original row, via a/D
    a, D = t.numerator, t.denominator
    return 0 < a < D and all(N * min((a * v) % D, (-a * v) % D) >= D for v in V)
def ref_solve(U, N):                                   # reference: some safe time for (N, U) or None (exact scan)
    cand = set()
    for i, u in enumerate(U):
        for k in range(2 * u): cand.add(F(2 * k + 1, 2 * u))
        for w in U[i + 1:]:
            for m in (u + w, abs(u - w)):
                if m:
                    for k in range(1, m): cand.add(F(k, m))
        for k in range(u):
            cand.add(F(N * k + 1, N * u))
    for x in sorted(cand):
        if 0 < x < 1 and all(dist(u * x) >= F(1, N) for u in U): return x
    return None
def g2_lift(fixed, movers, v, N, s):
    d = N + 1
    for k in range(d):
        t = (s + k) / d
        if accept(fixed + movers, N, t): return k, t
    return None

# 1) worked example
N = 8; V = [9, 18, 27, 36, 5, 7, 8]; s = F(1, 6)
assert all(dist(u * s) >= F(1, 6) for u in [1, 2, 3, 4, 5])
r = g2_lift([9, 18, 27, 36], [5, 7, 8], 5, N, s)
print('example N=8 V=%s sub=(1,2,3,4,5) s=1/6 -> k=%d t=%s  margins %s'
      % (V, r[0], r[1], [N * min((r[1].numerator * v) % r[1].denominator, (-r[1].numerator * v) % r[1].denominator) - r[1].denominator for v in V]))

# 2) random
seed = [20261217]
def rnd(k):
    seed[0] = (seed[0] * 6364136223846793005 + 1442695040888963407) % (1 << 64); return (seed[0] >> 11) % k
tot = fail = 0; skipped = 0; maxk = 0
for b in (2, 3, 4):
    N = 3 * b - 1; d = N + 1; Np = N - b + 1
    for _ in range(150):
        fixed = [d * (1 + rnd(12)) for _ in range(N - 1 - b)]
        movers = []
        while len(movers) < b:
            w = 1 + rnd(40)
            if gcd(w, d) == 1: movers.append(w)
        v = movers[rnd(b)]
        U = sorted(set([x // d for x in fixed] + [v]))
        s = ref_solve(U, Np)
        if s is None: skipped += 1; continue            # subproblem has no time at threshold 1/N' (premise fails)
        tot += 1
        r = g2_lift(fixed, movers, v, N, s)
        if r is None: fail += 1; print('FAIL', N, fixed, movers, v, s)
        else: maxk = max(maxk, r[0])
print('random G2 lifts: tried %d, lift failures %d, subproblem premise absent %d, max k used %d (<= d-1)' % (tot, fail, skipped, maxk))
