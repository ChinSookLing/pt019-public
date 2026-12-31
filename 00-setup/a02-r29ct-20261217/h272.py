"""PT019-Q272-A02 (Opus) TEST: R11 weight H, exact loneliness gap delta(V), Kimi core filter.
Integer Laurent polynomials for H; exact Fractions for delta(V); float grid only for the sign scan of H (TEST).
python3 -I h272.py   (deterministic, standard library only)"""
from fractions import Fraction as F
from math import gcd, floor, sin, cos, pi, asin
from functools import reduce
from itertools import combinations

def dist(y): y = y - floor(y); return min(y, 1 - y)

def delta(V):                                  # exact max_x min_i ||u_i x||  (breakpoints: crossings and single peaks)
    cand = set()
    for i, u in enumerate(V):
        for k in range(2 * u): cand.add(F(2 * k + 1, 2 * u))
        for v in V[i + 1:]:
            for m in (u + v, abs(u - v)):
                if m:
                    for k in range(m + 1): cand.add(F(k, m))
    best = F(0); arg = None
    for x in cand:
        d = min(dist(u * x) for u in V)
        if d > best: best, arg = d, x
    return best, arg

def lmul(a, b):                                # Laurent polys as dict exp -> int
    r = {}
    for i, x in a.items():
        for j, y in b.items(): r[i + j] = r.get(i + j, 0) + x * y
    return r
def ladd(a, b, s=1):
    r = dict(a)
    for k, v in b.items(): r[k] = r.get(k, 0) + s * v
    return {k: v for k, v in r.items() if v}

def Dp(p, L, B):                               # D_p as polynomial in X (dict power -> int)
    D0, D1 = {0: 2}, {0: L, 1: -L}
    if p == 0: return D0
    for _ in range(p - 1):
        D0, D1 = D1, ladd(lmul({0: L, 1: -L}, D1), lmul({1: B}, D0))
    return D1

def H_coeffs(V, p, L, B):
    D = Dp(p, L, B)
    sq = []                                    # |D_p(z^u)|^2 as Laurent poly in z
    for u in V:
        Du = {k * u: c for k, c in D.items()}; Dc = {-k * u: c for k, c in D.items()}
        sq.append(lmul(Du, Dc))
    Pa = {0: 1}
    for s in sq: Pa = lmul(Pa, s)
    c = 4 * B ** p; Hs = Pa
    for i in range(len(V)):
        Q = {0: 1}
        for j, s in enumerate(sq):
            if j != i: Q = lmul(Q, s)
        Hs = ladd(Hs, Q, -c)
    return Hs

def H_eval(Hs, x): return sum(c * cos(2 * pi * k * x) for k, c in Hs.items())
def margin(V, p, L, B, x):                     # 1 - sum_i T_p(xi_i)^-2 ; H(x) > 0  <=>  margin > 0  (stable product form)
    tot = 0.0
    for u in V:
        xi = L * sin(pi * u * x) / B ** 0.5
        T0, T1 = 1.0, xi
        for _ in range(p - 1): T0, T1 = T1, 2 * xi * T1 - T0
        if T1 == 0: return float('-inf')
        tot += 1 / (T1 * T1)
    return 1 - tot

def core(V):                                   # Kimi Q268 core: primitive, deletion-coprime, second/max < N-1
    N = len(V) + 1
    if reduce(gcd, V) != 1: return False
    for i in range(len(V)):
        R = V[:i] + V[i + 1:]
        if reduce(gcd, R) != 1: return False
    s = sorted(V)
    return s[-1] < (N - 1) * s[-2]

if __name__ == '__main__':
    print('== 1  closed form check: |D_p(e(y))|^2 = 4 B^p T_p(L sin(pi y)/sqrt B)^2  (float, TEST)')
    for (p, L, B) in ((1, 4, 10), (3, 5, 10), (4, 7, 10)):
        D = Dp(p, L, B); err = 0.0
        for t in range(1, 50):
            y = t / 97; z = complex(cos(2 * pi * y), sin(2 * pi * y))
            val = sum(c * z ** k for k, c in D.items())
            xi = L * sin(pi * y) / B ** 0.5
            T0, T1 = 1.0, xi
            for _ in range(p - 1): T0, T1 = T1, 2 * xi * T1 - T0
            Tp = T1 if p >= 1 else 1.0
            err = max(err, abs(abs(val) ** 2 - 4 * B ** p * Tp ** 2) / (1 + abs(val) ** 2))
        print('  p=%d L=%d B=%d max rel err %.1e' % (p, L, B, err))
    print('== 2  inputs: exact delta(V), theta_N = arcsin(sqrt(10)/N)/pi, H_0 sign (exact integer) and whether H > 0 somewhere on a 20011-point grid via the product form (p = 1..6, L = N, B = 10; TEST)')
    tests = [(1, 2, 3), (1, 2, 4), (1, 3, 5), (2, 3, 5), (1, 2, 3, 4), (1, 3, 4, 7), (1, 2, 3, 5), (1, 3, 5, 7), (2, 3, 4, 5), (1, 2, 3, 4, 5)]
    for V in tests:
        N = len(V) + 1; d, x = delta(list(V)); th = asin(10 ** 0.5 / N) / pi
        row = []
        for p in range(1, 7):
            Hs = H_coeffs(list(V), p, N, 10)
            gmax = max(margin(list(V), p, N, 10, k / 20011) for k in range(20011))
            row.append('p%d:H0=%s,H>0:%s' % (p, 'pos' if Hs.get(0, 0) > 0 else 'nonpos', 'yes' if gmax > 0 else 'no'))
        print('  V=%s N=%d core=%s delta=%s (at x=%s, %.5f*N) theta_N*N=%.5f | %s' % (V, N, core(list(V)), d, x, float(d) * N, th * N, ' '.join(row)))
    print('== 3  tight inputs (delta(V) = 1/N exactly) inside the Kimi core, distinct speeds')
    for (n, M) in ((3, 30), (4, 24), (5, 18), (6, 14)):
        N = n + 1; hits = []; tot = 0
        for V in combinations(range(1, M + 1), n):
            V = list(V)
            if not core(V): continue
            tot += 1
            d, _ = delta(V)
            if d == F(1, N): hits.append(tuple(V))
        print('  N=%d speeds<=%d core inputs=%d tight=%d : %s' % (N, M, tot, len(hits), hits))
    print('== 4  blind band: core inputs with 1/N < delta(V) <= theta_N (strictly solvable, yet H <= 0 for every p) ; '
          'theta test exact: sin(pi*delta)^2 <= 10/N^2 checked by interval-free comparison of floats with margin report')
    for (n, M) in ((3, 30), (4, 24), (5, 18), (6, 14)):
        N = n + 1; band = []; tot = 0
        th = asin(10 ** 0.5 / N) / pi
        for V in combinations(range(1, M + 1), n):
            V = list(V)
            if not core(V): continue
            tot += 1
            d, _ = delta(V)
            if F(1, N) < d and float(d) <= th: band.append((tuple(V), str(d), round(float(d) * N, 5)))
        print('  N=%d speeds<=%d core inputs=%d blind-band=%d (theta_N*N=%.5f): %s' % (N, M, tot, len(band), th * N, band[:12]))
