"""PT019-M2 first piece (Opus, A02).  N = 6, dim L = 3 (rank-2 residual).  Exact integer / Fraction arithmetic only.

Frozen sources (imported unchanged, sha256 checked at start):
  src/tfn_sr.py                  548ef333...  fold, has_relation, k_sharp, r_bound   (B1-1 entry E(u); FSR constants)
  src/b14_rank2_boundary_v12.py  45e0ceb3...  analyze_omega_2d (exact strip LP -> theta, rho), ok_int

Definitions used (all from the received sources):
  E(u)      B1-1 sec 2: every pair (i, j) has a short relation on folded, deduplicated rows, box H = k_sharp(6) = 4.
  (d)       B1-7 v1.1 sec 4.2: mu_ij = sum over y in Box(k)^(n-1), sum_{l != j} y_l u_l = 0 mod d_ij (unfolded rows l != j),
            of prod c_{y_l}, c_s = (-1)^s C(2k, k+s) / 4^k, k = k_sharp(6) = 4;  (d) passes for the pair iff mu_ij > r_6^k.
            Here mu_ij is computed EXACTLY (Fraction), so Delta = mu_ij - r_6^k is exact (no fixed-point certification needed).
  L(u)      B1-7 v1.1 sec 4.1 / L1: lifts of y in Box(H)^(n-1) \\ 0 with sum_{l<n} y_l u_l = 0 mod (u_i + u_n), pairs (i, n).
  R_6       RUL-001: E(u) and (d) fails for every pair.
  U32       Hesper: all strictly increasing tuples with u_5 <= 32 (TEST coverage only).
  member    S91 sec 0.1: (s, p) primitive, A (s, p) >= 1 componentwise, five speeds pairwise distinct.
  LR2-SQ    S91 sec 2 (ruling 19/20), extended by ruling 54 to any rank-2 family with a certified safe box:
            covered iff 2 rho ||x||_1 > 1 (strict); the equality layer and below go to the finite table.

usage: python3 -I -S -B m2_first.py scan SEED COUNT        # search reachable inputs (TEST)
       python3 -I -S -B m2_first.py piece u1,u2,u3,u4,u5     # full first-piece certificate chain for the family of u
"""
import sys, os, hashlib, itertools, random
from fractions import Fraction as Fr
from math import comb, gcd, floor, ceil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'src')
PIN = {'tfn_sr.py': '548ef3334b0fe64b7155723203fa24c74f096ae9375a5e82f10b8471af2997e2',
       'b14_rank2_boundary_v12.py': '45e0ceb37e8bb23f59df43090e6e98ce3e8262c9b1392a04da1ab719602f8f53'}
for f, h in PIN.items():
    assert hashlib.sha256(open(os.path.join(SRC, f), 'rb').read()).hexdigest() == h, ('frozen source changed', f)
sys.path.insert(0, SRC)
import tfn_sr as SR
import b14_rank2_boundary_v12 as B14

N = 6
n = N - 1
K = SR.k_sharp(N)            # 4
H = K                        # B1-1: H = k_sharp(N)
R6 = SR.r_bound(N)
THR = R6 ** K
C = {s: Fr((-1) ** (s % 2) * comb(2 * K, K + s), 4 ** K) for s in range(-K, K + 1)}
assert K == 4


# ---------------- entry and (d) ----------------
def entry(u):
    for i in range(n):
        for j in range(i + 1, n):
            d, rows = SR.fold(u, i, j)
            if not SR.has_relation(rows, d, H):
                return False, (i + 1, j + 1)
    return True, None


BOXK = list(itertools.product(range(-K, K + 1), repeat=n - 1))


def mu(u, i, j):
    d = u[i] + u[j]
    rows = [u[l] for l in range(n) if l != j]
    tot = Fr(0)
    for y in BOXK:
        if sum(a * b for a, b in zip(y, rows)) % d == 0:
            p = Fr(1)
            for s in y:
                p *= C[s]
            tot += p
    return d, tot


def d_all_fail(u):
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            d, m = mu(u, i, j)
            out.append(((i + 1, j + 1), d, m - THR))
    return all(x[2] <= 0 for x in out), out


# ---------------- exact linear algebra ----------------
def rank_exact(vecs):
    M = [[Fr(x) for x in v] for v in vecs]
    r = 0
    cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r


BOXH = [y for y in itertools.product(range(-H, H + 1), repeat=n - 1) if any(y)]


def lifts(u):
    un = u[-1]
    out = []
    for i in range(n - 1):
        d = u[i] + un
        for y in BOXH:
            S = sum(a * b for a, b in zip(y, u[:-1]))
            if S % d == 0:
                q = S // d
                h = list(y) + [-q]
                h[i] -= q
                assert sum(a * b for a, b in zip(h, u)) == 0
                out.append(tuple(h))
    return out


def basis_rows(vecs):
    """independent subset (greedy) of the lifted vectors"""
    B = []
    for v in sorted(set(vecs), key=lambda h: (max(map(abs, h)), h)):
        if rank_exact(B + [v]) > len(B):
            B.append(v)
    return B


def int_kernel(rows, m):
    """integer kernel of the integer matrix 'rows' (k x m) by unimodular column operations; returns a saturated basis"""
    A = [list(r) for r in rows]
    U = [[int(i == j) for j in range(m)] for i in range(m)]   # columns of U track the operations
    piv_col = 0
    for r in range(len(A)):
        if piv_col >= m:
            break
        while True:
            nz = [c for c in range(piv_col, m) if A[r][c] != 0]
            if not nz:
                break
            c0 = min(nz, key=lambda c: abs(A[r][c]))
            for M_ in (A, U):
                for row in M_:
                    row[piv_col], row[c0] = row[c0], row[piv_col]
            done = True
            for c in range(piv_col + 1, m):
                if A[r][c] != 0:
                    q = A[r][c] // A[r][piv_col]
                    for M_ in (A, U):
                        for row in M_:
                            row[c] -= q * row[piv_col]
                    if A[r][c] != 0:
                        done = False
            if done:
                break
        if any(A[r][c] != 0 for c in range(piv_col, m)):
            piv_col += 1
    ker = [[U[i][c] for i in range(m)] for c in range(piv_col, m)]
    for z in ker:
        for r in rows:
            assert sum(a * b for a, b in zip(r, z)) == 0
    return ker


def minors_gcd(A):
    g = 0
    for i in range(len(A)):
        for j in range(i + 1, len(A)):
            g = gcd(g, A[i][0] * A[j][1] - A[i][1] * A[j][0])
    return g


# ---------------- LR2-SQ readout (S91 sec 2, verbatim construction) ----------------
def sgn(x):
    return (x > 0) - (x < 0)


def lr2sq_time(theta, rho, s, p):
    assert gcd(s, p) == 1
    L1 = abs(s) + abs(p)
    f0 = p * theta[0] - s * theta[1]
    lo, hi = f0 - rho * L1, f0 + rho * L1
    k = ceil(lo)
    assert k <= hi
    tau = (k - f0) / L1
    th = (theta[0] + tau * sgn(p), theta[1] - tau * sgn(s))
    assert p * th[0] - s * th[1] == k
    if s != 0:
        S = abs(s)
        m = 0 if S == 1 else ((-k) * pow(p % S, -1, S)) % S
        t = (th[0] + m) / s
    else:
        t = th[1] / p
    t = t - floor(t)
    assert (s * t - th[0]).denominator == 1 and (p * t - th[1]).denominator == 1
    return t


def ok_closed(u, a, d):
    return 0 < a < d and all(N * min(a * v % d, d - a * v % d) >= d for v in u)


def strict_cnt(u, a, d):
    return all(N * min(a * v % d, d - a * v % d) > d for v in u)


def witness(u):
    """finite-table witness: pair denominators d = u_i + u_j first (S91 convention), then d = 2..; closed threshold"""
    for i in range(len(u)):
        for j in range(i + 1, len(u)):
            d = u[i] + u[j]
            for a in range(1, d):
                if ok_closed(u, a, d):
                    return a, d, 'pair(%d,%d)' % (i + 1, j + 1)
    for d in range(2, 10 ** 6):
        for a in range(1, d):
            if ok_closed(u, a, d):
                return a, d, 'scan'
    return None


# ---------------- modes ----------------
def classify(u):
    u = sorted(u)
    g = 0
    for v in u:
        g = gcd(g, v)
    e, _ = entry(u)
    if not e:
        return dict(u=u, gcd=g, entry=False)
    dfail, dl = d_all_fail(u)
    lv = lifts(u)
    dimL = rank_exact(lv) if lv else 0
    return dict(u=u, gcd=g, entry=True, d_fail=dfail, dlist=dl, dimL=dimL, lifts=lv)


def scan(seed, count):
    rng = random.Random(seed)
    tried = hit = 0
    while tried < count:
        P = [rng.randint(-3, 3) for _ in range(n)]
        Q = [rng.randint(-3, 3) for _ in range(n)]
        x, y = rng.randint(30, 300), rng.randint(30, 300)
        if gcd(x, y) != 1:
            continue
        u = sorted(p * x + q * y for p, q in zip(P, Q))
        if u[0] <= 0 or len(set(u)) < n or u[-1] <= 32:
            continue
        g = 0
        for v in u:
            g = gcd(g, v)
        if g != 1:
            continue
        tried += 1
        c = classify(u)
        if c['entry'] and c['dimL'] == 3:
            print('dimL=3 u=%s entry=1 d_all_fail=%d max_Delta=%s' % (
                ','.join(map(str, c['u'])), c['d_fail'], float(max(x[2] for x in c['dlist']))), flush=True)
            hit += c['d_fail']
    print('SCAN seed=%d tried=%d reachable(dimL=3, entry, (d) fails all pairs)=%d' % (seed, tried, hit))


def piece(u):
    out = []
    pr = lambda *a: out.append(' '.join(str(x) for x in a))
    c = classify(u)
    u = c['u']
    pr('# PT019-M2 first piece, N=6, k_sharp=H=%d, r_6=%s, r_6^k=%s' % (K, R6, THR))
    pr('## 1 entry evidence for u =', u)
    pr('gcd(u) =', c['gcd'], '; u_5 =', u[-1], '> 32 (outside U32 TEST range):', u[-1] > 32)
    pr('E(u) (B1-1, tfn_sr.fold/has_relation, H=4):', c['entry'])
    assert c['entry']
    for (pair, d, De) in c['dlist']:
        pr('  (d) pair %s d=%d Delta=mu-r^k=%s (%.6g) -> %s' % (pair, d, De, float(De), 'FAIL' if De <= 0 else 'PASS'))
    pr('(d) fails for every pair:', c['d_fail'])
    assert c['d_fail']
    pr('lifted relations (pairs (i,5), y in Box(4)^4):', len(c['lifts']), '; dim L(u) =', c['dimL'])
    assert c['dimL'] == 3
    Bl = basis_rows(c['lifts'])
    pr('independent lifted relations (height-first):', Bl)
    ker = int_kernel(Bl, n)
    assert len(ker) == 2
    A = [(ker[0][i], ker[1][i]) for i in range(n)]
    g = minors_gcd(A)
    pr('## 2 saturated basis A (rows = (alpha_i, beta_i)), gcd of 2x2 minors =', g)
    assert g == 1
    # solve u = A x
    sol = None
    for (i, j) in itertools.combinations(range(n), 2):
        det = A[i][0] * A[j][1] - A[i][1] * A[j][0]
        if det:
            s = Fr(u[i] * A[j][1] - u[j] * A[i][1], det)
            p = Fr(A[i][0] * u[j] - A[j][0] * u[i], det)
            sol = (s, p)
            break
    s, p = sol
    assert s.denominator == 1 and p.denominator == 1
    s, p = int(s), int(p)
    assert [a * s + b * p for a, b in A] == u and gcd(s, p) == 1
    pr('A =', A, '; x = (s, p) =', (s, p), '; u = A x checked; gcd(s, p) = 1')
    for h in Bl:
        assert all(sum(h[l] * A[l][col] for l in range(n)) == 0 for col in (0, 1))
    pr('every independent lifted relation annihilates both columns of A: True')
    kind, info = B14.analyze_omega_2d([tuple(r) for r in A], N)
    pr('## 3 strict margin certificate (B1-14 v1.3 exact strip LP, b14 v12):', kind)
    assert kind == 'LR2-SQ'
    theta, rho = info['theta'], info['rho']
    pr('theta =', theta, '; eta* =', info['eta'], '; rho =', rho, '; 1/(2 rho) =', 1 / (2 * rho))
    for a, b in A:
        lhs = rho * (abs(a) + abs(b))
        v = a * theta[0] + b * theta[1]
        nv = min(v - floor(v), 1 - (v - floor(v)))
        assert lhs <= nv - Fr(1, N)
    pr('box condition rho*|l_i|_1 <= ||l_i . theta|| - 1/6 checked for all 5 rows (exact)')
    pr('## 4 readout for u (ruling 54: need 2 rho ||x||_1 > 1):', 2 * rho * (abs(s) + abs(p)), '> 1:', 2 * rho * (abs(s) + abs(p)) > 1)
    assert 2 * rho * (abs(s) + abs(p)) > 1
    t = lr2sq_time(theta, rho, s, p)
    a_, d_ = t.numerator, t.denominator
    pr('t = %s ; integer check N*min(r, d-r) >= d: %s ; strict: %s' % (t, ok_closed(u, a_, d_), strict_cnt(u, a_, d_)))
    assert ok_closed(u, a_, d_)
    # finite table
    X = floor(1 / (2 * rho))
    pr('## 5 finite table: primitive (s,p), A x >= 1, ||x||_1 <= 1/(2 rho) (=%s, so ||x||_1 <= %d)' % (1 / (2 * rho), X))
    mem = dup = 0
    rows_out = []
    in_u32 = 0
    for S_ in range(-X, X + 1):
        for P_ in range(-(X - abs(S_)), X - abs(S_) + 1):
            if gcd(S_, P_) != 1:
                continue
            v = [a * S_ + b * P_ for a, b in A]
            if min(v) < 1:
                continue
            w = witness(sorted(v))
            assert w is not None and ok_closed(v, w[0], w[1])
            if len(set(v)) < n:
                dup += 1
                rows_out.append(('DUP', S_, P_, sorted(v), w))
            else:
                mem += 1
                in_u32 += max(v) <= 32
                rows_out.append(('MEM', S_, P_, sorted(v), w))
    pr('members below threshold: %d (u_max <= 32: %d) ; duplicate-speed records: %d ; every one has an integer closed witness, fail 0' % (mem, in_u32, dup))
    # LR2-SQ self-test above threshold
    rng = random.Random(20261207)
    st = 0
    while st < 2000:
        S_, P_ = rng.randint(-10 ** 9, 10 ** 9), rng.randint(-10 ** 9, 10 ** 9)
        if gcd(S_, P_) != 1 or 2 * rho * (abs(S_) + abs(P_)) <= 1:
            continue
        v = [a * S_ + b * P_ for a, b in A]
        if 0 in v:
            continue
        tt = lr2sq_time(theta, rho, S_, P_)
        assert ok_closed([abs(x) for x in v], tt.numerator, tt.denominator)
        st += 1
    for S_ in range(-3 * X, 3 * X + 1):
        for P_ in range(-3 * X, 3 * X + 1):
            if gcd(S_, P_) != 1 or 2 * rho * (abs(S_) + abs(P_)) <= 1:
                continue
            v = [a * S_ + b * P_ for a, b in A]
            if 0 in v:
                continue
            tt = lr2sq_time(theta, rho, S_, P_)
            assert ok_closed([abs(x) for x in v], tt.numerator, tt.denominator)
            st += 1
    pr('LR2-SQ readout self-test above threshold (random |s|,|p| <= 1e9 and full window ||x||_inf <= 3X): %d, fail 0 (TEST)' % st)
    return out, rows_out


if __name__ == '__main__':
    if sys.argv[1] == 'scan':
        scan(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == 'piece':
        u = list(map(int, sys.argv[2].split(',')))
        out, rows = piece(u)
        print('\n'.join(out))
        if len(sys.argv) > 3:
            with open(sys.argv[3], 'w') as fh:
                fh.write('kind\ts\tp\tspeeds\ta\td\twhere\n')
                for kd, S_, P_, v, w in rows:
                    fh.write('%s\t%d\t%d\t%s\t%d\t%d\t%s\n' % (kd, S_, P_, ','.join(map(str, v)), w[0], w[1], w[2]))
