"""PT019-Q130 (Hesper) g2cl7.py v3 = Q126 v2 (3bc20bcb...) with a CL7 domain check (dom7) at the chain_zr entry.
TEST harness.  --- Q111 docstring follows ---
PT019-Q111 (Hesper) g2cl7.py = Q058 g2.py (9be409f3...) with the W6 centre on the REAL CL7.a49_select
(cl7load v3.1, A49 package = Q109 poly45-v2 zip a67b381d..., poly45 a9ce1a4c...; see cl7bind.py); rank 2 via threefcl7 (W6 adapter
+ CL7.a49_select) and d4cl7 (pair phase, then CL7.c45_read). TEST harness.  --- Q058 docstring follows ---
PT019-Q058 (Opus, A02): G2 -- N = 7 ZR chain: rank 5 -> 4 -> 3 ZR levels joined to the signed rank-2 end (21L).  TEST harness.
Per level (rank r in {5,4,3}, six rows):
  centre   UMN-r(7) with deterministic Lemma W(7): w(tau) = sum tau^q e_q, tau <= 6(r-2); closed 1/6 time for the <= 5 distinct
           |l.w| through wrapper W6 (dedupe |v|, divide by gcd, pad with smallest missing positive integers to five values);
           exhaustive search stands in for A49-T01.  rho = 1/(42L).
  basis    exact LLL delta = 3/4 (r = 5: g1.relation_basis5, r = 4: zrd4 LLL), exact Lagrange (r = 3)
  ZR       chain6.zr_readout (2^(r-1) cosets, exact); output -> integer acceptance 7 min >= D and strict 7 min > D on all six speeds
  failure  frozen bounds: r=5 rho|b1|_2 <= 8 ; r=4 4 rho^2 |b1|_2^2 <= 75 ; r=3 rho|b1|_2 <= 1 ; then C3 along b1 (saturated kernel)
rank 2: threef.certify (UMN centre via A49-T01 stand-in, rho = 1/(42L), LR2-SQ if |x|_1 > 21L else d4.witness = C45 stand-in).
modes: chain SEED PER_DIM | stress SEED COUNT | edge SEED FAMILIES | w6 SEED COUNT"""
# PT019-Q210 (Hesper, A03) g2cl7_v4.py = frozen cl7chain_v4/g2cl7.py (9c0c4d1b...) with ONE line changed (umn_r7, frozen L61):
#  (V1) half-plane normal form unchanged: (s a, s b) with s = 1 iff b > 0 or (b == 0 and a > 0)  -> angle in [0, pi).
#  (V2) order key (0, 0) if b == 0 else (1, -(s a)/(s b)) in exact Fractions = the rational cross-product order
#       (n1 before n2 iff cross(n1, n2) > 0 on the half-plane); no float on the ordering path (frozen: atan2 ties for
#       |coords| >~ 2^53, Q209-A00 counterexamples Q = 2^55, 2^60, 2^100 -> AssertionError at L67).
#  (V3) tie rule for the same direction (equal key): row index k (unchanged secondary key).  All other lines byte-identical.
import sys, os, random, itertools, math
from fractions import Fraction as F
from math import gcd, floor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(1, '/workspace/work/pt019/q029/q099/frozen/q058')   # Q111: frozen Q058 modules (read-only)
import g7, umn, cl7bind as CLB
import d4cl7 as d4, threefcl7 as threef   # Q111: rebound copies
import chain6 as C6, zrd4 as Z, g1 as G1
import dom7 as DOM   # Q130: domain checks
M = Z.M
dot, n2 = Z.dot, Z.n2
ROWS = 6
STATS = dict(fire={5: 0, 4: 0, 3: 0}, fail={5: 0, 4: 0, 3: 0}, worst={5: 0.0, 4: 0.0, 3: 0.0}, tau=0)

def nrm(x):
    x = x - floor(x); return min(x, 1 - x)

def w6(vals):
    """wrapper W6 around the six-runner selector: |v| deduped, divided by g = gcd, padded to five distinct positive integers
    (smallest missing ones); the selector (stand-in: exhaustive closed 1/6 search) returns t'; t = t'/g"""
    S = sorted(set(abs(v) for v in vals)); assert S and S[0] > 0 and len(S) <= 5
    g = 0
    for s in S: g = gcd(g, s)
    S2 = [s // g for s in S]; c = 1
    while len(S2) < 5:
        if c not in S2: S2.append(c)
        c += 1
    S2.sort()
    _s = CLB.a49_w6(S2, 'w6'); a, D = _s.time.numerator, _s.time.denominator   # Q111: real CL7.a49_select (A49-T01, poly45 v2)
    assert all(6 * min(a * s % D, D - a * s % D) >= D for s in S2)
    t = F(a, D * g)
    assert all(nrm(t * v) >= F(1, 6) for v in vals)
    return t

def umn_r7(A):
    r = len(A[0]); rk = M.rank_exact
    i, j = next((i, j) for i, j in itertools.combinations(range(ROWS), 2) if rk([A[i], A[j]]) == 2)
    inP = [k for k in range(ROWS) if rk([A[i], A[j], A[k]]) == 2]
    def coords(l):
        for c1, c2 in itertools.combinations(range(r), 2):
            D = A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1]
            if D: return (F(l[c1] * A[j][c2] - l[c2] * A[j][c1], D), F(A[i][c1] * l[c2] - A[i][c2] * l[c1], D))
    reps = []
    for k in inP:
        a, b = coords(A[k]); s = 1 if (b > 0 or (b == 0 and a > 0)) else -1
        reps.append((((0, F(0)) if b == 0 else (1, F(-s * a) / (s * b))), k, s, (s * a, s * b)))   # Q210 (V2): exact key; was math.atan2(float(s * b), float(s * a))
    reps.sort(); lines = []
    for ang, k, s, ab in reps:
        if not lines or lines[-1][3][0] * ab[1] - lines[-1][3][1] * ab[0] != 0: lines.append((ang, k, s, ab))
    (_, k1, s1, _), (_, k2, s2, _) = lines[0], lines[1]
    m = [s1 * A[k1][c] + s2 * A[k2][c] for c in range(r)]
    assert all(rk([m, A[k]]) == 2 for k in range(ROWS))
    E = M.int_kernel([m], r)
    for tau in range(0, ROWS * (r - 2) + 1):                         # Lemma W(7)
        w = [sum(tau ** q * E[q][c] for q in range(len(E))) for c in range(r)]
        if all(dot(A[k], w) != 0 for k in range(ROWS)): break
    else: raise AssertionError('Lemma W(7) failed')
    STATS['tau'] = max(STATS['tau'], tau)
    v = [dot(A[k], w) for k in range(ROWS)]; assert abs(v[k1]) == abs(v[k2]) and len(set(map(abs, v))) <= 5
    t = w6(v); th = [t * c for c in w]
    L = max(sum(map(abs, A[k])) for k in range(ROWS)); rho = F(1, 42 * L)
    assert all(rho * sum(map(abs, A[k])) <= nrm(dot(A[k], th)) - F(1, 7) for k in range(ROWS))
    return th, rho, L

def rel_basis(x):
    return G1.relation_basis5(x)[0] if len(x) == 5 else Z.relation_basis(x)

def fail_bound(r, rho, b1):
    q = n2(b1)
    if r == 5: v = rho * rho * q / 64
    elif r == 4: v = 4 * rho * rho * q / 75
    else: v = rho * rho * q
    return v <= 1, float(v) ** 0.5

def accept_strict(u, a, D):
    return d4.ok(u, a, D) and all(7 * min(a * v % D, D - a * v % D) > D for v in u)

def chain_zr(u, A, x, log):
    r = len(x)
    DOM.check_Ax(u, A, x, r, 'chain_zr', True)          # Q130: entry domain check
    while r >= 3:
        th0, rho, L = umn_r7(A); R = rel_basis(x)
        t, dist = C6.zr_readout(x, th0, rho, R)
        if t is not None:
            a_, D_ = t.numerator, t.denominator
            assert accept_strict(u, a_, D_)
            STATS['fire'][r] += 1
            log.append('rank %d: ZR output %d/%d (7min>D on all six)' % (r, a_, D_))
            return a_, D_, 'ZR%d' % r
        b1 = R[0]; ok, ratio = fail_bound(r, rho, b1); assert ok
        STATS['fail'][r] += 1; STATS['worst'][r] = max(STATS['worst'][r], ratio)
        g = 0
        for z in b1: g = gcd(g, z)
        assert g == 1 and dot(b1, x) == 0
        B = M.int_kernel([b1], r); Bm = [[B[q][i] for q in range(r - 1)] for i in range(r)]
        A = [[sum(A[row][i] * Bm[i][q] for i in range(r)) for q in range(r - 1)] for row in range(ROWS)]
        x = C6.solve(A, u); r -= 1
        g = 0
        for z in x: g = gcd(g, z)
        assert g == 1 and all(any(rw) for rw in A) and M.rank_exact(A) == r
        log.append('rank %d: ZR failed, C3 along b1 (|b1|_inf=%d, bound ratio %.3f)' % (r + 1, max(map(abs, b1)), ratio))
    how, a_, D_, L = threef.certify(u, [tuple(rw) for rw in A], tuple(x))
    assert d4.ok(u, a_, D_)
    log.append('rank 2: %s %d/%d (|x|_1=%d, 21L=%d)' % (how, a_, D_, abs(x[0]) + abs(x[1]), 21 * L))
    return a_, D_, how

def mode_chain(seed, per):
    rng = random.Random(seed); out = {}
    for target in (3, 2, 1):
        r = 6 - target; got = tries = 0
        while got < per and tries < 6000:
            tries += 1
            A0 = [[rng.randint(0, 3) for _ in range(r)] for _ in range(6)]
            x0 = [rng.randint(100, 2000) for _ in range(r)]
            u = sorted(dot(rw, x0) for rw in A0)
            if u[0] <= 0 or len(set(u)) < 6 or u[-1] <= 32: continue
            g = 0
            for v in u: g = gcd(g, v)
            if g != 1 or not g7.entry(u): continue
            lv = g7.lifts(u)
            if (g7.rank(list(lv)) if lv else 0) != target or not g7.d_fails_all(u): continue
            Bl = g7.basis_rows(list(lv)); K = g7.int_kernel(Bl, 6)
            A = [[K[q][i] for q in range(r)] for i in range(6)]; x = C6.solve(A, u)
            log = []; a_, D_, how = chain_zr(u, A, x, log)
            got += 1; out[(target, how)] = out.get((target, how), 0) + 1
            print('u=%s dimL=%d | %s' % (','.join(map(str, u)), target, ' ; '.join(log)), flush=True)
    print('CHAIN7-ZR seed=%d: R7 inputs certified by (dim L, route): %s' % (seed, dict(sorted(out.items()))))
    print('ZR output by rank %s; failures by rank %s; worst failure ratio to frozen bound %s; max tau (Lemma W(7)) %d; '
          'C1 rational search 0, C2 not used' % (STATS['fire'], STATS['fail'],
          {k: round(v, 4) for k, v in STATS['worst'].items()}, STATS['tau']))

def mode_stress(seed, count):
    rng = random.Random(seed)
    for r in (5, 4, 3):
        fire = fail = 0; worst = 0.0
        while fire + fail < count:
            A = [[rng.randint(-3, 3) for _ in range(r)] for _ in range(6)]
            if not all(any(rw) for rw in A) or M.rank_exact(A) != r: continue
            sc = 10 ** rng.randint(1, 9); x = [rng.randint(-sc, sc) for _ in range(r)]
            g = 0
            for z in x: g = gcd(g, z)
            if g != 1: continue
            u = [abs(dot(a, x)) for a in A]
            if 0 in u: continue
            th0, rho, L = umn_r7(A); R = rel_basis(x)
            t, dist = C6.zr_readout(x, th0, rho, R)
            if t is not None:
                fire += 1; assert t.numerator and accept_strict(u, t.numerator, t.denominator)
            else:
                fail += 1; ok, ratio = fail_bound(r, rho, R[0]); assert ok; worst = max(worst, ratio)
        print('STRESS7 seed=%d rank %d: %d (six-row family, primitive x up to 1e9), rho = 1/(42L): ZR output %d (all strict, '
              '7 min > D on six speeds); failed %d (frozen bound held in all; worst ratio %.4f)'
              % (seed, r, count, fire, fail, worst), flush=True)

def mode_edge(seed, fams):
    rng = random.Random(seed); tot = {}
    done = 0
    while done < fams:
        while True:
            A = [(rng.randint(-1, 3), rng.randint(0, 3)) for _ in range(6)]
            if all(a or b for a, b in A) and len(set(A)) == 6 and M.rank_exact([list(a) for a in A]) == 2: break
        before = sum(tot.values())
        L = max(abs(a) + abs(b) for a, b in A); T = 21 * L
        for X in (T - 1, T, T + 1):
            for s in range(-X, X + 1):
                for sg in (1, -1):
                    p = sg * (X - abs(s))
                    if p == 0 and sg == -1: continue
                    if gcd(s, p) != 1: continue
                    u = [a * s + b * p for a, b in A]
                    if min(u) <= 0 or len(set(u)) < 6: continue
                    how, a_, D_, _ = threef.certify(sorted(u), sorted(A, key=lambda ab: ab[0] * s + ab[1] * p), (s, p))
                    tot[(X - T, how)] = tot.get((X - T, how), 0) + 1
        if sum(tot.values()) > before: done += 1
    for (dx, how) in tot: assert (how == 'LR2-SQ') == (dx > 0)
    print('EDGE7 seed=%d families=%d: (|x|_1 - 21L, route) counts %s; LR2-SQ only strictly above 21L, equality layer to the '
          'finite table; all accepted (7 min >= D)' % (seed, fams, dict(sorted(tot.items()))))

def mode_w6(seed, count):
    rng = random.Random(seed); n = 0
    for _ in range(count):
        k = rng.randint(1, 5); vals = [rng.choice([-1, 1]) * rng.randint(1, 60) * rng.choice([1, 1, 2, 3, 6]) for _ in range(6)]
        vals = vals[:6]
        if len(set(abs(v) for v in vals)) > 5: vals[5] = vals[0]
        w6(vals); n += 1
    print('W6 seed=%d: %d random six-value inputs (<= 5 distinct |v|, signs, common factors, repeats): wrapper output satisfies '
          '||v t|| >= 1/6 for all six in all' % (seed, n))

if __name__ == '__main__':
    a = sys.argv[1:]
    {'chain': mode_chain, 'stress': mode_stress, 'edge': mode_edge, 'w6': mode_w6}[a[0]](int(a[1]), int(a[2]))
