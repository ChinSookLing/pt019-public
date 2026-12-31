"""TF-N Fourier short-relation reduction (S88, Opus).  Lemma FSR(N, k), its constants, readout and tests.  v1.1

v1.1 (chair 14:44, Kimi first review): routing remark corrected - the pigeonhole clause is per pair and uses the folded,
deduplicated row count n'_ij, NOT N-2 (counterexample N=6, u=(1,99,101,199,201), pair d=100: n'=1, 5 < 100, a=50 is a
strict witness, the input is NOT forwarded; mode 'regress').  Notation r = s^2 (rational); --ilp checks the frozen solver.

Setting.  N >= 3 runners, speeds u_1 < ... < u_{N-1} (positive integers).  For a pair i < j put d = u_i + u_j; then
u_j = -u_i (mod d), so at t = a/d the pair has equal distance.  Fold: the rows are the classes
c_l = min(u_l mod d, d - u_l mod d) of the speeds l != j; dedupe equal classes -> n' <= N-2 distinct rows w.
Lemma FSR.  Let k >= 1 and a rational r >= sin^2(pi/N) with  (C(2k,k)/4^k)^(N-2) > r^k
            (r = 3/4 works for every N >= 3, giving the coarse condition (2k+1)^(-(N-2)) > (3/4)^k).
            If no row is 0 and no nonzero h in [-k, k]^(n') has h.w = 0 (mod d), then some a in [1, d-1] has
            N ||a u_l / d|| > 1 for every speed l (strict, hence also closed).
Readout.   Exact ILP in x = (a, k_1..k_{n'}):  1 <= a <= d-1,  d+1 <= N (a w_l - d k_l) <= (N-1) d - 1, solved by the S81
           exhaustive solver (tf5_ip2.ip_solve, frozen SHA-256 below); under FSR it never returns 'empty'.  Node bound
           (S81-SLICE): at most prod_{m=2}^{n'+1} (B(m) + 1),  B(m) = (2m+3)(m+1) m ceil(sqrt(2^(m-1))) + 1, independent of d.
Routing.   An input is handled here if SOME pair (i, j) passes the FSR test; it goes to the short-relation branch (Neon)
           iff EVERY pair fails, i.e. for every pair: a row is 0, or a nonzero h in [-k,k]^(n'_ij) has h.w = 0 (mod d_ij).
           Pigeonhole: if d_ij < (k+1)^(n'_ij) such an h exists (so that pair fails).  Since n'_ij <= N-2, a pair failed by
           pigeonhole has d_ij < (k+1)^(N-2), but d_ij < (k+1)^(N-2) alone does NOT make the pair fail.
python3 -I -S -B tfn_sr.py table NMAX
python3 -I -S -B tfn_sr.py test N COUNT SEED UMIN UMAX [--ilp SOLVER_DIR]
python3 -I -S -B tfn_sr.py regress [--ilp SOLVER_DIR]
"""
import sys
import os
import random
import hashlib
from fractions import Fraction as Fr
from math import comb, isqrt, gcd

PI_UP = Fr(355, 113)          # pi < 355/113
FROZEN_SOLVER = 'e280f402debd5fbc547481581c59cf2198a6cdf93beade130e7ab9f49da36c19'   # tf5_ip2.py (S81; same file as R4 v1.1)
SCAN_MAX = 50000              # tests: pairs with d <= SCAN_MAX are also checked by a full scan of a


def sin_up(x):
    """upper bound of sin x for 0 <= x: x - x^3/6 + x^5/120 (Taylor, valid for all x >= 0)"""
    return x - x ** 3 / 6 + x ** 5 / 120


def s_bound(N):
    """rational s >= sin(pi/N): sin increasing on [0, pi/2] and pi/N < 355/(113 N) <= pi/2 for N >= 3 ... use min with 1"""
    return min(Fr(1), sin_up(PI_UP / N))


def r_bound(N):
    """rational r = s_N^2 >= sin^2(pi/N)  (s_N itself is a rational upper bound of sin(pi/N); sin(pi/N) is irrational in general)"""
    return s_bound(N) ** 2


def k_crude(N):
    n = N - 2
    k = 1
    while not ((2 * k + 1) ** n * 3 ** k < 4 ** k):
        k += 1
    return k


def k_sharp(N):
    n = N - 2
    r = r_bound(N)
    k = 1
    while not (Fr(comb(2 * k, k), 4 ** k) ** n > r ** k):
        k += 1
    return k


def B(m):
    r = isqrt(2 ** (m - 1))
    if r * r < 2 ** (m - 1):
        r += 1
    return (2 * m + 3) * (m + 1) * m * r + 1


def node_bound(dim):
    p = 1
    for m in range(2, dim + 1):
        p *= B(m) + 1
    return p


def fold(u, i, j):
    d = u[i] + u[j]
    rows = sorted({min(x % d, d - x % d) for l, x in enumerate(u) if l != j})
    return d, rows


def has_relation(rows, d, k):
    """nonzero h in [-k,k]^len(rows) with h.rows = 0 (mod d)?  meet in the middle"""
    if any(r == 0 for r in rows):
        return True
    n = len(rows)
    h1, h2 = rows[:n // 2], rows[n // 2:]

    def sums(part):
        out = {}
        vals = [(0, True)]
        for r in part:
            vals = [((v + t * r) % d, z and t == 0) for v, z in vals for t in range(-k, k + 1)]
        for v, z in vals:
            out[v] = out.get(v, 0) | (1 if z else 2)       # bit 1: from h = 0, bit 2: from some h != 0
        return out
    A, Bm = sums(h1), sums(h2)
    for v, fa in A.items():
        fb = Bm.get((-v) % d)
        if fb is None:
            continue
        if (fa & 2) or (fb & 2):
            return True
    return False


def strict_witness(u, d, N):
    for a in range(1, d):
        if all(N * min(a * x % d, d - a * x % d) > d for x in u):
            return a
    return None


def ilp_readout(T, u, d, rows, N):
    n = len(rows)
    G, h = [], []
    G.append([-1] + [0] * n); h.append(-1)
    G.append([1] + [0] * n); h.append(d - 1)
    for l, w in enumerate(rows):
        e = [0] * n
        e[l] = N * d
        G.append([-N * w] + e); h.append(-(d + 1))
        e2 = [0] * n
        e2[l] = -N * d
        G.append([N * w] + e2); h.append((N - 1) * d - 1)
    T.NODES[0] = 0
    x = T.ip_solve(G, h)
    return (None if x is None else x[0]), T.NODES[0]


def load_solver(sdir):
    h = hashlib.sha256(open(os.path.join(sdir, 'tf5_ip2.py'), 'rb').read()).hexdigest()
    if h != FROZEN_SOLVER:
        raise SystemExit('frozen solver changed: tf5_ip2.py %s' % h)
    sys.path.insert(0, os.path.abspath(sdir))
    import tf5_ip2
    return tf5_ip2


REGRESS = [   # (label, N, speeds, expected routing)
    ('KIMI-d100', 6, (1, 99, 101, 199, 201), 'handled'),     # chair 14:44: d = 100 < (k+1)^(N-2) = 625 but n' = 1
    ('SMALL-forward', 6, (1, 2, 3, 4, 5), 'short'),          # every pair has a short relation
    ('SMALL7-forward', 7, (3, 7, 11, 20, 41, 52), 'short'),
]


def pair_report(u, N, k, T):
    out, any_ok = [], False
    for i in range(N - 1):
        for j in range(i + 1, N - 1):
            d, rows = fold(u, i, j)
            n1 = len(rows)
            pig = d < (k + 1) ** n1
            rel = has_relation(rows, d, k)
            if pig:
                assert rel, ('pigeonhole without relation', u, i, j)
            line = 'pair=%d,%d d=%d n1=%d rows=%s pigeon=%d small_vs_N-2=%d relation=%d' % (
                i, j, d, n1, ','.join(map(str, rows)), pig, d < (k + 1) ** (N - 2), rel)
            if not rel:
                any_ok = True
                wa = strict_witness(u, d, N)
                assert wa is not None, ('FSR VIOLATED', N, u, i, j)
                line += ' first_strict_a=%d' % wa
                if T is not None:
                    aa, nodes = ilp_readout(T, u, d, rows, N)
                    assert aa is not None and all(N * min(aa * x % d, d - aa * x % d) > d for x in u), ('ILP', u, i, j)
                    line += ' ilp_a=%d nodes=%d' % (aa, nodes)
            out.append(line)
    return out, any_ok


def main(a):
    if a[0] == 'table':
        print('N  n=N-2  k_crude(r=3/4)  k_sharp  r_N=s_N^2(upper)  A=(C(2k,k)/4^k)^n  r_N^k        box(2k+1)^n  pigeon_if_n1=n  ILP_dim  node_bound(S81)')
        for N in range(3, int(a[1]) + 1):
            n = N - 2
            ks = k_sharp(N)
            A = Fr(comb(2 * ks, ks), 4 ** ks) ** n
            print('%-2d %-6d %-15d %-8d %-17.6f %-18.6g %-12.6g %-12d %-15d %-8d %d' % (
                N, n, k_crude(N), ks, float(r_bound(N)), float(A), float(r_bound(N) ** ks),
                (2 * ks + 1) ** n, (ks + 1) ** n, n + 1, node_bound(n + 1)))
        return
    if a[0] == 'regress':
        T = load_solver(a[a.index('--ilp') + 1]) if '--ilp' in a else None
        for label, N, u, want in REGRESS:
            k = k_sharp(N)
            lines, ok = pair_report(list(u), N, k, T)
            route = 'handled' if ok else 'short'
            assert want is None or route == want, (label, route)
            print('REGRESS %s N=%d k=%d u=%s route=%s' % (label, N, k, ','.join(map(str, u)), route))
            for l in lines:
                print('  ' + l)
        print('REGRESS END cases=%d ok' % len(REGRESS))
        return
    if a[0] == 'test':
        N, count, seed, umin, umax = map(int, a[1:6])
        T = None
        if '--ilp' in a:
            T = load_solver(a[a.index('--ilp') + 1])
        k = k_sharp(N)
        rng = random.Random(seed)
        handled = short = pairs_ok = pairs_rel = pig = small_pass = 0
        maxnodes = 0
        for _ in range(count):
            u = sorted(rng.sample(range(umin, umax + 1), N - 1))
            g = 0
            for x in u:
                g = gcd(g, x)
            if g != 1:
                continue
            any_ok = False
            for i in range(N - 1):
                for j in range(i + 1, N - 1):
                    d, rows = fold(u, i, j)
                    rel = has_relation(rows, d, k)
                    if d < (k + 1) ** len(rows):
                        pig += 1
                        assert rel, ('pigeonhole without relation', u, i, j)
                    elif d < (k + 1) ** (N - 2) and not rel:
                        small_pass += 1                    # Kimi-type: d below the N-2 bound, yet the pair passes
                    if rel:
                        pairs_rel += 1
                        continue
                    pairs_ok += 1
                    any_ok = True
                    if d <= SCAN_MAX or T is None:
                        wa = strict_witness(u, d, N)        # independent of the ILP
                        assert wa is not None, ('FSR VIOLATED', N, u, i, j)
                    if T is not None:
                        aa, nodes = ilp_readout(T, u, d, rows, N)
                        assert aa is not None and all(N * min(aa * x % d, d - aa * x % d) > d for x in u), ('ILP', u, i, j)
                        maxnodes = max(maxnodes, nodes)
            handled += any_ok
            short += not any_ok
        print('FSRTEST N=%d k=%d seed=%d speeds in [%d,%d]: inputs %d ; handled (some pair passes) %d ; short-relation branch %d ; '
              'passing pairs %d (strict witness for all; full scan when d <= %d%s) ; pairs with a relation %d '
              '(pigeonhole d < (k+1)^n1: %d, all confirmed) ; passing pairs with d < (k+1)^(N-2): %d' % (
                  N, k, seed, umin, umax, handled + short, handled, short, pairs_ok, SCAN_MAX,
                  (', ILP readout ok, max nodes %d' % maxnodes) if T is not None else '', pairs_rel, pig, small_pass))
        return
    raise SystemExit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
