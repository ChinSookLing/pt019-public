"""A03 (Hesper) independent checks for KEY-16 'Wall' (own code; author files not imported).
Safe criterion (equality legal): time k/d passes row v iff N*min(kv mod d, d - kv mod d) >= d.
"""
import sys, itertools, random
from math import gcd

def lcm(a, b): return a * b // gcd(a, b)
def lcml(T):
    q = 1
    for t in T: q = lcm(q, t)
    return q

def passes(N, W, k, d):
    for v in W:
        r = k * v % d
        if N * min(r, d - r) < d: return False
    return True

def build(N, q):
    h = N // 2
    return [N, 1] + [2 * q * i for i in range(1, h - 1)] + [N + 2 * q * j for j in range(1, h)]

def exit_time(N, q):
    x = next(x for x in range(1, N) if x * q % N == 1)
    return x + N if x == 1 else x

def blocked(N, W, d):
    return not any(passes(N, W, k, d) for k in range(1, d))

def check_table(N, T, full=True):
    q = lcml(T); h = N // 2
    W = build(N, q)
    out = {}
    assert len(W) == N - 1, "rows"
    g = 0
    for v in W: g = gcd(g, v)
    assert g == 1, "primitive"
    assert sum(v % N == 0 for v in W) == 1, "one multiple"
    assert len(set(W)) == len(W), "distinct rows"
    assert max(W) == N + (N - 2) * q
    # every p in T and N*q itself blocked (exhaustive k scan)
    for p in sorted(set(T)) + ([q] if full else []):
        assert blocked(N, W, N * p), ("not blocked", N, T, p)
    a = exit_time(N, q)
    assert a % 2 == 1 and 2 <= a <= 2 * N - 2
    res = [a * v % (2 * N) for v in W]
    assert passes(N, W, a, 2 * N), ("exit fails", N, T)
    assert min(min(r, 2 * N - r) for r in res) == 2  # tight: fold exactly 2 -> exactly 1/N
    return W, q, a, res

def distinct_lemma(N, q):
    """Conditional check of step 1: for every k in 1..Nq-1 for which the rows 2qi (1<=i<=h-2)
    are safe, the h residues k(N+2qj) mod Nq (0<=j<h) are pairwise distinct; also check the
    e=h-1 pairs specifically use row 2q."""
    h = N // 2; D = N * q
    mids = [2 * q * i for i in range(1, h - 1)]
    cnt = 0; e_last = 0
    for k in range(1, D):
        if not passes(N, mids, k, D): continue
        cnt += 1
        r = [k * (N + 2 * q * j) % D for j in range(h)]
        assert len(set(r)) == h, ("distinct fails", N, q, k)
        # e=h-1: r_0 == r_{h-1} would force D | k*2q*(h-1); with D | k*2q*h -> D | k*2q -> row 2q fails
        if k * 2 * q * (h - 1) % D == 0:
            e_last += 1
            assert not passes(N, [2 * q], k, D)
    return cnt, e_last

def slot_lemma(N, q):
    """Step 2: for k where all h rows N+2qj are safe, residues are even, congruent mod 2q,
    lie in [q+1, D-q-1], slots floor((r-q)/(2q)) in 0..h-2."""
    h = N // 2; D = N * q
    tops = [N + 2 * q * j for j in range(h)]
    cnt = 0
    for k in range(1, D):
        if not passes(N, tops, k, D): continue
        cnt += 1
        r = [k * v % D for v in tops]
        assert all(x % 2 == 0 for x in r)
        assert len({x % (2 * q) for x in r}) == 1
        assert all(q < x < D - q for x in r)
        sl = [(x - q) // (2 * q) for x in r]
        assert all(0 <= s <= h - 2 for s in sl)
        # pigeonhole: h residues in h-1 slots -> two share a slot -> equal (same class mod 2q)
        assert len(set(r)) < h
    return cnt

if __name__ == "__main__":
    random.seed(16)
    base = {6: [5, 7, 11, 13, 25, 49, 17, 19, 23, 125, 121, 29],
            8: [3, 5, 7, 9, 11, 13, 25, 27, 17, 19, 49, 81],
            10: [3, 7, 9, 11, 13, 27, 49, 17, 19, 21, 23, 81],
            12: [5, 7, 11, 13, 25, 49, 17, 19, 23, 35, 121, 29]}
    stage = sys.argv[1] if len(sys.argv) > 1 else "all"
    stats = {}
    for N, pool in base.items():
        if stage not in ("all", "T%d" % N): continue
        ntab = 0; maxq = 0; qcap = 60000 if N <= 8 else 12000
        seen = set()
        lists = []
        for s in range(1, 5):
            for T in itertools.combinations(pool, s):
                lists.append(T)
        for T in lists:
            q = lcml(T)
            if q > qcap: continue
            key = (q, tuple(sorted(set(T))))
            if key in seen: continue
            seen.add(key)
            check_table(N, T); ntab += 1; maxq = max(maxq, q)
        stats[N] = (ntab, maxq)
        print(f"N={N}: {ntab} lists T (sizes 1..4, incl. prime powers), all p in T and Nq blocked (exhaustive k), a/(2N) passes with min fold exactly 1/N; max q {maxq}", flush=True)
    if stage not in ("all", "rest"): sys.exit(0)
    # single moduli q coprime to N, N = 6..20, q <= 101 (incl. q=1)
    c = 0
    for N in range(6, 21, 2):
        for q in range(1, 102):
            if gcd(N, q) == 1:
                check_table(N, [q]); c += 1
    print(f"single grids N=6..20 even, q<=101 coprime: {c} tables all OK")
    # lemmas, N=6 (h=3) emphasised, plus 8,10,12
    for N in (6, 8, 10, 12):
        tot = 0; el = 0; sl = 0
        for q in [x for x in range(1, 200) if gcd(x, N) == 1][:25]:
            a, b = distinct_lemma(N, q); tot += a; el += b
            sl += slot_lemma(N, q)
        print(f"N={N}: step-1 distinctness holds on {tot} k-values where middle rows safe (e=h-1 coincidence cases {el}, all killed by row 2q); step-2 slots: {sl} k-values with all top rows safe, all pigeonhole-collide")
    # N=6 explicit: W=(6,1,6+2q,6+4q) (no 2qi rows since h-2=0)
    for q in (1, 5, 7, 25, 35, 77):
        W, qq, a, res = check_table(6, [q])
        print("N=6 q", q, "W", W, "exit", f"{a}/12", "residues", res)
    # A00 N=8 examples
    for T in [(5, 13, 17, 19, 29, 31), (3, 9, 13, 27)]:
        q = lcml(T); W = build(8, q); a = exit_time(8, q)
        ok_exit = passes(8, W, a, 16)
        small = all(blocked(8, W, 8 * p) for p in T)
        print("N=8 T", T, "q", q, "W", tuple(W), "max<28^6", max(W) < 28 ** 6, "all 8p blocked", small, "exit", f"{a}/16", ok_exit,
              [a * v % 16 for v in W])
    W = [8, 1, 5, 6, 7, 11, 13]
    print("outside-coprime (8,1,5,6,7,11,13): 64 blocked", blocked(8, W, 64),
          "first pass", next((k, d) for d in range(2, 200) for k in range(1, d) if passes(8, W, k, d)),
          "9/19", passes(8, W, 9, 19))
