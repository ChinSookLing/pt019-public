import sys
sys.argv_saved=list(sys.argv)
#!/usr/bin/env python3
"""A03 Hesper independent exact checks for PT-019 KEY-8 (own code, no author scripts).
Exact integers / Fractions only. Every time reported as found is re-checked by D3 on the full table."""
import sys, random, math, time
from fractions import Fraction as Fr
from math import gcd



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
# ================= §5 Theorem C random =================
def thmC_table():
    N = random.randint(49, 60)
    M = random.choice([random.randint(1, 200), random.randint(1, 10 ** 6), random.randint(1, 10 ** 30), random.randint(10 ** 99, 10 ** 100)])
    D = random.randint(0, min(M, N))
    core = [M + random.randint(0, D) for _ in range(N - 3)]
    if random.random() < 0.5 and D > 0:
        core[0] = M; core[1] = M + D
    g = random.choice([1, 2, random.randint(1, 12), random.randint(1, 10 ** 6), random.randint(1, 10 ** 20)])
    def pick():
        r = random.random()
        if r < 0.25: return random.randint(1, 5)
        if r < 0.5: return random.randint(1, 10 ** 4)
        if r < 0.75: return g * M + random.randint(-50, 50) if g * M > 60 else random.randint(1, 100)
        return random.randint(1, 10 ** 120)
    s, b = pick(), pick()
    rows = [g * v for v in core] + [s, b]
    return N, M, D, g, s, b, rows

cnt = found = 0; fails = []
tC = time.time()
NC = int(sys.argv[1]); random.seed(int(sys.argv[2]))
for it in range(NC):
    N, M, D, g, s, b, rows = thmC_table()
    cnt += 1
    t = search(N, rows, K=12, cap=3000)
    if t is None:
        # try windows near 1/q
        gm = g * M
        wins = []
        for q in range(2, N // 3 + 1):
            wins.append((Fr(1, q), Fr(1, q) + Fr(12, N * gm)))
        t = search(N, rows, windows=wins, K=24, cap=4000)
    if t is not None and passes_t(N, rows, t): found += 1
    else: fails.append((N, M, D, g, s, b))
    if time.time() - tC > 100: break
P('S5 ThmC random N=49..60, core of N-3 in [M,M+D], D<=min(M,N), M up to 1e100, g up to 1e20, s,b incl 1..5 and up to 1e120:',
  cnt, 'tables, time found + D3 verified', found, ', not found', len(fails), fails[:3], '(%.1fs)' % (time.time() - tC))

open('/workspace/work/sweep/key8/hv/hvC-%s.out'%sys.argv[2], 'w').write('\n'.join(out) + '\n')
