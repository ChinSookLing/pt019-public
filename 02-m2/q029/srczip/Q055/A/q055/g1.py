"""PT019-Q055 (Opus, A02): G1 -- exact LLL (delta = 3/4) on the rank-4 relation lattice x^perp cap Z^5 (x in Z^5 primitive),
kappa_4 >= 2 sqrt2 / sqrt457 > 1/8 (frozen 1/8), ZR failure bound rho ||b1||_2 <= 1/kappa_4 = 8 (rho = 1/(42L): ||b1||_2 <= 336 L).
TEST harness only.  Reuses zrd4.py (Q052: gso, lll, is_lll, gram_dets -- dimension-free code) and chain6.zr_readout (coset ZR,
dimension-free); the N = 7 centre for the stress mode is chain7.umn_r (Q045; exhaustive closed-1/6 time stands in for A49-T01).
modes:
  lll SEED COUNT     random primitive x in Z^5: exact LLL, (S) and (Lv), det(M M^T) = |x|^2, min D >= |b1|/(2 sqrt2),
                     swaps <= log_{4/3}(d1 d2 d3), kappa check 64 |lam^T M|^2 >= |b1|^2 |lam|^2 on random integer lam
  inv SEED COUNT     exact check (Fractions) of the closed form of U^-1 (six off-diagonal entries) and its bounds
                     1/2,1/2,1/2,3/4,3/4,9/8 on random rational mu in [-1/2,1/2] and on all 64 vertices; Frobenius^2 <= 457/64
                     with equality at an explicit vertex
  const SEED COUNT   numeric (TEST) min sigma_min(diag(1, 2^-1/2, 1/2, 2^-3/2) U(mu)) and max ||U^-1||_2 over the mu box
  stress SEED COUNT  rank-5 six-row families (entries in [-3,3]), centre theta0 (N = 7 UMN-r), rho = 1/(42L), ZR with the LLL basis;
                     on output: integer acceptance 7 min >= D; on failure: frozen inequality rho^2 |b1|^2 / 64 <= 1"""
import sys, os, random, itertools, math
from fractions import Fraction as F
from math import gcd, floor, log
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zrd4 as Z
import chain6 as C6
import chain7 as C7
import d4
M = Z.M
KAPPA4 = F(1, 8)
dot, n2 = Z.dot, Z.n2

def relation_basis5(x):
    assert len(x) == 5
    E = M.int_kernel([list(x)], 5); R, sw, phi0 = Z.lll(E)
    ok, mu, D = Z.is_lll(R); assert ok
    for m in R: assert any(m) and dot(m, x) == 0
    assert M.rank_exact(R) == 4 and Z.gram_dets(R)[-1] == n2(x)      # basis of the full saturated lattice
    return R, sw, phi0, mu, D

def mode_lll(seed, count):
    rng = random.Random(seed); done = 0; maxsw = 0; maxratio = 0.0; worst = 9.0
    while done < count:
        sc = 10 ** rng.randint(1, 9); x = [rng.randint(-sc, sc) for _ in range(5)]
        g = 0
        for z in x: g = gcd(g, z)
        if g != 1: continue
        R, sw, phi0, mu, D = relation_basis5(x)
        assert D[0] == n2(R[0]) and min(D) * 8 >= D[0]                    # min D^2 >= |b1|^2 / 8
        assert all(D[k] * 2 >= D[k - 1] for k in range(1, 4))
        bound = log(phi0) / log(4 / 3) if phi0 > 1 else 0
        assert sw <= bound + 1e-9; maxsw = max(maxsw, sw); maxratio = max(maxratio, sw / bound if bound else 0)
        g1 = 0
        for z in R[0]: g1 = gcd(g1, z)
        assert g1 == 1
        for _ in range(50):
            lam = [rng.randint(-50, 50) for _ in range(4)]
            if not any(lam): continue
            v = [sum(lam[q] * R[q][c] for q in range(4)) for c in range(5)]
            assert 64 * n2(v) >= n2(R[0]) * n2(lam)
            worst = min(worst, math.sqrt(n2(v) / (n2(R[0]) * n2(lam))))
        done += 1
    print('LLL5 seed=%d: %d primitive x in Z^5 (entries up to 1e9): exact LLL output satisfies (S) and (Lv) in all; '
          'det(M M^T) = |x|^2 in all; D_k^2 >= D_(k-1)^2/2 and min D^2 >= |b1|^2/8 in all; b1 primitive in all; swaps max %d, '
          'max swaps / log_{4/3}(d1 d2 d3) = %.3f; 64|lam^T M|^2 >= |b1|^2 |lam|^2 on %d lam, min observed ratio %.4f '
          '(frozen 1/8 = 0.125)' % (seed, count, maxsw, maxratio, 50 * count, worst))

def U_of(a, b, c, d, e, f):
    # U = L^T; row j holds mu_{q j} for q > j:  a = mu21, b = mu31, c = mu41, d = mu32, e = mu42, f = mu43
    return [[1, a, b, c], [0, 1, d, e], [0, 0, 1, f], [0, 0, 0, 1]]

def inv_closed(a, b, c, d, e, f):
    return [[1, -a, a * d - b, -c + a * e + b * f - a * d * f],
            [0, 1, -d, d * f - e],
            [0, 0, 1, -f],
            [0, 0, 0, 1]]

def matmul(X, Y): return [[sum(X[i][k] * Y[k][j] for k in range(4)) for j in range(4)] for i in range(4)]

def mode_inv(seed, count):
    rng = random.Random(seed); I = [[int(i == j) for j in range(4)] for i in range(4)]
    BND = {(0, 1): F(1, 2), (1, 2): F(1, 2), (2, 3): F(1, 2), (0, 2): F(3, 4), (1, 3): F(3, 4), (0, 3): F(9, 8)}
    pts = [tuple(F(s, 2) for s in v) for v in itertools.product((-1, 1), repeat=6)]
    pts += [tuple(F(rng.randint(-1000, 1000), 2000) for _ in range(6)) for _ in range(count)]
    fro_max = F(0); arg = None
    for p in pts:
        U = U_of(*p); V = inv_closed(*p)
        assert matmul(U, V) == I and matmul(V, U) == I
        for (i, j), bnd in BND.items(): assert abs(V[i][j]) <= bnd
        fro = sum(V[i][j] ** 2 for i in range(4) for j in range(4))
        assert fro <= F(457, 64)
        if fro > fro_max: fro_max, arg = fro, p
    print('INV seed=%d: closed form of U^-1 exact on 64 vertices + %d random rational mu: U V = V U = I; off-diagonal bounds '
          '1/2 (dist 1), 3/4 (dist 2), 9/8 (dist 3) hold; max Frobenius^2 = %s (bound 457/64) attained at mu = (mu21,mu31,mu41,'
          'mu32,mu42,mu43) = %s' % (seed, count, fro_max, tuple(str(v) for v in arg)))

def mode_const(seed, count):
    import numpy as np
    rng = np.random.default_rng(seed); W = np.diag([1, 2 ** -0.5, 0.5, 2 ** -1.5])
    best = 9.0; worst = 0.0
    pts = [np.array(v) * 0.5 for v in itertools.product((-1, 1), repeat=6)] + list(rng.uniform(-0.5, 0.5, (count, 6)))
    for p in pts:
        U = np.array(U_of(*p), dtype=float)
        best = min(best, np.linalg.svd(W @ U, compute_uv=False)[-1])
        worst = max(worst, np.linalg.norm(np.linalg.inv(U), 2))
    print('CONST4 (TEST, 64 vertices + %d uniform mu): min sigma_min(diag(1,2^-1/2,1/2,2^-3/2) U) = %.4f; max ||U^-1||_2 = %.4f '
          '(Frobenius bound sqrt(457)/8 = %.4f); 1/(2 sqrt2 max||U^-1||_2) = %.4f; proof constant 2 sqrt2/sqrt457 = %.4f'
          % (count, best, worst, math.sqrt(457) / 8, 1 / (2 * math.sqrt(2) * worst), 2 * math.sqrt(2) / math.sqrt(457)))

def mode_stress(seed, count):
    rng = random.Random(seed); fire = fail = 0; worst = 0.0; maxD = 0
    while fire + fail < count:
        A = [[rng.randint(-3, 3) for _ in range(5)] for _ in range(6)]
        if not all(any(rw) for rw in A) or M.rank_exact(A) != 5: continue
        th0, _ = C7.umn_r(A)
        L = max(sum(map(abs, rw)) for rw in A); rho = F(1, 42 * L)
        assert all(rho * sum(map(abs, rw)) <= d4.nrm(dot(rw, th0)) - F(1, 7) for rw in A)   # closed cube >= 1/7, open > 1/7
        sc = 10 ** rng.randint(1, 9); x = [rng.randint(-sc, sc) for _ in range(5)]
        g = 0
        for z in x: g = gcd(g, z)
        if g != 1: continue
        u = [abs(dot(a, x)) for a in A]
        if 0 in u: continue
        R, sw, phi0, mu, D = relation_basis5(x)
        t, dist = C6.zr_readout(x, th0, rho, R)
        if t is not None:
            fire += 1; assert t.numerator and d4.ok(u, t.numerator, t.denominator)
            assert all(7 * min(t.numerator * v % t.denominator, t.denominator - t.numerator * v % t.denominator) > t.denominator for v in u)
        else:
            fail += 1; r2 = rho * rho * n2(R[0]) * KAPPA4 ** 2
            assert r2 <= 1, ('G1 failure bound violated', A, x)
            worst = max(worst, float(r2) ** 0.5)
    print('STRESS5 seed=%d: %d (rank-5 family, primitive x up to 1e9), rho = 1/(42L): ZR (16 cosets, LLL basis) output %d -- '
          'all strict (7 min > D); failed %d -- frozen inequality rho|b1|_2 <= 8 held in all, worst rho|b1|_2/8 = %.4f'
          % (seed, count, fire, fail, worst))

if __name__ == '__main__':
    a = sys.argv[1:]
    {'lll': mode_lll, 'inv': mode_inv, 'const': mode_const, 'stress': mode_stress}[a[0]](int(a[1]), int(a[2]))
