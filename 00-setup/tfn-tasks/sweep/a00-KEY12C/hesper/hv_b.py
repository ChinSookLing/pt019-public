"""A03 (Hesper) own exact checks for KEY-12C §3 counting theorem, §3.3 prime bound, §4 guard.
No author module imported. Exact integers / Fractions."""
import sys, random, time
from fractions import Fraction as F
from math import gcd
from itertools import combinations_with_replacement

def fold_ok(n, vs, t):
    a, d = t.numerator, t.denominator
    if not (0 < a < d): return False
    for v in vs:
        r = (a * v) % d
        if n * min(r, d - r) < d: return False
    return True

def counts(W, p, kmax=None, N=None):
    """L_p, U_p, E_p from the paper text (§3). N=len(W)+1, g=p-2N. kmax: k range 3..kmax."""
    N = N or len(W) + 1; g = p - 2 * N
    assert 1 <= g <= N and g % 2 == 1
    L = sum(1 for a in range(1, (p - 1) // 2 + 1) if all((a * w) % p for w in W))
    Urows = [u for u in W if gcd(u, p) == 1]
    if kmax is None: kmax = p + 2
    E = 0
    for u in Urows:  # per row (repeats counted per row)
        hit = False
        for w in W:
            for k in range(3, kmax + 1):
                if (2 * w + k * u) % p == 0 and g * w + p * u > k * N * u:
                    hit = True; break
            if hit: break
        if hit: E += 1
    return L, len(Urows), E

def candidates(W, p, N=None):
    N = N or len(W) + 1; g = p - 2 * N
    for a in range(1, p):
        yield F(a, p)
        for u in W:
            if (a * u) % p == 2:
                yield F(a * N * u + g, p * N * u)

def menu_hit(W, p, N=None):
    N = N or len(W) + 1
    for t in candidates(W, p, N):
        if fold_ok(N, W, t): return t
    return None

def part_b(ncases=100000, seed=3):
    rng = random.Random(seed)
    tested = 0; fires = 0; fails = []; comp = 0; stats = {}
    while tested < ncases:
        N = rng.randint(4, 12); m = N - 1
        H = rng.choice([10 * N, 10 ** 6, 3 * N, 4 * N])
        W = [rng.randint(1, H) for _ in range(m)]
        for g in range(1, N + 1, 2):
            p = 2 * N + g
            L, U, E = counts(W, p)
            tested += 1
            if L > U + E:
                fires += 1
                if any(p % q == 0 for q in range(2, int(p ** 0.5) + 1)): comp += 1
                t = menu_hit(W, p)
                if t is None: fails.append((W, p, L, U, E))
                else:
                    kind = 'grid' if t.denominator == p or p % t.denominator == 0 else 'shift'
                    stats[kind] = stats.get(kind, 0) + 1
    return dict(pairs_tested=tested, count_fires=fires, composite_p_fires=comp, hit_kinds=stats,
                failures=fails[:10], nfail=len(fails))

def part_b_danger(pmax=41, seed=5):
    """danger_iff: k range 3..p+2 vs brute k range 3..10p+50, all N,g,u,w small."""
    mism = 0; tot = 0
    for N in range(2, 20):
        for g in range(1, N + 1, 2):
            p = 2 * N + g
            if p > pmax: continue
            for u in range(1, 4 * p):
                if gcd(u, p) != 1: continue
                for w in range(1, 4 * p):
                    a = any((2 * w + k * u) % p == 0 and g * w + p * u > k * N * u for k in range(3, p + 3))
                    b = any((2 * w + k * u) % p == 0 and g * w + p * u > k * N * u for k in range(3, 10 * p + 51))
                    tot += 1
                    if a != b: mism += 1
    return dict(triples=tot, mismatches=mism)

def primes_2N1(Nmax=30):
    def isp(x): return x > 1 and all(x % q for q in range(2, int(x ** .5) + 1))
    return [N for N in range(2, Nmax + 1) if isp(2 * N + 1)]

def part_c_barrier(Nmax=30):
    """all (u,w) with u,w<=4N-2, gcd(u,p)=1, which trigger the extra fee at g=1: expect only (1,3N)."""
    out = {}
    for N in primes_2N1(Nmax):
        p = 2 * N + 1; g = 1; bad = []
        for u in range(1, 4 * N - 1):
            if gcd(u, p) != 1: continue
            for w in range(1, 4 * N - 1):
                if any((2 * w + k * u) % p == 0 and g * w + p * u > k * N * u for k in range(3, p + 3)):
                    bad.append((u, w))
        out[N] = bad
    ok = all(v == [(1, 3 * N)] for N, v in out.items())
    return dict(Ns=list(out), only_1_3N=ok, detail={N: v for N, v in out.items() if v != [(1, 3 * N)]})

def part_c_sample(nsample=20000, seed=7):
    rng = random.Random(seed)
    Ns = [N for N in primes_2N1(30) if N >= 3]
    fails = []; fires = 0; done = 0; Lfull = 0
    while done < nsample:
        N = rng.choice(Ns); p = 2 * N + 1
        m = rng.randint(1, N - 1)
        W = [rng.randint(1, 4 * N - 2) for _ in range(m)]
        if p in W: continue
        if 1 in W and 3 * N in W: continue
        done += 1
        L, U, E = counts(W, p, N=N)
        if E == 0 and L == N: Lfull += 1
        if L > U + E: fires += 1
        if menu_hit(W, p, N) is None: fails.append(W)
    return dict(samples=done, count_fires=fires, E0_and_L_eq_N=Lfull, menu_failures=fails[:10], nfail=len(fails))

def part_c_twice():
    res = {}
    for N in (3, 5, 6):
        p = 2 * N + 1; n = 0; bad = []
        for m in range(1, N):
            for W in combinations_with_replacement(range(1, 2 * N + 1), m):
                n += 1
                if menu_hit(list(W), p, N) is None: bad.append(W)
        res[N] = (n, bad[:5], len(bad))
    return res

def part_d():
    W = [4, 11, 13, 17, 30]; N = 6
    Ls = {p: counts(W, p) for p in (13, 15, 17)}
    menu = {p: menu_hit(W, p) for p in (13, 15, 17)}
    small = [F(a, d) for d in range(2, 19) for a in range(1, d) if gcd(a, d) == 1 and fold_ok(N, W, F(a, d))]
    t21 = fold_ok(N, W, F(1, 21)); t24 = fold_ok(N, W, F(1, 24))
    folds21 = [min(w % 21, 21 - w % 21) for w in W]
    # least denominator overall
    least = next(F(a, d) for d in range(2, 200) for a in range(1, d) if fold_ok(N, W, F(a, d)))
    prim = gcd(*W) == 1
    return dict(counts_LUE=Ls, menu=menu, passing_den_le_18=small, pass_1_21=t21, pass_1_24=t24,
                folds21=folds21, least=str(least), primitive=prim)

if __name__ == '__main__':
    t0 = time.time()
    part = sys.argv[1]
    r = dict(b=part_b, danger=part_b_danger, barrier=part_c_barrier, csample=part_c_sample,
             twice=part_c_twice, d=part_d)[part]()
    print(part, r)
    print('elapsed %.1f s' % (time.time() - t0))
