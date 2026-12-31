"""PT-019 A00, F-v0.1. Inputs are nonzero Python ints. No floating point.
Use attempt(V) for an audited outcome, F(V) for the literal total candidate.
A MISS is a disproof of this candidate only. No universal success claim.
"""
from fractions import Fraction as Q
from math import gcd

VERSION = "F-v0.1"


def accept(N, V, a, D):
    if not 0 < a < D:
        return False
    for x in V:
        r = (a * x) % D
        if N * min(r, D - r) < D:
            return False
    return True


def valid(n, U, t):
    return accept(n, U, t.numerator, t.denominator)


def ceil(x):
    return -((-x.numerator) // x.denominator)


def floor(x):
    return x.numerator // x.denominator


def folded(x):
    r = x % 1
    return min(r, 1 - r)


def reserve(U, n):
    theta = Q(1, n)
    ell = [Q(0)] * len(U)
    for i in range(len(U) - 1, 0, -1):
        ell[i - 1] = 2 * theta / U[i] + 2 * ell[i]
    if any(u * e > 1 - 2 * theta for u, e in zip(U, ell)):
        return None
    x = theta / U[0]
    for v, e in zip(U[1:], ell[1:]):
        k = ceil(v * (x + e) - (1 - theta))
        x = max(x, (k + theta) / v)
    return x


def next_time(v, t, theta):
    """First unwrapped y >= t with d(v*y) >= theta."""
    z = v * t
    k = ceil(z - (1 - theta))
    return max(t, (k + theta) / v)


def nearest(c, s, theta):
    z = c * s
    if folded(z) >= theta:
        return s
    k = floor(z + Q(1, 2))
    return (k + (theta if z >= k else -theta)) / c


def seeds(n, s):
    # Keep repetitions. Selection order is part of the version.
    for b in ((Q(0),) if s is None else (Q(0), s, -s)):
        for q in range(1, n + 1):
            for j in range(q):
                yield (b + Q(j, q)) % 1


def cells(U, n, s, emit=None):
    """D. Sorted U of length n-1 >= 2. Optional offline diagnostic trace."""
    theta = Q(1, n)
    d = len(U)
    nodes = trials = 0
    for seed_id, z in enumerate(seeds(n, s)):
        y = z
        for step in range(d + 1):
            nodes += 1
            intervals = []
            for v in U:
                k = floor(v * y)
                intervals.append(((k + theta) / v, (k + 1 - theta) / v))
            for i in range(d - 1, -1, -1):
                c = U[i]
                trials += 1
                left = max(a for h, (a, b) in enumerate(intervals) if h != i)
                right = min(b for h, (a, b) in enumerate(intervals) if h != i)
                t = None if left > right else next_time(c, left, theta)
                status = "EMPTY" if t is None else ("BLOCK" if t > right else "OK")
                if emit is not None:
                    emit((n, seed_id, z, step, y, c, left, right, t, status))
                if status == "OK":
                    return t % 1, nodes, trials, (seed_id, z, step, c, left, right, t)
            if step < d:
                y = max(next_time(v, y, theta) for v in U)
    return None, nodes, trials, ()


def level(U, s, emit=None):
    d = len(U)
    n = d + 1
    a = reserve(U, n)
    if a is not None:
        return a, "A", 0, 0, ()
    for q in range(2, n + 1):
        if all(v % q != 0 for v in U):
            return Q(1, q), "B", 0, 0, (q,)
    if s is not None:
        t = nearest(U[-1], s, Q(1, n))
        if valid(n, U, t):
            kind = "C-fast" if U[-1] >= d * U[-2] else "C-check"
            return t, kind, 0, 0, (s,)
    t, nodes, trials, why = cells(U, n, s, emit)
    return t, ("D" if t is not None else "MISS"), nodes, trials, why


def _run(V, emit):
    if not V or any(type(v) is not int or v == 0 for v in V):
        raise ValueError("Expected N-1 >= 1 nonzero integers")
    W = []
    for v in sorted(abs(v) for v in V):
        if not W or v != W[-1]:
            W.append(v)
    raw = None
    path = []
    g = 0
    for d, w in enumerate(W, 1):
        g = gcd(g, w)
        U = tuple(x // g for x in W[:d])
        s = None if raw is None else g * raw
        ans, branch, nodes, trials, why = level(U, s, emit)
        raw = None if ans is None else ans / g
        if raw is not None and not valid(d + 1, W[:d], raw):
            raise ArithmeticError("Implementation violated a local invariant")
        path.append((d + 1, g, branch, raw, nodes, trials, why))
    if raw is None:
        return None, path
    if not valid(len(V) + 1, V, raw):
        raise ArithmeticError("Final D3 mismatch")
    return (raw.numerator, raw.denominator), path


def attempt(V):
    """Returns ((a,D) or None, trace). Trace records one row per prefix."""
    return _run(tuple(V), None)


def diagnostic(V, emit):
    """Separate trace for an auditor. emit is never called by F or attempt."""
    return _run(tuple(V), emit)


def F(V):
    """Total candidate. The pair (1,2) on final MISS fails D3 in that case."""
    pair, _ = attempt(V)
    return (1, 2) if pair is None else pair
