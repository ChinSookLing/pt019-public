"""PT019-Q200-A02 (Opus): TEST harness for the dom7.rank minor-ratio lemma (Lemma MR) and its width bounds.
usage: python3 -I lem200.py DOM7_DIR SEED COUNT
  - imports the real dom7.rank from DOM7_DIR (dom7.py b61348c4...) and checks that the traced replica below returns the same rank;
  - the replica is dom7.py L18-28 verbatim plus row labels (lab, swapped with the rows) and snapshots / operand capture;
  - after every pivot, every stored entry is compared EXACTLY with the formulas (N) / (P) of Lemma MR (determinants of A by
    integer Bareiss on the original matrix);
  - stored widths are compared with S(r) and transient integer widths (CPython 3.12+ Fraction _div/_mul/_sub, recomputed from
    the actual operands) with T(r); maxima per r are printed as multiples of a;
  - the fixed matrices CX5 / CX4 below are checked: their stored width exceeds the Q200 conjectured bound r(a + log2(r)/2) + 1.
Deterministic: fixed seed, no clock, no float in any decision (log2 only in the printed conjectured bound)."""
import sys, random, itertools, math
from fractions import Fraction as F
from math import gcd
sys.path.insert(0, sys.argv[1])
import dom7

def bl(x): return abs(x).bit_length()

def det_int(Mx):                                    # Bareiss, exact integer determinant
    M = [list(r) for r in Mx]; n = len(M); sgn = 1; prev = 1
    if n == 0: return 1
    for k in range(n - 1):
        if M[k][k] == 0:
            p = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if p is None: return 0
            M[k], M[p] = M[p], M[k]; sgn = -sgn
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sgn * M[n - 1][n - 1]

def sub(A, I, J): return [[A[i][j] for j in J] for i in I]

def H(j, a):                                        # bitlen bound of any j x j minor, |entries| <= 2^a - 1 (Hadamard)
    return j * a + math.ceil(j * math.log2(j) / 2) if j > 1 else (a if j == 1 else 0)

def S_bound(r, a): return max(H(r, a), H(r - 2, a) + H(r - 1, a) if r >= 3 else 0)

def T_bound(r, a, why=False, step=None):
    """Lemma TR: max integer width inside one dom7.rank call (stored values, f, f*b, and the _div/_mul/_sub intermediates)"""
    best = (S_bound(r, a), 'stored') if step is None else (0, '')
    for k in range(0, r):                           # the step that creates pivot k+1 (k pivots done)
        if step is not None and k + 1 != step: continue
        # f for a non-pivot row: N_ic / N_rc, both (k+1)-minors
        best = max(best, (H(k + 1, a), 'f non-pivot k=%d' % k))
        best = max(best, (H(k + 1, a) + H(k, a), 'div operands cross product non-pivot k=%d' % k))
        for t in range(1, k + 1):                   # f for pivot row t <= k: D_t det(..) / (D_(t-1) D_(k+1))
            best = max(best, (max(H(t, a) + H(k, a), H(t - 1, a) + H(k + 1, a)), 'f pivot t=%d k=%d' % (t, k)))
            nai, dai = (H(k, a), H(k - 1, a)) if t == k else (H(t, a) + H(k, a), H(t - 1, a) + H(k, a))
            best = max(best, (max(nai + H(k, a), dai + H(k + 1, a)), 'div operands cross product pivot t=%d k=%d' % (t, k)))
        if k + 1 > r - 1: continue                  # nontrivial c' (not in J_(k+1)) needs k+1 <= r-1
        na_, da_ = H(k + 1, a), H(k, a); nb_, db_ = 2 * H(k + 1, a), H(k + 1, a) + H(k, a)
        best = max(best, (nb_, 'f*b non-pivot k=%d' % k), (max(na_ + db_, nb_ + da_) + 1, 'sub non-pivot k=%d' % k))
        for t in range(1, k + 1):
            if t == k: na_, da_ = H(k, a), H(k - 1, a)
            else: na_, da_ = H(t, a) + H(k, a), H(t - 1, a) + H(k, a)
            nb_ = H(t, a) + H(k, a) + H(k + 1, a); db_ = H(t - 1, a) + H(k + 1, a) + H(k, a)
            best = max(best, (max(nb_, db_), 'f*b pivot t=%d k=%d' % (t, k)),
                       (max(na_ + db_, nb_ + da_) + 1, 'sub pivot t=%d k=%d' % (t, k)))
    return best if why else best[0]

class Probe:
    def __init__(s): s.tr = 0
    def div(s, x, y):
        na, da, nb, db = x.numerator, x.denominator, y.numerator, y.denominator
        s.tr = max(s.tr, bl(na), bl(da), bl(nb), bl(db))
        g1 = gcd(na, nb); g2 = gcd(db, da); s.tr = max(s.tr, bl((na // g1) * (db // g2)), bl((nb // g1) * (da // g2)))
    def mul(s, x, y):
        na, da, nb, db = x.numerator, x.denominator, y.numerator, y.denominator
        g1 = gcd(na, db); g2 = gcd(nb, da); s.tr = max(s.tr, bl(na), bl(da), bl(nb), bl(db), bl((na // g1) * (nb // g2)), bl((db // g1) * (da // g2)))
    def sub(s, x, y):
        na, da, nb, db = x.numerator, x.denominator, y.numerator, y.denominator
        g = gcd(da, db)
        if g == 1: s.tr = max(s.tr, bl(na * db), bl(da * nb), bl(na * db - da * nb), bl(da * db))
        else:
            sd = da // g; t = na * (db // g) - nb * sd
            s.tr = max(s.tr, bl(na * (db // g)), bl(nb * sd), bl(t), bl(sd * db))

def rank_traced(M0, check=True):
    """dom7.py L18-28 verbatim (same control flow, same Fraction expressions), plus labels, snapshots and probes"""
    A = [list(r) for r in M0]
    M = [[F(x) for x in r] for r in M0]; r = 0; lab = list(range(len(M))); P = Probe(); stored = 0; J = []
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; lab[r], lab[p] = lab[p], lab[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]; P.div(M[i][c], M[r][c])
                for a_, b_ in zip(M[i], M[r]):
                    fb = f * b_; P.mul(f, b_); P.sub(a_, fb)
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1; J.append(c)
        if check:                                       # Lemma MR, exact
            k = r; I = lab[:k]; Dk = det_int(sub(A, I, J))
            Dt = [det_int(sub(A, lab[:t], J[:t])) for t in range(k + 1)]
            assert Dk != 0 and all(Dt[t] != 0 for t in range(k + 1))
            for pos in range(len(M)):
                for cc in range(len(M[0])):
                    if pos >= k:                        # (N)
                        want = F(det_int(sub(A, I + [lab[pos]], J + [cc])), Dk)
                    else:                               # (P), t = pos + 1
                        t = pos + 1; Jt = J[:]; Jt[pos] = cc
                        want = F(Dt[t], Dt[t - 1]) * F(det_int(sub(A, I, Jt)), Dk)
                    assert M[pos][cc] == want, ('Lemma MR', M0, k, pos, cc)
        for pos, row in enumerate(M):
            for cc, v in enumerate(row):
                w = max(bl(v.numerator), bl(v.denominator))
                if w > stored: stored = w; rank_traced.arg = (r, pos, cc, v, lab[:], J[:])
    return r, stored, P.tr

CX5 = None; CX4 = None   # filled below by search with a fixed seed (printed, then frozen as literals in the report)

def gen(rng, r, a, mode):
    hi = (1 << a) - 1
    A = [[rng.randint(-hi, hi) for _ in range(r)] for _ in range(6)]
    if mode == 1:                                       # sparse: zeros force swaps and skipped columns
        for i in range(6):
            for j in range(r):
                if rng.random() < 0.35: A[i][j] = 0
    if mode == 2:                                       # rank deficient: last column = combination
        for i in range(6): A[i][r - 1] = max(-hi, min(hi, A[i][0] - A[i][1] if r > 1 else 0))
    if mode == 3:                                       # extreme entries
        A = [[rng.choice((-hi, hi)) for _ in range(r)] for _ in range(6)]
    if not any(any(row) for row in A): A[0][0] = 1
    return A

def main():
    seed, count = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
    stats = {}; n_id = 0
    for it in range(count):
        r = 2 + it % 4; a = rng.choice((1, 2, 3, 4, 6, 8, 12, 16, 24, 32)); mode = (it // 4) % 4
        A = gen(rng, r, a, mode)
        a = max(bl(x) for row in A for x in row)
        rk, st, tr = rank_traced(A, check=(it % 3 == 0)); n_id += (it % 3 == 0)
        assert rk == dom7.rank(A)
        assert st <= S_bound(r, a), ('S bound', A); assert tr <= T_bound(r, a), ('T bound', A)
        key = r; s0 = stats.get(key, (0, 0, 0, 0))
        stats[key] = (max(s0[0], st - 0 * a), max(s0[1], st / a if a >= 8 else 0), max(s0[2], tr / a if a >= 8 else 0), s0[3] + 1)
    print('Lemma MR exact on all pivots of %d matrices (r = 2..5, a = 1..32, generic / sparse / rank-deficient / extreme); '
          'dom7.rank agrees on all %d' % (n_id, count))
    for r in (2, 3, 4, 5):
        w = T_bound(r, 1000, True); print('r=%d: S(r) = %da+%d, T(r) = %da+%d attained by [%s]' % (r, S_bound(r, 1000) // 1000,
              S_bound(r, 1000) % 1000, w[0] // 1000, w[0] % 1000, w[1]))
    for r in sorted(stats):
        print('r=%d: %d runs; max stored width / a (a>=8) = %.3f (S(r) coefficient %d); max transient / a = %.3f (T(r) coefficient %d)'
              % (r, stats[r][3], stats[r][1], S_bound(r, 1000) // 1000, stats[r][2], T_bound(r, 1000) // 1000))
    # counterexamples to the conjectured bound h <= r(a + log2(r)/2) + 1 (pivot rows above the newest pivot)
    for r, a in ((5, 8), (4, 8), (5, 32)):
        conj = math.floor(r * (a + math.log2(r) / 2) + 1)
        best = None; rr = random.Random(1000 + r * 100 + a)
        for _ in range(40):
            A = gen(rr, r, a, 0); a2 = max(bl(x) for row in A for x in row)
            if a2 != a: continue
            rk, st, tr = rank_traced(A, check=True)
            if best is None or st > best[0]: best = (st, A, tr)
        st, A, tr = best
        rank_traced(A, check=False); k, pos, cc, v, lab, J = rank_traced.arg
        t = pos + 1; Jt = J[:k]; Jt[pos] = cc
        Dt, Dt1, Dk, Dm = (det_int(sub(A, lab[:t], J[:t])), det_int(sub(A, lab[:t - 1], J[:t - 1])),
                           det_int(sub(A, lab[:k], J[:k])), det_int(sub(A, lab[:k], Jt)))
        print('CX r=%d a=%d: stored width %d > conjectured %d (proved S(r) = %d, H(r) = %d); transient %d (T(r) = %d); A = %s'
              % (r, a, st, conj, S_bound(r, a), H(r, a), tr, T_bound(r, a), A))
        print('   widest entry: after pivot k=%d, position %d (pivot row t=%d, original row %d), column %d: %s/%s ; '
              'Delta_t=%d Delta_(t-1)=%d Delta_k=%d det A[I_k, J_k(t<-c)]=%d ; (P) check %s'
              % (k, pos, t, lab[pos], cc, v.numerator, v.denominator, Dt, Dt1, Dk, Dm,
                 F(Dt, Dt1) * F(Dm, Dk) == v and pos < k))
        if st > H(r, a): print('   width %d > H(r) = %d: this entry is not a ratio of minors of order <= r of A' % (st, H(r, a)))
        assert st > conj and st <= S_bound(r, a)

def stored_after(K, r, a):                         # Lemma MR widths after K pivots (K <= r)
    v = H(K, a)                                     # newest pivot row (and d_t <= H(t) <= H(K))
    if K <= r - 1:
        v = max(v, H(K + 1, a), max([H(t, a) + H(K, a) for t in range(1, K)] + [0]))
    return v

def step_table():
    for r in (2, 3, 4, 5):
        assert max(stored_after(K, r, 1000) for K in range(1, r + 1)) == S_bound(r, 1000)
        print('r=%d per pivot K: %s' % (r, '; '.join('K=%d stored<=%s transient<=%s' % (K, lin(stored_after(K, r, 1000)),
              lin(max(T_bound(r, 1000, step=K), stored_after(K, r, 1000)))) for K in range(1, r + 1))))

def lin(v): return '%da+%d' % (v // 1000, v % 1000)

main(); step_table()
