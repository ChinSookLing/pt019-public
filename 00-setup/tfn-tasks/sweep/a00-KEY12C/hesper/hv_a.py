"""A03 (Hesper) own exact checks for KEY-12C §2 (five runners). No author module imported.
Exact integers / Fractions only.
  part A1: exhaustive existence, every multiset of 4 speeds in 1..80 (bitmask over a/d, d<=DMAX;
           leftovers by exact closed-interval intersection).
  part A2: independent implementation of the §2 constructive rule (from the paper text), every
           valid pair choice allowed by the text tried; output checked D3 on
           all multisets 1..60 and 200,000 random primitive tables up to 1e9 (+ targeted branch generators).
"""
import sys, random, time
from fractions import Fraction as F
from math import gcd, ceil
from itertools import combinations, combinations_with_replacement
from functools import reduce

def fold_ok(n, vs, t):
    a, d = t.numerator, t.denominator
    if not (0 < a < d): return False
    for v in vs:
        r = (a * v) % d
        if n * min(r, d - r) < d: return False
    return True

# ---------------- A1: exhaustive existence 1..80 ----------------
def part_a1(H=80, DMAX=200):
    n = 5
    pairs = [(d, a) for d in range(2, DMAX + 1) for a in range(1, d)]
    masks = [0] * (H + 1)
    for v in range(1, H + 1):
        m = 0
        for i, (d, a) in enumerate(pairs):
            r = (a * v) % d
            if n * min(r, d - r) >= d: m |= 1 << i
        masks[v] = m
    cnt = 0; left = []; maxd = 0; arg = None
    for a in range(1, H + 1):
        ma = masks[a]
        for b in range(a, H + 1):
            mb = ma & masks[b]
            for c in range(b, H + 1):
                mc = mb & masks[c]
                for d in range(c, H + 1):
                    m = mc & masks[d]
                    cnt += 1
                    if m == 0:
                        left.append((a, b, c, d)); continue
                    low = (m & -m).bit_length() - 1
                    dd = pairs[low][0]
                    if dd > maxd: maxd, arg = dd, ((a, b, c, d), F(pairs[low][1], dd))
    # leftovers: exact interval intersection
    left_bad = []
    for W in left:
        if not interval_exists(5, W): left_bad.append(W)
    return dict(count=cnt, leftovers=len(left), leftover_bad=left_bad, max_least_den=maxd, arg=str(arg))

def interval_exists(n, W):
    # good set of speed v: union_j [(j+1/n)/v, (j+1-1/n)/v] within [0,1]; closed.
    cur = [(F(j * n + 1, n * W[0]), F(j * n + n - 1, n * W[0])) for j in range(W[0])]
    for v in W[1:]:
        iv = [(F(j * n + 1, n * v), F(j * n + n - 1, n * v)) for j in range(v)]
        out = []; i = k = 0
        while i < len(cur) and k < len(iv):
            lo = max(cur[i][0], iv[k][0]); hi = min(cur[i][1], iv[k][1])
            if lo <= hi: out.append((lo, hi))
            if cur[i][1] < iv[k][1]: i += 1
            else: k += 1
        cur = out
        if not cur: return False
    return True

# ---------------- A2: §2 constructive rule (own implementation) ----------------
def Ffold(z, d):
    r = z % d
    return min(r, d - r)

def small_time(n, vs, rng):
    """existence black box for the 2- or 3-row core (KEY-12B 3/4-person existence):
    exact rational found by explicit/derandomised search, verified exactly."""
    vs = list(vs)
    g = reduce(gcd, vs); ws = [v // g for v in vs]
    # try structured candidates first
    cands = []
    for i in range(len(ws)):
        for j in range(i, len(ws)):
            for s in (ws[i] + ws[j], abs(ws[i] - ws[j])):
                if s > 0:
                    for k in (1, 2, 3):
                        cands.append(k * s)
    for d in range(2, 40): cands.append(d)
    for D in cands:
        if D <= 2000:
            for a in range(1, D):
                t = F(a, D)
                if fold_ok(n, ws, t): return t / g
        else:
            # residue-targeted: for each target a with a*w0 mod D in middle band, need inverse; sample
            for _ in range(200):
                a = rng.randrange(1, D)
                t = F(a, D)
                if fold_ok(n, ws, t): return t / g
    BIG = 10 ** 15
    for _ in range(200000):
        t = F(rng.randrange(1, BIG), BIG)
        if fold_ok(n, ws, t): return t / g
    raise RuntimeError(('no core time', vs))

def classes(r):  # residue class mod 5: 'A' = ±1, 'B' = ±2
    return 'A' if r % 5 in (1, 4) else 'B'

def x_for_pair(M, u, v, w):
    """§2.2 rule. u<=v chosen pair (same residue, or opposite with w other class)."""
    if v < M: return F(1, M), 'near'
    if u == v: return F(1, M), 'repeat'
    same = (u - v) % 5 == 0
    D = v - u if same else v + u
    assert D > 0 and D % 5 == 0
    if M % D != 0:
        s = Ffold(M, D)
        k = -(-D // (5 * s))
        return F(5 * k, D), 'align'
    assert same and D <= M < v, (M, u, v, w)
    L = 2 if (D == M and (w - v) % 5 * ((w + v) % 5) == 0) else 1
    a = -(-L * v // M)
    return F(a, v), 'draw%d' % L

def valid_pairs(z):
    """all pair choices the text allows: same-residue pair if any exists (preferred, mandatory),
    otherwise an opposite pair whose third row is in the other class."""
    same, opp = [], []
    for i, j in combinations(range(3), 2):
        u, v = sorted((z[i], z[j])); w = z[3 - i - j]
        if (u - v) % 5 == 0: same.append((u, v, w))
        elif (u + v) % 5 == 0 and classes(w) != classes(u): opp.append((u, v, w))
    return same if same else opp

def construct(W, rng, all_choices=True):
    """returns list of (time, branch) — one per allowed pair choice (or the single x)."""
    g = reduce(gcd, W); B = [v // g for v in W]
    core = [v for v in B if v % 5 == 0]
    out = []
    if len(core) == 0:
        xs = [(F(1), 'free')]
    elif len(core) >= 2:
        assert len(core) < 4
        y = small_time(len(core) + 1, core, rng)
        xs = [(5 * y, 'core%d' % len(core))]
    else:
        M = core[0]; z = [v for v in B if v % 5]
        vp = valid_pairs(z)
        if not vp: raise AssertionError(('no valid pair', W))
        if not all_choices: vp = vp[:1]
        xs = [x_for_pair(M, u, v, w) for (u, v, w) in vp]
    for x, why in xs:
        ok = None
        for j in range(5):
            t = ((x + j) / 5) % 1
            if fold_ok(5, B, t):
                ok = t; break
        if ok is None:
            out.append((None, why, x))
        else:
            assert fold_ok(5, W, ok / g)
            out.append((ok / g, why, x))
    return out

def part_a2_exhaustive(H=60):
    rng = random.Random(12)
    stats = {}; fails = []; n = 0
    for W in combinations_with_replacement(range(1, H + 1), 4):
        n += 1
        for t, why, x in construct(W, rng):
            stats[why] = stats.get(why, 0) + 1
            if t is None: fails.append((W, why, str(x)))
    return dict(tables=n, branch_counts=stats, failures=fails[:20], nfail=len(fails))

def gen_random(rng, H):
    while True:
        W = [rng.randint(1, H) for _ in range(4)]
        if reduce(gcd, W) == 1: return W

def gen_targeted(rng, H):
    """force one multiple-of-5 row M and a pair with v>M, including D | M cases."""
    kind = rng.randrange(4)
    while True:
        if kind == 0:  # D | M, D<M, same residue
            D = 5 * rng.randint(1, H // 50 + 1)
            M = D * rng.randint(2, 50)
            r = rng.choice([1, 2, 3, 4])
            u = rng.randint(M // 5 + 1, H) * 5 + r
            v = u + D
            w = rng.randint(1, H); 
            if w % 5 == 0: continue
        elif kind == 1:  # D == M
            M = 5 * rng.randint(1, H // 5)
            r = rng.choice([1, 2, 3, 4])
            u = rng.randint(0, H // 5) * 5 + r
            v = u + M
            w = rng.randint(1, H)
            if w % 5 == 0: continue
        elif kind == 2:  # small heights near equality edges
            M = 5 * rng.randint(1, 40)
            u = rng.randint(1, 3 * M); v = rng.randint(u, 3 * M); w = rng.randint(1, 3 * M)
            if u % 5 == 0 or v % 5 == 0 or w % 5 == 0: continue
        else:  # two/three multiples (core cases)
            k = rng.choice([2, 3])
            W = [5 * rng.randint(1, H // 5) for _ in range(k)] + [rng.randint(1, H) for _ in range(4 - k)]
            if sum(1 for x in W if x % 5 == 0) != k: continue
            if reduce(gcd, W) != 1: continue
            rng.shuffle(W); return W
        W = [M, u, v, w]
        if min(W) <= 0 or reduce(gcd, W) != 1: continue
        rng.shuffle(W); return W

def part_a2_random(N=200000, H=10 ** 9, seed=2027):
    rng = random.Random(seed)
    stats = {}; fails = []; signed = 0
    for i in range(N):
        W = gen_targeted(rng, H) if i % 2 else gen_random(rng, H)
        # occasionally scale by a common factor and flip signs (allowed by the theorem)
        if i % 7 == 0:
            g = rng.randint(2, 30); W = [g * x for x in W]
        for t, why, x in construct(W, rng):
            stats[why] = stats.get(why, 0) + 1
            if t is None: fails.append((W, why, str(x)))
    return dict(tables=N, branch_counts=stats, failures=fails[:20], nfail=len(fails))

if __name__ == '__main__':
    part = sys.argv[1]
    t0 = time.time()
    if part == 'a1': r = part_a1()
    elif part == 'ex': r = part_a2_exhaustive()
    elif part == 'rand': r = part_a2_random(int(sys.argv[2]) if len(sys.argv) > 2 else 200000)
    print(part, r)
    print('elapsed %.1f s' % (time.time() - t0))
