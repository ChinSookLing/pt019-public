#!/usr/bin/env python3
"""A03 Hesper independent exact checks for PT-019 KEY-8 (own code, no author scripts).
Exact integers / Fractions only. Every time reported as found is re-checked by D3 on the full table."""
import sys, random, math, time
from fractions import Fraction as Fr
from math import gcd

random.seed(20261227)

def passes(N, rows, a, d):
    for v in rows:
        r = (a * v) % d
        if N * min(r, d - r) < d:
            return False
    return True

def passes_t(N, rows, t):
    return passes(N, rows, t.numerator, t.denominator)

def minfold(rows, a, d):
    return min(min((a * v) % d, d - (a * v) % d) for v in rows)

out = []
def P(*x):
    s = ' '.join(str(y) for y in x); print(s); out.append(s); sys.stdout.flush()

def isprime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

# ---------- generic existence search (sound: any returned t is D3-checked; may miss) ----------
def safe_pieces(N, v, l, r, K):
    """pieces of {t in [l,r]: frac(v t) in [1/N, 1-1/N]}, at most K spread over the k-range."""
    k0 = math.floor(l * v); k1 = math.floor(r * v)
    n = k1 - k0 + 1
    if n <= K: ks = range(k0, k1 + 1)
    else:
        ks = sorted(set([k0 + (i * (n - 1)) // (K - 1) for i in range(K)]))
    res = []
    for k in ks:
        a = Fr(N * k + 1, N * v); b = Fr(N * k + N - 1, N * v)
        lo = max(a, l); hi = min(b, r)
        if lo <= hi: res.append((lo, hi))
    return res

def search(N, rows, windows=None, K=12, cap=4000):
    rows = sorted(set(rows))
    ivs = windows or [(Fr(0), Fr(1, 2))]
    for v in rows:
        new = []
        per = max(2, min(K, cap // max(1, len(ivs))))
        for (l, r) in ivs:
            new.extend(safe_pieces(N, v, l, r, per))
        if not new: return None
        if len(new) > cap:
            step = len(new) / cap
            new = [new[int(i * step)] for i in range(cap)]
        ivs = new
    l, r = ivs[0]
    # pick the simplest-ish rational: left endpoint is exact boundary (equality allowed)
    t = l
    assert passes_t(N, rows, t)
    return t

def hit_small_denoms(N, rows, dmax):
    for d in range(2, dmax + 1):
        for a in range(1, d):
            if passes(N, rows, a, d): return (a, d)
    return None

T0 = time.time()
# ================= §2 two six-person examples =================
N = 6; p = 11
for rows, want, wantmin in [((111, 24, 36, 48, 115), Fr(61, 666), 111), ((12, 24, 36, 48, 6605), Fr(6485, 7926), 1321)]:
    w = rows[0]; M = rows[-1]
    res = [v % p for v in rows]
    if M <= (N - 1) * w:
        t = Fr(1, p) + Fr(N - 1, N * p * w); br = 1
    else:
        t = Fr(2, p) - Fr(N - 1, N * p * M); br = 2
        t = 1 - t  # mirror, as printed
    ok = (t == want) and passes_t(N, rows, t)
    mf = minfold(rows, t.numerator, t.denominator)
    grid = [a for a in range(1, p) if passes(N, rows, a, p)]
    P('S2 example', rows, 'residues', res, 'branch', br, 't', t, 'match', t == want, 'D3', ok,
      'minfold', mf, 'equality(N*min==D)', N * mf == t.denominator, 'want', wantmin, '| a/11 passing:', grid)

# ================= §2 Theorem A random =================
def thmA_time(N, rows):
    p = 2 * N - 1; w = rows[0]; M = rows[-1]
    if M <= (N - 1) * w: return Fr(1, p) + Fr(N - 1, N * p * w), 1
    return Fr(2, p) - Fr(N - 1, N * p * M), 2

cnt = bad = gridpass = 0; brs = [0, 0]; eq = 0
for it in range(3000):
    N = random.randint(3, 12); p = 2 * N - 1
    mode = random.random()
    big = random.choice([3, 10, 40, 120])
    cs = [random.randint(0, 10 ** big) for _ in range(N - 1)]
    if mode < 0.3:   # push into branch 1: make others close to M
        cs = [random.randint(0, 10 ** big) for _ in range(N - 1)]
    rows = [i + p * cs[i - 1] for i in range(1, N)]
    # make last row the maximum
    mx = max(rows[:-1])
    if rows[-1] < mx:
        rows[-1] = (N - 1) + p * ((mx - (N - 1)) // p + 1 + random.randint(0, 10 ** max(1, big // 2)))
    if random.random() < 0.15:  # small first row to force branch 2 sometimes
        rows[0] = 1 + p * random.randint(0, 3)
    if random.random() < 0.15:  # make M <= (N-1)w (branch 1): rows close
        base = random.randint(1, 10 ** big)
        rows = [i + p * (base + random.randint(0, 3)) for i in range(1, N)]
        mx = max(rows[:-1])
        if rows[-1] < mx: rows[-1] += p * ((mx - rows[-1]) // p + 1)
    assert all(rows[i - 1] % p == i % p for i in range(1, N)) and rows[-1] == max(rows) and min(rows) > 0
    t, br = thmA_time(N, rows); brs[br - 1] += 1
    cnt += 1
    if not (0 < t < 1 and passes_t(N, rows, t)): bad += 1
    mf = minfold(rows, t.numerator, t.denominator)
    if N * mf == t.denominator: eq += 1
    if any(passes(N, rows, a, p) for a in range(1, p)): gridpass += 1
P('S2 ThmA (8.1) random: tables', cnt, 'branch1/2', brs, 'D3 failures', bad, 'tables with some a/p passing', gridpass,
  'tables with exact equality at min', eq)

# no_grid general: N<p<2N, rows with residues 1..N-1 (any lifts) -> no a/p passes. exhaustive on residues
ng = 0; ngbad = 0
for N in range(3, 16):
    for p in range(N + 1, 2 * N):
        rows = list(range(1, N))
        ng += 1
        if any(passes(N, rows, a, p) for a in range(1, p)): ngbad += 1
P('S2 no_grid: N=3..15, all N<p<2N, residues 1..N-1:', ng, 'cases,', ngbad, 'with a passing a/p')

# ================= §2.1 (8.2) random on primes =================
cnt = bad = full = miss = skipped = 0
primesN = [N for N in range(3, 40) if isprime(2 * N - 1)]
for it in range(3000):
    N = random.choice(primesN); p = 2 * N - 1
    big = random.choice([2, 6, 20, 60])
    typ = random.random()
    if typ < 0.7:
        # all folded classes present, one row each, random signs, random lifts
        rows = []
        for i in range(1, N):
            r = i if random.random() < 0.5 else p - i
            rows.append(r + p * random.randint(0, 10 ** big))
        M = max(rows)
        cls = (-2 * M) % p
        # enforce (8.2): row(s) in class -2M must satisfy (N-1)v <= M; adjust that row to be small
        for j, v in enumerate(rows):
            if v % p == cls and (N - 1) * v > M:
                vv = cls  # smallest positive with this residue
                if (N - 1) * vv > M: vv = None
                if vv is None: break
                rows[j] = vv
        M = max(rows)
        cls = (-2 * M) % p
        if not all((N - 1) * v <= M for v in rows if v % p == cls):
            skipped += 1; continue
    else:
        k = random.randint(1, N - 1)
        rows = []
        while len(rows) < k:
            v = random.randint(1, 10 ** big)
            if v % p: rows.append(v)
        M = max(rows); cls = (-2 * M) % p
        if not all((N - 1) * v <= M for v in rows if v % p == cls):
            skipped += 1; continue
    assert len(rows) < N and all(v % p for v in rows)
    cnt += 1
    folded = set(min(v % p, p - v % p) for v in rows)
    missing = [i for i in range(1, N) if i not in folded]
    if missing:
        miss += 1
        i = missing[0]; a = pow(i, -1, p); t = Fr(a, p)
    else:
        full += 1
        a = pow(M, -1, p); t = Fr(a, p) + Fr(N - 1, N * p * M)
    if not passes_t(N, rows, t): bad += 1
P('S2.1 (8.2) random, p=2N-1 prime, N in', primesN[:6], '...: tables', cnt, '(all classes present', full,
  ', class missing', miss, '), D3 failures of the proof time', bad, '; skipped (generator could not meet 8.2)', skipped)

# ================= §3 counterexample =================
N, k, B, Q, T = 5, 2, 8, 5, 21
pts = 2 * k * B + 1
veto = sum(1 for j in range(pts) if min((T + j) % (N * Q), N * Q - (T + j) % (N * Q)) < Q)
P('S3 counterexample N=5,k=2,B=8,Q=5,T=21: lattice points', pts, 'strict vetoes', veto, '> 2B =', 2 * B, veto > 2 * B,
  '| 4k<=N+2?', 4 * k <= N + 2, '| Q<=B?', Q <= B)
# §3 join itself: random tests of the tag bound (each row vetoes <= 2B of 2kB+1 points when 4k<=N+2, Q<=B)
viol = 0; tests = 0
for it in range(20000):
    N = random.randint(3, 40); kmax = (N + 2) // 4
    if kmax < 1: continue
    k = random.randint(1, kmax); B = random.randint(1, 60); Q = random.randint(1, B); T = random.randint(0, 10 ** 6)
    tests += 1
    veto = sum(1 for j in range(2 * k * B + 1) if min((T + j) % (N * Q), N * Q - (T + j) % (N * Q)) < Q)
    if veto > 2 * B: viol += 1
P('S3 per-row veto bound random (4k<=N+2, Q<=B):', tests, 'cases,', viol, 'with >2B strict vetoes')

# ================= §4 N=49 example =================
N = 49; p = 97
core = [1 + 97 * 10 ** 4] + [i + 97 * i * i for i in range(2, 47)]
outer = [97 * 10 ** 17, 97 * 10 ** 21]
rows = core + outer
t = Fr(3062503092780316721323, 297062500000000000000000)
mf = minfold(rows, t.numerator, t.denominator)
S = w = 970001; H = 46; kk = 2
c86 = N * H * w + (p - N) * S + (2 * kk + 1) * p * w <= N * p * w
P('S4 N=49 example: rows', len(rows), '=N-1', len(rows) == N - 1, 'all >49', min(rows) > 49,
  'residues core', [v % p for v in core][:5], '... last', core[-1] % p, '| t reduced', gcd(t.numerator, t.denominator) == 1,
  'D3', passes_t(N, rows, t), 'minfold', mf, '== 6062500000000000000000', mf == 6062500000000000000000,
  '| outer block all a/97', not any(passes(N, outer, a, p) for a in range(1, p)), '| (8.6) holds', c86,
  '| core max <= S', max(core) <= S)
# §4 (8.6) reduction for H=N-3,k=2,p=2N-1
okred = all(((N * (N - 3) * w + (N - 1) * S + 5 * (2 * N - 1) * w <= N * (2 * N - 1) * w) ==
             ((N - 1) * S <= (N * N - 8 * N + 5) * w)) for N in range(3, 200) for w in range(1, 30) for S in range(w, 40 * w, 7))
P('S4 (8.6) at H=N-3,k=2,p=2N-1 equivalent to (N-1)S<=(N^2-8N+5)w (N<200 grid):', okred,
  '| N>=9,S<=(N-8)w suffices:', all((N - 1) * (N - 8) <= N * N - 8 * N + 5 for N in range(9, 10000)))

# ================= §5.3 lcm facts =================
def lcmr(xs):
    L = 1
    for x in xs: L = L * x // gcd(L, x)
    return L
P('S5.3 lcm(3,4,5,7)=', lcmr([3, 4, 5, 7]), '; lcm(7,9,11,13,15,16)=', lcmr([7, 9, 11, 13, 15, 16]))
enough_bad = []
for N in range(18, 5001):
    L1 = lcmr(range(2, N // 7 + 1)); L2 = lcmr(range(2, N // 3 + 1))
    if N >= 49 and not (L1 >= 2 * N and L2 >= (2 * N) ** 2): enough_bad.append(N)
P('S5.3 Enough N (2N) via lcm(2..N/7)>=2N and lcm(2..N/3)>=(2N)^2, N=49..5000 failures:', enough_bad[:10], len(enough_bad))
fail_small = [N for N in range(18, 49) if not (lcmr(range(2, N // 7 + 1)) >= 2 * N and lcmr(range(2, N // 3 + 1)) >= (2 * N) ** 2)]
P('   (for info) N in 18..48 where Enough N (2N) fails:', fail_small)
# t(t+1)(t+2) step
bad3 = 0
for t_ in range(98, 3000):
    if ((t_ + 2) * (t_ + 1)) % t_ != 2 % t_: bad3 += 1
P('S5.3 (t+2)(t+1) = 2 mod t for t=98..2999 failures:', bad3,
  '; 2(2N)^2 <= t(t+1)(t+2) with t=floor(N/3)-2, N=300..20000 failures:',
  sum(1 for N in range(300, 20001) if not (2 * (2 * N) ** 2 <= (N // 3 - 2) * (N // 3 - 1) * (N // 3))),
  '; t*(t+1)>=2N with t=floor(N/7)-1, N=112..20000 failures:',
  sum(1 for N in range(112, 20001) if not ((N // 7 - 1) * (N // 7) >= 2 * N)))

# ================= §6.1 Sol family =================
bad = 0; cnt = 0
for it in range(3000):
    M = random.choice([random.randint(1, 50), random.randint(1, 10 ** 6), random.randint(1, 10 ** 60)])
    rows = [random.randint(M, 2 * M) for _ in range(5)]
    t = Fr(1, 2) + Fr(1, 6 * M)
    cnt += 1
    if not passes_t(6, rows, t): bad += 1
orig = []
for l in range(0, 12):
    M = 60 * 2 ** l; rows = [M, M + 1, M + 7, M + 11, M + 13]; t = Fr(1, 2) + Fr(1, 6 * M)
    mf = minfold(rows, t.numerator, t.denominator)
    orig.append(passes_t(6, rows, t) and 6 * min(((t.numerator * M) % t.denominator), t.denominator - (t.numerator * M) % t.denominator) == t.denominator)
P('S6.1 Sol t=1/2+1/(6M), 5 rows in [M,2M], random M up to 1e60:', cnt, 'tables,', bad, 'failures; original M=60*2^l (l<12) pass with row-1 equality:', all(orig))

# sol_pair
N = 6; cnt = bad = 0; ineq_bad = 0
tA = time.time()
for it in range(2000):
    M = random.choice([random.randint(14, 100), random.randint(14, 10 ** 6), random.randint(14, 10 ** 40)])
    core = [M + random.randint(0, 7) for _ in range(3)]
    outer = [random.choice([M + 10 + random.randint(0, 20), M + 10 + random.randint(0, 10 ** 8), random.randint(M + 10, 10 ** 80)]) for _ in range(2)]
    rows = core + outer
    w, H, S, k = M, M + 7, M + 10, 2
    if not ((S + 2 * k * w) * H + w * S <= N * w * S): ineq_bad += 1
    cnt += 1
    # constructive check of the claimed route: closed strip [1/(Nw), 1/(Nw)+2k/(NS)] is core-safe, then search inside it
    l = Fr(1, N * w); r = l + Fr(2 * k, N * S)
    coreok = all(Fr(1, N) <= v * l and v * r <= 1 - Fr(1, N) for v in core)
    t = search(N, outer, windows=[(l, r)], K=40)
    if not (coreok and t is not None and passes_t(N, rows, t)): bad += 1
P('S6.1 sol_pair N=6, M>=14, 3 core in [M,M+7], 2 outer >=M+10 (up to 1e80):', cnt, 'tables;',
  '(8.4) inequality failures', ineq_bad, '; strip [1/(6M),1/(6M)+4/(6(M+10))] core-safe and outer rows joined inside it: failures', bad,
  '(%.1fs)' % (time.time() - tA))

# ================= §6.2 table =================
tab = {
 1: ([1,3,4,5,9], Fr(1,6), 1), 2: ([1,4,5,6,7,11], Fr(15,49), 7), 3: ([1,2,3,4,5,7,12], Fr(1,8), 1),
 4: ([1,3,4,5,7,11,12], Fr(1,8), 1), 5: ([1,3,4,5,7,11,18], Fr(1,8), 1), 6: ([1,4,5,6,7,11,13], Fr(1,8), 1),
 7: ([2,6,7,8,10,13,14], Fr(3,16), 2), 8: ([1,2,3,4], Fr(1,5), 1), 9: ([2,7,10,12,13,16], Fr(4,35), 5),
 10: ([2,6,8,10,13,280], Fr(1121,1960), 280), 12: ([3,5,12,16], Fr(11,15), 3),
}
for key, (rows, t, m) in tab.items():
    N = len(rows) + 1
    mf = minfold(rows, t.numerator, t.denominator)
    P('S6.2 table', key, 'N=%d' % N, 't', t, 'D3', passes_t(N, rows, t), 'minfold', mf, 'match', mf == m)
rows11 = [1, 27720, 55440, 271657, 271703]
P('S6.2 table 11 (N=6): 3/17 D3', passes(6, rows11, 3, 17), 'minfold', minfold(rows11, 3, 17), '; 5/29 D3', passes(6, rows11, 5, 29), 'minfold', minfold(rows11, 5, 29))
rows13 = [v for v in range(1, 30038) if v not in (30030, 30036)] + [60060, 60072]
N13 = 30038
P('S6.2 table 13: rows', len(rows13), 'N', N13, 'rows==N-1', len(rows13) == N13 - 1, '1/30038 D3', passes(N13, rows13, 1, 30038),
  'minfold', minfold(rows13, 1, 30038))

# ================= §7 stress tables =================
for rows, t, m in [([288, 298, 1224, 1435, 3568], Fr(1, 10), 2), ([288, 397, 1015, 1743, 3370], Fr(3, 13), 3)]:
    N = 6
    res = [v % 11 for v in rows]
    hits = [(a, d) for d in range(2, 13) for a in range(1, d) if passes(N, rows, a, d)]
    mf = minfold(rows, t.numerator, t.denominator)
    M = max(rows); c = (-2 * M) % 11
    occ = [v for v in rows if v % 11 == c]
    P('S7 stress', rows, 'res mod 11', res, '| t', t, 'D3', passes_t(N, rows, t), 'minfold', mf, 'match', mf == m,
      '| denominators 2..12 hits', hits, '| -2M class', c, 'occupied by', occ, '5*occ>M', [5 * v > M for v in occ],
      '| a/11 pass', [a for a in range(1, 11) if passes(N, rows, a, 11)])

P('elapsed so far %.1fs' % (time.time() - T0))

open('/workspace/work/sweep/key8/hv/hv.out', 'w').write('\n'.join(out) + '\n')
