"""PT019-R29-CT (A02 Opus) TEST: residual after two Direct rules on the Kimi core.
  F_cN  (R10 sec. 2.1 entry): no speed divisible by N  ->  t = 1/N passes D3 (equality allowed).
  F_H   (R11, L=N, B=10, p large): hits iff delta(V) > theta_N (Q272 Thm 1 + sec. 2.4).
Residual = core inputs with (N | some v) and delta(V) <= theta_N.  Exact Fractions for delta; theta compared in float
with the margin printed.  python3 -I r29.py  (deterministic)"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from fractions import Fraction as F
from math import asin, pi, gcd
from itertools import combinations
from h272 import delta, core

def accept(V, N, a, D):                        # D3 integer acceptance
    return 0 < a < D and all(N * min((a * v) % D, D - (a * v) % D) >= D for v in V)

for (n, M) in ((3, 40), (4, 30), (5, 22), (6, 16), (7, 14)):
    N = n + 1; th = asin(10 ** 0.5 / N) / pi
    tot = hit_cN = hit_H_only = 0; resid = []; mind = None
    for V in combinations(range(1, M + 1), n):
        V = list(V)
        if not core(V): continue
        tot += 1
        if all(v % N for v in V):
            assert accept(V, N, 1, N); hit_cN += 1; continue
        d, x = delta(V)
        if float(d) > th:
            hit_H_only += 1
            if mind is None or d < mind[0]: mind = (d, tuple(V))
        else:
            resid.append((tuple(V), str(d)))
    print('N=%d speeds<=%d core=%d | F_cN hits=%d | remaining with N|v: delta>theta (F_H) %d, residual delta<=theta %d %s'
          % (N, M, tot, hit_cN, hit_H_only, len(resid), resid[:10]))
    if mind: print('    smallest delta among F_H-only inputs: %s = %.5f/N at %s (theta_N*N = %.5f)' % (mind[0], float(mind[0]) * N, mind[1], th * N))
