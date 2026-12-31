"""A03 Hesper independent exact library for KEY-22..26 checks (Fractions only)."""
from fractions import Fraction as F
from math import gcd, floor, ceil
from functools import reduce
import itertools

def fold(x):
    x = x - floor(x)
    return min(x, 1 - x)

def d3(W, T, N):
    """D3: every ||w T|| >= 1/N (equality allowed)."""
    return all(fold(w * T) >= F(1, N) for w in W)

def safe_components(W, thr):
    """Exact safe set {t in [0,1): ||w t|| >= thr for all w} as list of closed intervals (a,b), a<=b.
    Built by intersecting per-row unions."""
    comps = [(F(0), F(1))]
    for w in W:
        w = abs(w)
        # allowed for this row: t with frac(w t) in [thr, 1-thr]  -> t in [(k+thr)/w, (k+1-thr)/w]
        row = [(F(k) + thr) / w for k in range(w)]
        rows = [((F(k) + thr) / w, (F(k + 1) - thr) / w) for k in range(w)]
        new = []
        i = j = 0
        A = comps; B = rows
        while i < len(A) and j < len(B):
            lo = max(A[i][0], B[j][0]); hi = min(A[i][1], B[j][1])
            if lo <= hi:
                new.append((lo, hi))
            if A[i][1] < B[j][1]:
                i += 1
            else:
                j += 1
        comps = new
    return comps

def min_pass(W, N, dmax=400):
    for d in range(1, dmax + 1):
        for a in range(1, d):
            if gcd(a, d) == 1 and d3(W, F(a, d), N):
                return F(a, d)
    return None

def any_solution(W, N):
    """Exact: return a passing time (left endpoint of first component) or None."""
    W = [abs(w) for w in W if w != 0]
    if not W:
        return F(1, 2)
    g = reduce(gcd, W)
    Wp = [w // g for w in W]
    if sum(Wp) > 200000:
        t = min_pass(Wp, N, 300)
        return None if t is None else t / g
    comps = safe_components(Wp, F(1, N))
    comps = [c for c in comps if c[0] > 0 or c[1] > 0]
    for a, b in comps:
        if a > 0 and a < 1:
            return a / g
    return None
