"""PT-019 AB3 Hesper exact helpers (Fraction only)."""
from fractions import Fraction as F
from math import gcd, lcm, floor, ceil

def d(x):
    x = F(x); f = x - floor(x)
    return min(f, 1 - f)

def height(V, t):
    return min(d(v * t) for v in V)

def meet(A, B):
    out = []
    for a, b in A:
        for c, e in B:
            l, r = max(a, c), min(b, e)
            if l <= r:
                out.append((l, r))
    return sorted(out)

def safe(V, c):
    """closed safe set {t in [0,1]: d(v t) >= c for all v} as sorted closed intervals."""
    I = [(F(0), F(1))]
    for v in V:
        v = abs(v)
        I = meet(I, [((k + c) / v, (k + 1 - c) / v) for k in range(v)])
    # merge touching
    out = []
    for l, r in I:
        if out and l <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], r))
        else:
            out.append((l, r))
    return out

def h_exact(V):
    """max_t min d(v t): optimum is at t=m/s with s a sum/difference of two speeds."""
    best = F(0); bt = None
    cands = set()
    for i in range(len(V)):
        for j in range(i, len(V)):
            for s in {V[i] + V[j], abs(V[i] - V[j])}:
                if s:
                    for m in range(1, s):
                        cands.add(F(m, s))
    for t in cands:
        m = height(V, t)
        if m > best:
            best, bt = m, t
    return best, bt

B3 = 8 * lcm(*range(1, 37))
OFF = (13861, 27720, 34651, 297991, 699931, 900901, 1143451, 1344421, 1586971)
M3 = 36 * B3 + 235621
THIRD = (B3,) + tuple(12 * B3 + e for e in OFF) + (M3,)
V8 = (2, 6, 7, 9, 12, 16, 20)
