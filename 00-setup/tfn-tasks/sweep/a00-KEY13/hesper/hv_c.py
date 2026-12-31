"""A03 (Hesper) KEY-13 checks (c) §4 and (d) §2 branches 1-3. Own code; the only author code used is
six() as a black-box oracle (its outputs D3-checked here). Five/four-person sub-times come from A03's own
KEY-12C implementation (key12c/hesper/hv_a.py: construct, small_time), not author code."""
import sys, random, math, collections
import numpy as np
from fractions import Fraction as F
from math import gcd
from functools import reduce
sys.path.insert(0, '/workspace/work/sweep/key12c/hesper')
import hv_a as OWN12C
sys.path.insert(0, '/workspace/work/sweep/key13/a00/PT019-KEY-13-A00')
import six as AUTHOR  # black box only

def d3(W, t, n=6):
    t = F(t) % 1; a, d = t.numerator, t.denominator
    if not (0 < a < d): return False
    return all(n * min((a * v) % d, d - (a * v) % d) >= d for v in W)

def Fok(k, C, u):   # ||kC/(2u)|| >= 1/6
    r = (k * C) % (2 * u); return 3 * min(r, 2 * u - r) >= u

def five_time(rows, rng):
    for t, why, x in OWN12C.construct(list(rows), rng, all_choices=False):
        if t is not None: return t
    raise RuntimeError(rows)

out = []
def P(*a):
    s = ' '.join(str(x) for x in a); print(s); out.append(s); sys.stdout.flush()

# ---------- c1: quarter lemma, exhaustive mod 2u ----------
def c1(UMAX=200):
    bad = 0; fails = 0; quarter = 0; checked = 0
    for u in range(1, UMAX + 1):
        if u % 3 == 0: continue
        ks = np.arange(1, 2 * u, 2); cs = np.arange(2 * u)
        R = (cs[:, None] * ks[None, :]) % (2 * u)
        Pm = (3 * np.minimum(R, 2 * u - R) >= u).astype(np.int32)
        both = Pm @ Pm.T                     # number of odd k passing both coefficients
        for c in range(2 * u):
            for d in range(2 * u):
                checked += 1
                if c == 0 or d == 0: continue   # 2u | coefficient: excluded (row can be fully blocked)
                if both[c, d] == 0:
                    fails += 1
                    if u % 4 == 0 and (c % u) in (u // 4, 3 * u // 4) and (d % u) in (u // 4, 3 * u // 4):
                        quarter += 1
                    else:
                        bad += 1
                        if bad < 10: P('  c1 BAD', u, c, d)
    P('c1 quarter lemma: u<=%d (3∤u), all coefficient pairs mod 2u:' % UMAX, checked,
      'no-common-odd-k (excl. 2u|C,D):', fails, 'all quarter type:', quarter, 'violations:', bad)

# ---------- c2: random two-3-multiple tables, returns ----------
def crt_set(conds, L):
    """residues x mod L (L multiple of each modulus) with x mod m in allowed set, for all (m, allowed)"""
    x = np.arange(L, dtype=np.int64); ok = np.ones(L, bool)
    for m, allowed in conds: ok &= np.isin(x % m, list(allowed))
    return x[ok]

def lcm(*a): return reduce(lambda x, y: x * y // gcd(x, y), a)

def half_brute(u, C, B):
    return [k for k in range(1, 2 * u, 2) if Fok(k, C, u) and Fok(k, B, u)]

def c2(N, rng, H=10**9):
    cnt = collections.Counter(); bad = []
    for it in range(N):
        mode = rng.random()
        if mode < 0.5:   # generic random two-3-multiple table
            K = rng.randrange(1, H // 6); B = rng.randrange(1, (2 * H) // 3)
            if B % 2 == 0 and B > 2 * K: K, B = B // 2 + rng.randrange(0, 10), B
            outer = []
            while len(outer) < 3:
                w = rng.randrange(1, rng.choice([100, 10**4, H]))
                if w % 3: outer.append(w)
            if 3 * B % 6 == 0 and 3 * B > 6 * K: continue
            W = [6 * K, 3 * B] + outer
            if reduce(gcd, W) != 1: continue
            t, why = AUTHOR.six(W); cnt['generic:' + why] += 1
            if not d3(W, t): bad.append(('generic', W, t))
            # independent: for each outer u that admits an odd k (searched in first 3000 odd k) the 3 positions
            for u in outer:
                k = next((k for k in range(1, min(2 * u, 6000), 2) if Fok(k, 2 * K, u) and Fok(k, B, u)), None)
                if k is not None:
                    ts = [F(k, 6 * u) + F(j, 3) for j in range(3)]
                    if not any(d3(W, x) for x in ts): bad.append(('half-positions', W, u, k))
                    cnt['generic:own-half-hit'] += 1; break
            continue
        # constructed tables where every outer row fails the half step (quarter or division type)
        us = []
        while len(us) < 3:
            m = rng.randrange(1, 40)
            if m % 3 == 0: continue
            typ = rng.choice(['q', 'q', 'dC', 'dB'])
            u = 4 * m if typ == 'q' else m * rng.choice([1, 2])
            us.append((u, typ))
        L = lcm(*[2 * u for u, _ in us], 2)
        condC = [(2, {0})]; condB = []
        for u, typ in us:
            if typ == 'q':
                condC.append((u, {u // 4, 3 * u // 4})); condB.append((u, {u // 4, 3 * u // 4}))
            elif typ == 'dC': condC.append((2 * u, {0}))
            else: condB.append((2 * u, {0}))
        if L > 3 * 10**6: continue
        Cs = crt_set(condC, L); Bs = crt_set(condB, L) if condB else np.arange(L)
        if len(Cs) == 0 or len(Bs) == 0: cnt['inconsistent'] += 1; continue
        small = rng.random() < 0.3
        scale = 3 if small else H // L + 1
        C = int(rng.choice(Cs)) + L * rng.randrange(0, scale); K = C // 2
        B = int(rng.choice(Bs)) + L * rng.randrange(0, scale)
        if K == 0 or B == 0: continue
        outer = [u for u, _ in us]
        if B % 2 == 0 and 3 * B > 6 * K: continue
        W = [6 * K, 3 * B] + outer
        if reduce(gcd, W) != 1 or sum(1 for v in W if v % 2) == 1: cnt['skip-prim/parity'] += 1; continue
        if any(v % 3 == 0 for v in outer): continue
        if any(half_brute(u, 2 * K, B) for u in outer): cnt['half-not-failing'] += 1; continue
        cnt['all-half-fail'] += 1
        M = 6 * K
        # structural claims
        for u in outer:
            if u > K and not (u % 2 == 0 and B % 2 == 0 and 2 * K <= 5 * B): bad.append(('u>K claim', W))
        if 5 * B < 2 * K:
            if max(outer) > K: bad.append(('fastest premise', W))
            x = five_time(outer + [3 * B], rng)
            ok = [d3(W, x - F(1, 6 * M)), d3(W, x + F(1, 6 * M))]
            cnt['own-fastest'] += 1
            if not any(ok): bad.append(('fastest return', W, x))
        else:
            if sum(u <= K for u in outer) < 2: bad.append(('near premise', W))
            a = B // (2 * K) + 1; a += (a % 6 == 0)
            if not (B <= 2 * K * a <= 5 * B): bad.append(('near a-range', W, a))
            if not any(d3(W, F(a, 18 * B) + F(j, 3)) for j in (1, 2)): bad.append(('near return', W, a))
            cnt['own-near'] += 1
        t, why = AUTHOR.six(W); cnt['built:' + why] += 1
        if not d3(W, t): bad.append(('six', W, t))
    P('c2 two-3-multiple tables (heights to %g):' % H, sorted(cnt.items()), 'failures', len(bad))
    for b in bad[:15]: P('  c2 BAD', b)

def c3():
    bad = 0
    for u in range(4, 4 * 10**5, 4):
        if u % 3 == 0: continue
        C, B = 7 * u // 4, u // 4
        if not (Fok(3, C, u) and Fok(3, B, u)): bad += 1
    P('c3 large-k=3: B=u/4, 2K=7u/4, k=3 passes both for all 4|u<4e5, 3∤u; failures', bad)

# ---------- d: §2 branches 1-3 ----------
def d(N, rng, H=10**9):
    cnt = collections.Counter(); bad = []
    def r3(): 
        while True:
            w = rng.randrange(1, rng.choice([100, 10**5, H]))
            if w % 3: return w
    for it in range(N):
        br = it % 3
        if br == 0:   # no multiple of 6
            W = []
            while len(W) < 5:
                w = rng.randrange(1, rng.choice([100, 10**5, H]))
                if w % 6: W.append(w * rng.choice([1, -1]))
            cnt['b1'] += 1
            if not d3(W, F(1, 6)): bad.append(('b1', W))
        elif br == 1: # exactly one odd row; four even rows incl. a multiple of 6
            ev = [2 * rng.randrange(1, rng.choice([50, 10**5, H // 2])) for _ in range(4)]
            ev[0] = 6 * rng.randrange(1, rng.choice([50, 10**5, H // 6]))
            o = 2 * rng.randrange(0, rng.choice([50, 10**5, H // 2])) + 1
            W = ev + [o]
            if reduce(gcd, W) != 1: continue
            x = five_time(ev, rng)
            ok = d3(W, x) or d3(W, x + F(1, 2))
            cnt['b2'] += 1
            if not ok: bad.append(('b2', W, x))
        else:         # r = 3 or 4 multiples of 3 (one of them divisible by 6)
            r = rng.choice([3, 4])
            core = [3 * rng.randrange(1, rng.choice([50, 10**5, H // 3])) for _ in range(r)]
            core[0] = 6 * rng.randrange(1, rng.choice([50, 10**5, H // 6]))
            W = core + [r3() for _ in range(5 - r)]
            if reduce(gcd, W) != 1: continue
            x = five_time(core, rng) if r == 4 else OWN12C.small_time(4, core, rng)
            ok = any(d3(W, x + F(j, 3)) for j in range(3))
            cnt['b3 r=%d' % r] += 1
            if not ok: bad.append(('b3', W, x))
        t, why = AUTHOR.six(W)
        if not d3(W, t): bad.append(('six', W, t))
        cnt['six:' + why] += 1
    P('d §2 branches 1-3 random (heights to %g):' % H, sorted(cnt.items()), 'failures', len(bad))
    for b in bad[:15]: P('  d BAD', b)

if __name__ == '__main__':
    part = sys.argv[1]; rng = random.Random(1313)
    if part == 'c1': c1(int(sys.argv[2]) if len(sys.argv) > 2 else 200)
    if part == 'c2': c2(int(sys.argv[2]), rng)
    if part == 'c3': c3()
    if part == 'd': d(int(sys.argv[2]), rng)
