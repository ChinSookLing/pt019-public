"""PT019-Q179-A02 (Opus): TEST / structure-location harness for SRM(kappa) on the frozen m2_first.int_kernel (L127-160,
sha ef21a943...).  Deterministic (fixed seeds); run twice -> identical output.  Not a proof.
Sections:
  X0  replica: stage(y) below is a line-by-line copy of L135-153 for one row on k active columns; it is checked equal to the
      frozen int_kernel([y], k) kernel (L156) on 20,000 inputs, so every later number is about the frozen code.
  X1  exhaustive maxima of ratio(y) = max |kernel entry| / max|y| over boxes: k=2 |y|<=200, k=3 |y|<=60, k=4 |y|<=18, k=5 |y|<=8.
  X2  extremal family F_p: y = (-(2p+1), p, 2p-2) -> kernel column (-(p-2), -(4p-7), p-1); ratio (4p-7)/(2p+1) -> 2.
      Checked: the frozen kernel equals this column (and the second column (-2,-6,1)) for every p in 5..3000.
  X3  structure location (hill climb from fixed seeds, k = 3, 4, 5): best ratio found (all < 2).
  X4  decomposition (sec 2 of the card reply): W_jc = T_jc (j >= 1), p W_0c = -sum_{j>=1} y'_j T_jc, checked on 20,000 inputs;
      T-phase quantities: J (pivot pair, per coordinate) max / p, J1 (column sums over j >= 1) max / p, TB S_c / p max,
      and the all-pairs strengthening K (false: printed witness with value > p).
usage: python3 -I srm179.py FROZDIR"""
import sys, os, hashlib, itertools, random
FROZ = sys.argv[1]
assert hashlib.sha256(open(os.path.join(FROZ, 'm2_first.py'), 'rb').read()).hexdigest() == \
    'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39'
sys.path.insert(0, FROZ)
import m2_first as M


def stage(y):
    """L135-153 on one row, active columns 0..k-1 (piv_col = 0); returns (W, final values, rounds) -- W columns = U columns"""
    k = len(y); A = list(y); W = [[int(i == j) for j in range(k)] for i in range(k)]; rounds = 0
    while True:
        nz = [c for c in range(k) if A[c] != 0]                      # L136
        if not nz: break                                             # L137-138
        c0 = min(nz, key=lambda c: abs(A[c]))                        # L139 (ties: smallest index)
        A[0], A[c0] = A[c0], A[0]                                    # L140-142 (A and U together)
        for row in W: row[0], row[c0] = row[c0], row[0]
        done = True; rounds += 1                                     # L143
        for c in range(1, k):                                        # L144
            if A[c] != 0:                                            # L145
                q = A[c] // A[0]                                     # L146 floor division
                A[c] -= q * A[0]                                     # L147-149
                for row in W: row[c] -= q * row[0]
                if A[c] != 0: done = False                           # L150-151
        if done: break                                               # L152-153
    return W, A, rounds


def ratio(y):
    if not any(y): return 0.0
    W, _, _ = stage(list(y)); k = len(y)
    return max(abs(W[i][c]) for i in range(k) for c in range(1, k)) / max(map(abs, y))


# X0
rng = random.Random(179); n = 0
while n < 20000:
    k = rng.randint(1, 5); y = [rng.randint(-2 ** rng.randint(1, 40), 2 ** rng.randint(1, 40)) for _ in range(k)]
    if not any(y): continue
    W, _, _ = stage(y); K = M.int_kernel([y], k)
    assert K == [[W[i][c] for i in range(k)] for c in range(1, k)], y
    n += 1
print('X0 replica == frozen int_kernel([y], k) on %d inputs (k = 1..5, |y| <= 2^40)' % n)

# X1
for k, N in ((2, 200), (3, 60), (4, 18), (5, 8)):
    best = (0.0, None)
    for y in itertools.product(range(-N, N + 1), repeat=k):
        r = ratio(y)
        if r > best[0]: best = (r, y)
    print('X1 exhaustive k=%d |y|<=%d: max ratio %.6f at y=%s' % (k, N, best[0], best[1]))

# X2
for p in range(5, 3001):
    y = [-(2 * p + 1), p, 2 * p - 2]
    assert M.int_kernel([y], 3) == [[-(p - 2), -(4 * p - 7), p - 1], [-2, -6, 1]], p
print('X2 family F_p = (-(2p+1), p, 2p-2), p = 5..3000: frozen kernel = [(-(p-2), -(4p-7), p-1), (-2, -6, 1)] in all; '
      'ratio (4p-7)/(2p+1): p=3000 -> %.6f; sup = 2 (not attained)' % ((4 * 3000 - 7) / (2 * 3000 + 1)))

# X3
for k in (3, 4, 5):
    rng = random.Random(1790 + k); gbest = (0.0, None)
    for start in range(40):
        E = rng.choice([6, 10, 16, 24]); y = [rng.randint(-2 ** E, 2 ** E) for _ in range(k)]; r = ratio(y)
        for it in range(3000):
            z = list(y); i = rng.randrange(k)
            s = rng.choice([1, 2, 3, 10, 100, max(1, abs(z[i]) // 10), max(1, abs(z[i]) // 1000)])
            z[i] += rng.randint(-s, s)
            if rng.random() < 0.05: z[i] = -z[i]
            rz = ratio(z)
            if rz >= r: y, r = z, rz
        if r > gbest[0]: gbest = (r, y)
    print('X3 hill climb k=%d (40 starts x 3000 steps, seed %d): best ratio %.6f at y=%s' % (k, 1790 + k, gbest[0], gbest[1]))

# X4
rng = random.Random(1794); n = 0; Jm = J1m = Sm = (0.0, None); Km = (0.0, None)
while n < 20000:
    k = rng.randint(2, 5); y = [rng.randint(-2 ** rng.randint(1, 20), 2 ** rng.randint(1, 20)) for _ in range(k)]
    if sum(1 for v in y if v) < 2: continue
    n += 1
    W, _, _ = stage(y)
    # round 1 by hand: sign-normalise (W(-y) = W(y)), swap, reduce
    c0 = min([c for c in range(k) if y[c] != 0], key=lambda c: abs(y[c]))
    yp = list(y); yp[0], yp[c0] = yp[c0], yp[0]
    p = yp[0]
    z = [p] + [yp[c] - (yp[c] // p) * p for c in range(1, k)]
    T, _, _ = stage([abs(p)] + [abs(v) for v in z[1:]]) if p > 0 else stage([-p] + [-v for v in z[1:]])
    # decomposition check: final kernel columns of W versus T
    Wp = [row[:] for row in W]; Wp[0], Wp[c0] = Wp[c0], Wp[0]           # rows of W in swapped coordinates
    for c in range(1, k):
        assert all(Wp[j][c] == T[j][c] for j in range(1, k)), (y, 'Wjc')
        assert p * Wp[0][c] == -sum(yp[j] * T[j][c] for j in range(1, k)), (y, 'W0c')
    P = abs(p); zz = [abs(v) for v in z]
    # T-phase invariants round by round
    A = list(zz); TT = [[int(i == j) for j in range(k)] for i in range(k)]
    while True:
        pi = A[0]
        for j in range(k):
            a = [abs(TT[j][c]) for c in range(k)]
            for c in range(1, k):
                v = (a[c] * pi + a[0] * A[c]) / P
                if v > Jm[0]: Jm = (v, zz)
            for c, d in itertools.combinations(range(1, k), 2):
                v = (a[c] * A[d] + a[d] * A[c]) / P
                if v > Km[0]: Km = (v, zz, j, c, d)
        for c in range(1, k):
            s = sum(abs(TT[j][c]) for j in range(1, k)); s0 = sum(abs(TT[j][0]) for j in range(1, k))
            v = (s * pi + s0 * A[c]) / P
            if v > J1m[0]: J1m = (v, zz)
        nz = [c for c in range(k) if A[c] != 0]
        c1 = min(nz, key=lambda c: abs(A[c]))
        A[0], A[c1] = A[c1], A[0]
        for row in TT: row[0], row[c1] = row[c1], row[0]
        done = True
        for c in range(1, k):
            if A[c] != 0:
                q = A[c] // A[0]; A[c] -= q * A[0]
                for row in TT: row[c] -= q * row[0]
                if A[c] != 0: done = False
        if done: break
    for c in range(1, k):
        s = sum(abs(TT[j][c]) for j in range(1, k)) / P
        if s > Sm[0]: Sm = (s, zz)
print('X4 decomposition W_jc = T_jc (j>=1), p W_0c = -sum_{j>=1} y\'_j T_jc: held on %d inputs' % n)
print('X4 T-phase: J max %.6f (witness z=%s); J1 max %.6f; TB S_c/p max %.6f (z=%s)' % (Jm[0], Jm[1], J1m[0], Sm[0], Sm[1]))
print('X4 all-pairs strengthening K max %.6f > 1 at z=%s coordinate %d columns %s -- K is FALSE' % (Km[0], Km[1], Km[2], Km[3:]))

# X5  round-wise monotonicity M (original coordinates, from round 1): m_j(t) = max_{c != pivot} (|W_jc| pi_t + |W_jP| |v_c|)
#     non-increasing in t for every coordinate j?  Counts runs with a violation (M is FALSE if > 0) and prints the first one.
def m_hist(y):
    k = len(y); A = list(y); Wm = [[int(i == j) for j in range(k)] for i in range(k)]; hist = []
    while True:
        nz = [c for c in range(k) if A[c] != 0]
        if not nz: break
        c0 = min(nz, key=lambda c: abs(A[c]))
        A[0], A[c0] = A[c0], A[0]
        for row in Wm: row[0], row[c0] = row[c0], row[0]
        done = True
        for c in range(1, k):
            if A[c] != 0:
                q = A[c] // A[0]; A[c] -= q * A[0]
                for row in Wm: row[c] -= q * row[0]
                if A[c] != 0: done = False
        pi = abs(A[0])
        hist.append([max([abs(Wm[j][c]) * pi + abs(Wm[j][0]) * abs(A[c]) for c in range(1, k)] + [0]) for j in range(k)])
        if done: break
    return hist
rng = random.Random(1795); runs = bad = 0; first = None
while runs < 100000:
    k = rng.randint(2, 5); y = [rng.randint(-2 ** rng.choice([3, 6, 12, 20]), 2 ** rng.choice([3, 6, 12, 20])) for _ in range(k)]
    if sum(1 for v in y if v) < 2: continue
    runs += 1; h = m_hist(y)
    if any(any(b > a for a, b in zip(h0, h1)) for h0, h1 in zip(h, h[1:])):
        bad += 1
        if first is None: first = y
print('X5 monotonicity M: %d runs, violated in %d (first y=%s) -- M is FALSE' % (runs, bad, first))
