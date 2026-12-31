"""PT019-Q172 (Opus, A02) umn_v2.py = frozen umn.py (e1e0daeb...) with ONE function changed: construct() orders the row
directions by an exact integer key instead of math.atan2 on floats (PT019-Q171-A00 sec 2; Q165-A02 sec 3.6 FP-ORDER).
 (U1) half-plane normal form (unchanged rule, as chain6_v9 L299): a = l if b > 0 or (b == 0 and a > 0) else -l; the
      representative is now a tuple, so ties compare tuple with tuple (frozen: a list row could meet a tuple in a tie).
 (U2) key (0, 0) if b == 0 else (1, F(-a, b)): exact angle order on [0, pi), the same key as chain6_v9 L299; no int -> float
      conversion anywhere on the ordering path (frozen L14: OverflowError for |entry| >= 2^1024, ties/misorder above 2^53).
 (U3) tie rule: rows on one line (multiples of each other) get equal keys and are ordered by the normalised tuple
      (lexicographic); the first of the group is that line's representative.  Any positive multiple is legal (Q172-A02 sec 1.3).
lrc_time, run and the command line are unchanged.
--- frozen umn.py docstring follows ---
TEST of Theorem UMN (UM(N) <= LRC(N-1)) on random and boxed row sets.
Construction: sort row directions by angle in [0, pi); take the two smallest consecutive lines, representatives a, b with
those angles; m = a + b; w = primitive integer normal of m; v_k = l_k . w (all nonzero, |v_a| = |v_b|).
Then find t = c/D with (N-1)*min(c v mod D, D - c v mod D) >= D for every v (closed 1/(N-1); exists by LRC(N-1)),
by exhaustive search over D = 1, 2, ... (TEST stand-in for the signed selector), and check STRICT N*min(...) > D for all rows.
usage: umn.py N COUNT ENTRYMAX SEED"""
import sys, random, math
from fractions import Fraction as F
def det(a, b): return a[0] * b[1] - a[1] * b[0]
def construct(S):
    reps = []
    for l in S:
        a = (l[0], l[1]) if (l[1] > 0 or (l[1] == 0 and l[0] > 0)) else (-l[0], -l[1])   # Q172 (U1): tuple normal form
        reps.append(((0, F(0)) if a[1] == 0 else (1, F(-a[0], a[1])), a))   # Q172 (U2): exact key; was math.atan2(a[1], a[0])
    # distinct lines, exact comparison by cross product (Q172 U3: equal keys = same line; tuple order picks the representative)
    lines = []
    for ang, a in sorted(reps):
        if not lines or det(lines[-1], a) != 0:
            lines.append(a)
    assert len(lines) >= 2
    a, b = lines[0], lines[1]
    m = (a[0] + b[0], a[1] + b[1])
    assert all(det(m, l) != 0 for l in S), 'consecutive-lines lemma violated'
    g = math.gcd(abs(m[0]), abs(m[1])); w = (-m[1] // g, m[0] // g)
    v = [l[0] * w[0] + l[1] * w[1] for l in S]
    assert all(x != 0 for x in v)
    return w, v
def lrc_time(vals, n):
    vals = sorted(set(abs(x) for x in vals))
    D = 1
    while True:
        D += 1
        for c in range(1, D):
            if all(n * min(c * x % D, D - c * x % D) >= D for x in vals):
                return c, D
def run(N, count, E, seed):
    rng = random.Random(seed); done = 0; maxD = 0; distinct_hist = {}
    while done < count:
        S = []
        while len(S) < N - 1:
            l = (rng.randint(-E, E), rng.randint(-E, E))
            if l == (0, 0) or any(l == s or l == (-s[0], -s[1]) for s in S): continue
            S.append(l)
        if all(det(S[0], s) == 0 for s in S[1:]): continue
        w, v = construct(S)
        k = len(set(abs(x) for x in v)); distinct_hist[k] = distinct_hist.get(k, 0) + 1
        c, D = lrc_time(v, N - 1)
        assert all(N * min(c * x % D, D - c * x % D) > D for x in v), ('not strict', S)
        maxD = max(maxD, D); done += 1
    print('UMN N=%d rows=%d random sets=%d entries<=%d: construction valid, strict point t*w found for all; '
          'distinct |v| counts=%s; max D=%d' % (N, N - 1, count, E, dict(sorted(distinct_hist.items())), maxD))
if __name__ == '__main__':
    run(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
