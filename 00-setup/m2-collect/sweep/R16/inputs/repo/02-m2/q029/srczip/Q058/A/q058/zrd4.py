"""PT019-Q052 (Opus, A02): ZR-D(4) -- exact LLL (delta = 3/4) on the rank-3 relation lattice x^perp cap Z^4, frozen certificate
constant kappa_3 = 1/5, and the failure bound 4 rho^2 ||b1||_2^2 <= 75 (rho = 1/(30L): ||b1||_2^2 <= 16875 L^2).  TEST harness.
Rank 3 uses exact Lagrange reduction (ZR-D(3), signed: rho^2 ||b1||_2^2 <= 1).
modes:
  lll SEED COUNT        random primitive x in Z^4 (and Z^3 for Lagrange): exact reduction, checker for size/Lovasz conditions,
                        swap count vs the potential bound, kappa inequality 25 ||lam^T M||^2 >= ||b1||^2 ||lam||^2 on random lam
  stress SEED COUNT     random rank-4 / rank-3 five-row families, UMN-r centre, ZR with the frozen bases; on failure check
                        the frozen inequality, record the worst ratio
  chain SEED PER_DIM    R_6 inputs with dim L = 1, 2: the no-scan chain (rank 4: ZR/LLL, rank 3: ZR/Lagrange, rank 2:
                        LR2-SQ / table); no C1 rational search, no C2 order
  const                 numeric (TEST) value of the sharper constant min sigma_min(diag(1, 2^-1/2, 1/2) U(mu)) over |mu| <= 1/2,
                        and max ||U^-1||_2, max ||U^-1||_F"""
import sys, os, random, itertools, math
from fractions import Fraction as F
from math import gcd, floor, log
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chain6 as C
M = C.M
DELTA = F(3, 4)
KAPPA3 = F(1, 5)                      # frozen certificate constant
dot = C.dot
def n2(v): return sum(c * c for c in v)

# ---------------- exact Gram-Schmidt, LLL, Lagrange ----------------
def gso(B):
    Bs, D = [], []; mu = [[F(0)] * len(B) for _ in B]
    for i, b in enumerate(B):
        v = [F(c) for c in b]
        for j in range(i):
            mu[i][j] = dot(b, Bs[j]) / D[j]
            v = [a - mu[i][j] * c for a, c in zip(v, Bs[j])]
        Bs.append(v); D.append(sum(c * c for c in v))
    return mu, D

def gram_dets(B):
    mu, D = gso(B); out = []; p = F(1)
    for d in D: p *= d; out.append(p)
    assert all(v.denominator == 1 for v in out)
    return [int(v) for v in out]

def lll(B):
    """textbook LLL, delta = 3/4, exact rationals.  Size reduction uses q = floor(mu + 1/2), so |mu| <= 1/2 afterwards."""
    B = [list(b) for b in B]; k = 1; swaps = 0
    d0 = gram_dets(B); phi0 = 1
    for v in d0[:-1]: phi0 *= v
    while k < len(B):
        for j in range(k - 1, -1, -1):
            mu, D = gso(B); q = floor(mu[k][j] + F(1, 2))
            if q: B[k] = [a - q * c for a, c in zip(B[k], B[j])]
        mu, D = gso(B)
        if D[k] >= (DELTA - mu[k][k - 1] ** 2) * D[k - 1]: k += 1
        else: B[k], B[k - 1] = B[k - 1], B[k]; swaps += 1; k = max(k - 1, 1)
    return B, swaps, phi0

def is_lll(B):
    mu, D = gso(B)
    size = all(abs(mu[i][j]) <= F(1, 2) for i in range(len(B)) for j in range(i))
    lov = all(D[k] >= (DELTA - mu[k][k - 1] ** 2) * D[k - 1] for k in range(1, len(B)))
    return size and lov, mu, D

def lagrange(b1, b2):
    b1, b2 = list(b1), list(b2)
    if n2(b1) > n2(b2): b1, b2 = b2, b1
    while True:
        q = floor(F(dot(b1, b2), n2(b1)) + F(1, 2))
        b2 = [a - q * c for a, c in zip(b2, b1)]
        if n2(b2) < n2(b1): b1, b2 = b2, b1; continue
        break
    assert 2 * abs(dot(b1, b2)) <= n2(b1) <= n2(b2)
    return [b1, b2]

def relation_basis(x):
    """frozen basis of x^perp cap Z^r: saturated integer kernel (m2_first.int_kernel), then LLL (r = 4) or Lagrange (r = 3)"""
    E = M.int_kernel([list(x)], len(x))
    if len(x) == 3: R = lagrange(*E)
    elif len(x) == 4:
        R, _, _ = lll(E); ok, _, _ = is_lll(R); assert ok
    else: raise ValueError
    for m in R: assert any(m) and dot(m, x) == 0
    assert M.rank_exact(R) == len(x) - 1
    return R

def failure_ok(r, rho, b1):
    """frozen failure inequality: r = 4: 4 rho^2 ||b1||^2 <= 3/kappa_3^2 = 75;  r = 3 (ZR-D(3)): rho^2 ||b1||^2 <= 1"""
    if r == 4: return 4 * rho * rho * n2(b1) * KAPPA3 ** 2 <= 3, float(4 * rho * rho * n2(b1) / 75)
    return rho * rho * n2(b1) <= 1, float(rho * rho * n2(b1))

# ---------------- modes ----------------
def mode_lll(seed, count):
    rng = random.Random(seed); worst_kappa = 9.0; maxsw = 0; maxratio = 0.0; done = 0
    while done < count:
        sc = 10 ** rng.randint(1, 9); x = [rng.randint(-sc, sc) for _ in range(4)]
        g = 0
        for z in x: g = gcd(g, z)
        if g != 1: continue
        E = M.int_kernel([x], 4); R, sw, phi0 = lll(E); ok, mu, D = is_lll(R); assert ok
        assert gram_dets(R)[-1] == n2(x)                           # covolume^2 = ||x||^2 (x primitive, saturated)
        bound = log(phi0) / log(4 / 3) if phi0 > 1 else 0
        assert sw <= bound + 1e-9; maxsw = max(maxsw, sw); maxratio = max(maxratio, sw / bound if bound else 0)
        assert D[0] == n2(R[0]) and min(D) >= D[0] / 4                 # min D_ii >= ||b1||/2
        for _ in range(50):
            lam = [rng.randint(-50, 50) for _ in range(3)]
            if not any(lam): continue
            v = [sum(lam[q] * R[q][c] for q in range(3)) for c in range(4)]
            assert 25 * n2(v) >= n2(R[0]) * n2(lam)                  # kappa_3 = 1/5 (here for integer lam; proof: all real lam)
            worst_kappa = min(worst_kappa, math.sqrt(n2(v) / (n2(R[0]) * n2(lam))))
        done += 1
    print('LLL seed=%d: %d primitive x in Z^4 (|x| up to 1e9): exact LLL reduced (size, Lovasz 3/4) all; det^2 = |x|^2 all; '
          'min D >= |b1|/2 all; swaps max %d, max swaps/log_{4/3}(Phi0) = %.3f; kappa check 25|lam^T M|^2 >= |b1|^2|lam|^2 '
          'on %d lam: min observed ratio %.4f (frozen 1/5 = 0.2)' % (seed, count, maxsw, maxratio, 50 * count, worst_kappa))

def mode_stress(seed, count):
    rng = random.Random(seed)
    for r in (4, 3):
        fire = fail = 0; worst = 0.0
        while fire + fail < count:
            A = [[rng.randint(-3, 3) for _ in range(r)] for _ in range(5)]
            if not all(any(rw) for rw in A) or M.rank_exact(A) != r: continue
            th0, rho, L, _ = C.umn_r(A)
            sc = 10 ** rng.randint(1, 8); x = [rng.randint(-sc, sc) for _ in range(r)]
            g = 0
            for z in x: g = gcd(g, z)
            if g != 1: continue
            u = [abs(dot(a, x)) for a in A]
            if 0 in u: continue
            R = relation_basis(x); t, dist = C.zr_readout(x, th0, rho, R)
            if t is not None:
                fire += 1; assert t.numerator and M.ok_closed(u, t.numerator, t.denominator)
            else:
                fail += 1; ok, ratio = failure_ok(r, rho, R[0]); assert ok, ('ZR-D failure bound violated', A, x)
                worst = max(worst, ratio)
        print('STRESS seed=%d rank %d: %d (family, x), ZR fired %d, failed %d; on failure frozen inequality held in all; '
              'worst ratio to the bound %.4f (%s)' % (seed, r, count, fire, fail, worst,
              '4 rho^2 |b1|^2 / 75' if r == 4 else 'rho^2 |b1|^2 / 1'), flush=True)

def chain_noscan(u, A, x, log_):
    r = len(x)
    while r >= 3:
        th0, rho, L, tau = C.umn_r(A); R = relation_basis(x)
        t, dist = C.zr_readout(x, th0, rho, R)
        if t is not None:
            assert M.ok_closed(u, t.numerator, t.denominator)
            log_.append('rank %d: ZR(%s) fired, t=%d/%d' % (r, 'LLL' if r == 4 else 'Lagrange', t.numerator, t.denominator))
            STATS['fire'] += 1
            return t.numerator, t.denominator, 'ZR'
        b1 = R[0]; ok, ratio = failure_ok(r, rho, b1); assert ok
        STATS['fail'] += 1; STATS['worst%d' % r] = max(STATS.get('worst%d' % r, 0), ratio)
        log_.append('rank %d: ZR failed, b1=%s (|b1|_inf=%d, bound ratio %.3f) -> C3' % (r, b1, max(map(abs, b1)), ratio))
        g = 0
        for z in b1: g = gcd(g, z)
        assert g == 1                                               # basis vector of a saturated lattice
        B = M.int_kernel([b1], r); Bm = [[B[q][i] for q in range(r - 1)] for i in range(r)]
        A = [[sum(A[row][i] * Bm[i][q] for i in range(r)) for q in range(r - 1)] for row in range(5)]
        x = C.solve(A, u); r -= 1
        assert all(any(rw) for rw in A) and M.rank_exact(A) == r
    how, a_, D_, L = C.certify2(u, A, x)
    log_.append('rank 2: %s %d/%d' % (how, a_, D_))
    return a_, D_, how
STATS = dict(fire=0, fail=0)

def mode_chain(seed, per):
    C.chain = chain_noscan
    rng = random.Random(seed); out = {}
    for target in (2, 1):
        r = 5 - target; got = tries = 0
        while got < per and tries < 8000:
            tries += 1
            A0 = [[rng.randint(0, 3) for _ in range(r)] for _ in range(5)]
            x0 = [rng.randint(60, 1500) for _ in range(r)]
            u = sorted(dot(rw, x0) for rw in A0)
            if u[0] <= 0 or len(set(u)) < 5 or u[-1] <= 32: continue
            g = 0
            for v in u: g = gcd(g, v)
            if g != 1 or not M.entry(u)[0]: continue
            lv = M.lifts(u); dl = M.rank_exact(lv) if lv else 0
            if dl != target or not M.d_all_fail(u)[0]: continue
            log_, how = C.handle(u, dict(lifts=lv, dimL=dl))
            got += 1; out[(target, how)] = out.get((target, how), 0) + 1
            print('u=%s dimL=%d | %s' % (','.join(map(str, u)), dl, ' ; '.join(log_)), flush=True)
    print('NOSCAN-CHAIN seed=%d: R6 inputs certified by (dim L, route): %s; ZR fired %d, failed %d; worst failure ratio: '
          'rank 4 %.4f, rank 3 %.4f; C1 rational search 0, C2 order not used'
          % (seed, dict(sorted(out.items())), STATS['fire'], STATS['fail'], STATS.get('worst4', 0), STATS.get('worst3', 0)))

def mode_const():
    import numpy as np
    s2 = 1 / math.sqrt(2); W = np.diag([1, s2, 0.5]); best = 9; worstinv = 0; worstF = 0
    grid = np.linspace(-0.5, 0.5, 41)
    for a in grid:
        for b in grid:
            for c in grid:
                U = np.array([[1, a, b], [0, 1, c], [0, 0, 1]])
                best = min(best, np.linalg.svd(W @ U, compute_uv=False)[-1])
                Ui = np.linalg.inv(U); worstinv = max(worstinv, np.linalg.norm(Ui, 2)); worstF = max(worstF, np.linalg.norm(Ui))
    print('CONST (TEST, grid 41^3 over |mu| <= 1/2): min sigma_min(diag(1,2^-1/2,1/2) U) = %.4f; max ||U^-1||_2 = %.4f '
          '(proof bound sqrt(65)/4 = %.4f); max ||U^-1||_F = %.4f; 1/(2 max||U^-1||_2) = %.4f; 2/sqrt(65) = %.4f'
          % (best, worstinv, math.sqrt(65) / 4, worstF, 1 / (2 * worstinv), 2 / math.sqrt(65)))

if __name__ == '__main__':
    a = sys.argv[1:]
    {'lll': lambda: mode_lll(int(a[1]), int(a[2])), 'stress': lambda: mode_stress(int(a[1]), int(a[2])),
     'chain': lambda: mode_chain(int(a[1]), int(a[2])), 'const': mode_const}[a[0]]()
