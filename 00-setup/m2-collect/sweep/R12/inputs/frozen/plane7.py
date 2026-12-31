"""PT019-Q129-A02 (Opus, A02): plane7 v3 -- R7 exact plane readout for the N = 7 rank-2 path; family stage sped up.
v3 = v2 (PT019-Q117-A02-v2, sha a6fd6d2d...4bcb) with ONE change: polygons() skips the candidates that v2 proves empty and the
clips that v2 performs as identities.  Interface, per-x stage, domain checks and every output are byte-for-byte those of v2
(same polygon table: labels, vertex lists, order; hence the same (a, D) / None / R7DomainError for every input).
Signed (limited domain) by PT019-Q123-A00 sec. 1: R7-EX PROOF; R7-COST PROOF with the comparison count 31*N6 + 33 (per-x, unchanged).
The new family-stage count below is Opus's claim in Q129 (status TEST until A00 rules).

INTERFACE (for the CL7 binding; unchanged)
    r7_read(A, x, u=None) -> (a, D)   0 < a < D, 7*min(a*u_k mod D, D - a*u_k mod D) >= D for all six k
                          -> None     u = A x has NO closed 1/7-safe time (R7-EX); caller must fail closed (no scan, no C45)
                          raises R7DomainError if (A, x[, u]) is outside the signed domain (never mixed up with None)

TWO STAGES (Q123-A00: the per-x bit-cost claim holds only after the family-level stage)
    1. family stage  family_prep(A)            depends on A only; builds the labelled polygons of the closed safe set;
                                                cached in _CACHE keyed by A.  v3 cost (Q129 sec. 3): per layer i one pass over
                                                the N_{i-1} polygons (<= 14 f-evaluations, <= 26 comparisons, one ceil and one
                                                floor each), then exactly N_i candidates, each <= 2 clips;  so
                                                candidates = sum_{i=1..6} N_i <= sum_i (2 S_i^2 + 4 S_i + 4) <= 12 S^2 + 24 S + 24,
                                                clips <= 2 * candidates  (v2: T = sum_i N_{i-1} c_i <= (2S^3 + 6S^2 + 12S)/3).
    2. per-x stage   read_prepared(table, x)    unchanged: one pass over the cached polygons (<= 16 h-evaluations and <= 31
                                                comparisons per polygon, <= 33 more at the hit) + one extended Euclid.

SIGNED DOMAIN (Q123-A00 sec. 1, Q121-A04 sec. 1.2): N = 7 rank-2 path, threshold 1/7, A a 6x2 integer matrix with six nonzero
rows and rank 2 (so neither column is zero), x = (s, p) primitive, u = A x with all components nonzero.  Exact arithmetic only.
Mathematics: PT019-Q117-A02-v2 sec. 2-4; Lemmas W and I: PT019-Q129-A02 sec. 2."""
from fractions import Fraction as F
from math import gcd, ceil, floor

TAU = F(1, 7)
_CACHE = {}


class R7DomainError(ValueError):
    """input outside the signed R7 domain (reported separately from a mathematical None)"""


def egcd(a, b):
    """iterative extended Euclid (same body as poly45 v2): returns (g, alpha, beta), g = gcd >= 0, alpha*a + beta*b = g"""
    p, q, r, s = 1, 0, 0, 1
    while b:
        d, rem = divmod(a, b); a, b, p, q, r, s = b, rem, r, s, p - d * r, q - d * s
    return (a, p, q) if a >= 0 else (-a, -p, -q)


def clip(poly, A, B, C):
    """Sutherland-Hodgman, keep A*t1 + B*t2 + C >= 0 (closed), exact; consecutive / wrap-around duplicates removed."""
    if not poly:
        return []
    out = []; f = [A * x + B * y + C for x, y in poly]
    for i in range(len(poly)):
        S, E, fs, fe = poly[i - 1], poly[i], f[i - 1], f[i]
        if fe >= 0:
            if fs < 0:
                c = fs / (fs - fe); out.append((S[0] + c * (E[0] - S[0]), S[1] + c * (E[1] - S[1])))
            out.append(E)
        elif fs >= 0:
            c = fs / (fs - fe); out.append((S[0] + c * (E[0] - S[0]), S[1] + c * (E[1] - S[1])))
    ded = []
    for P in out:
        if not ded or ded[-1] != P:
            ded.append(P)
    while len(ded) > 1 and ded[0] == ded[-1]:
        ded.pop()
    return ded


def check_family(A):
    """domain check for the family matrix: 6 integer rows, all nonzero, rank 2 (hence both columns nonzero)"""
    if len(A) != 6 or any(len(r) != 2 or not all(isinstance(v, int) for v in r) for r in A):
        raise R7DomainError('A must be six integer rows (a_k, b_k)')
    if any(a == 0 and b == 0 for a, b in A):
        raise R7DomainError('zero row in A')
    if all(A[i][0] * A[j][1] - A[i][1] * A[j][0] == 0 for i in range(6) for j in range(i + 1, 6)):
        raise R7DomainError('rank A < 2')
    # rank 2 => column 0 and column 1 are both nonzero (a zero column forces rank <= 1); asserted for the Lambda7 bound
    assert any(a for a, b in A) and any(b for a, b in A)


def polygons(rows, tau=TAU):
    """labelled convex polygons covering the closed safe set {theta in [0,1]^2 : ||a t1 + b t2|| >= tau for every row};
    row (a, b) has exactly |a| + |b| labels k = lo..hi (Lemma LB(tau)).

    v3 (Q129): same polygons, same labels, same vertex lists, same order as v2 -- only the work changes.
      (W) label window: with f = a t1 + b t2 evaluated once on the vertices of P (fmin, fmax), the v2 pair of clips for label k
          is nonempty  <=>  k + tau <= fmax  and  fmin <= k + 1 - tau  (P convex; Lemma W, Q129 sec. 2), i.e.
          k in [ceil(fmin - 1 + tau), floor(fmax - tau)].  Labels outside the window are exactly the v2 empty candidates: skipped.
      (I) identity skip: if fmin >= k + tau the first clip returns P unchanged; if fmax <= k + 1 - tau the second clip returns
          its input unchanged (v2 clip on a deduplicated list with all f >= 0 is the identity, Lemma I): skipped.
    Every examined candidate therefore yields exactly one output polygon: candidates = sum_i N_i, clips <= 2 sum_i N_i."""
    res = [((), [(F(0), F(0)), (F(1), F(0)), (F(1), F(1)), (F(0), F(1))])]
    one_m = 1 - tau
    for a, b in rows:
        vals = [0, a, a + b, b]; lo, hi = min(vals), max(vals) - 1
        Fa, Fb, Fma, Fmb = F(a), F(b), F(-a), F(-b)
        nxt = []; app = nxt.append
        for lab, P in res:
            fs = [a * x + b * y for x, y in P]; fmin = min(fs); fmax = max(fs)
            k0 = max(lo, ceil(fmin - one_m)); k1 = min(hi, floor(fmax - tau))
            for k in range(k0, k1 + 1):
                Q = P if fmin >= k + tau else clip(P, Fa, Fb, -(k + tau))
                if fmax > k + one_m:
                    Q = clip(Q, Fma, Fmb, k + one_m)
                assert Q, 'Lemma W violated'                      # never fires: window labels are exactly the nonempty ones
                app((lab + (k,), Q))
        res = nxt
    return res


def family_prep(A):
    """FAMILY STAGE (depends on A only; cached)."""
    key = tuple(tuple(r) for r in A)
    if key not in _CACHE:
        check_family(A)
        _CACHE[key] = polygons(key)
    return _CACHE[key]


def read_prepared(table, x):
    """PER-x STAGE: first polygon (label order) whose h-range [m, M] contains an integer; h(theta) = s*t2 - p*t1.
    Returns the Fraction t = a/D, or None."""
    s, p = x
    g, al, be = egcd(s, p)
    for lab, P in table:
        hs = [s * th[1] - p * th[0] for th in P]
        m = min(hs); M = max(hs); j = ceil(m)
        if j <= M:
            Xm = P[hs.index(m)]; Xp = P[hs.index(M)]
            if m < M:
                c = (j - m) / (M - m); th = (Xm[0] + c * (Xp[0] - Xm[0]), Xm[1] + c * (Xp[1] - Xm[1]))
            else:
                th = Xm
            return (al * th[0] + be * th[1]) % 1
    return None


def r7_read(A, x, u=None):
    """CL7 interface.  (a, D) on success, None if u = A x has no closed 1/7-safe time, R7DomainError outside the domain."""
    table = family_prep(A)
    if len(x) != 2 or not all(isinstance(v, int) for v in x) or gcd(x[0], x[1]) != 1:
        raise R7DomainError('x must be a primitive integer pair')
    uu = [a * x[0] + b * x[1] for a, b in A]
    if any(v == 0 for v in uu):
        raise R7DomainError('u = A x has a zero component')
    if u is not None and list(u) != uu:
        raise R7DomainError('u != A x (binding mismatch)')
    t = read_prepared(table, x)
    if t is None:
        return None
    a, D = t.numerator, t.denominator
    assert 0 < a < D and all(7 * min(a * v % D, D - a * v % D) >= D for v in uu), 'R7-EX violated'   # never fires (R7-EX)
    return a, D


# ---------------- instrumented copy of the per-x stage (TEST of the comparison count; same output as read_prepared) ----------
def read_counted(table, x):
    """same decisions as read_prepared, counting comparisons exactly as the signed count: per polygon min and max over n vertices
    (n - 1 each) and the test j <= M (1); at the hit, the two list.index searches (position + 1 each) and m < M (1)."""
    s, p = x; g, al, be = egcd(s, p); comps = 0
    for lab, P in table:
        hs = [s * th[1] - p * th[0] for th in P]; n = len(hs)
        m = min(hs); M = max(hs); comps += 2 * (n - 1); j = ceil(m); comps += 1
        if j <= M:
            im = hs.index(m); iM = hs.index(M); comps += (im + 1) + (iM + 1) + 1
            Xm = P[im]; Xp = P[iM]
            if m < M:
                c = (j - m) / (M - m); th = (Xm[0] + c * (Xp[0] - Xm[0]), Xm[1] + c * (Xp[1] - Xm[1]))
            else:
                th = Xm
            return (al * th[0] + be * th[1]) % 1, comps
    return None, comps
