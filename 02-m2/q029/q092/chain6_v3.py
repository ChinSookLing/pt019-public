"""PT019-Q092 (Hesper, A03) chain6_v3.py = Q089 chain6_v2.py (743007ec...) with the F5-centre stand-in replaced:
every f5_time call (certify2 rank 2, umn_r each rank >= 3 layer, zr_stress rank 2) now calls the frozen F5-INT centre
(PT008-TFN-F5-INT-v1.0, zip 66e2cfc7..., f5int.py 8ac56bce...; Q065-A00 item 1) through cl7load v3.1
CL7(with_f5=True).f5_centre, instead of umn.lrc_time (unbounded D = 2, 3, ... scan with c = 1..D-1). Before each call the
F5-INT domain of the signed statement is checked (nonzero integers, 1 <= #distinct |v| <= 4); an out-of-domain call is
recorded and NOT sent (no fallback). k_C2 calls are recorded with the IDEA bound k* (Q092 sec 4). TEST harness.
--- Q089 docstring follows ---
PT019-Q089 (Hesper, A03) chain6_v2.py = Q049 chain6.py (53a9bfe5...) with ONE entry changed (Q049 sec 4 regression,
Q088-A00): certify2 rank-2 sub-threshold branch (|x|_1 <= 15L) calls the frozen A49-T01 selector.select (43310791...),
loaded through cl7load v3.1 (7272416b...), instead of the stand-in m2_first.witness (pair denominators + D=2..10^6-1 scan).
Every output additionally passes the closed integer check 6*min(r, D-r) >= D, r = a*v mod D (CHECK6). TEST harness.
--- original Q049 docstring follows ---
PT019-Q049 (Opus, A02): N = 6 frozen residual R_6 = E_6 and not (d) on all 10 pairs -- composite chain, TEST harness.
Frozen: tfn_sr.py v1.1 (548ef333...), b14_rank2_boundary_v12.py (45e0ceb3...) via m2_first.py (sha checked at import).
n = 5 speeds, H = k_sharp(6) = 4, L1 bounds |h_5| <= 15, |h|_inf <= 19.

 dim L = 0     E0(6): from E_6 on a max-speed pair (i,5) build y in S_i from the folded relation -> nonzero lift   (check e0)
 dim L = 1, 2  G(6)-r dispatch -> rank r = 5 - dim L in {4, 3} saturated kernel, u = A x
               CL6: UMN-r centre theta0 = t w (t: closed 1/5 time for the <= 4 distinct |l.w|; exhaustive search stands in
               for F5), cube rho' = 1/(30 L); C2 order k certified in exact integers; ZR readout attempt (IDEA, sec 7);
               else C3 descent along a short relation (pairwise-reduced kernel basis of x), rank r-1; repeat to rank 2
 dim L = 3     G(6) (Q009) dispatch -> rank 2
 dim L = 4     K1(6): ||g||_2 <= 634^2 checked; R12(6): drop one of 4 independent lifts -> rank-2 auxiliary key (in K_th(6))
 rank 2        UMN centre (F5 stand-in), rho = 1/(30 L); LR2-SQ if |x|_1 > 15 L, else table witness via
               [Q089: A49-T01 selector.select via cl7load v3.1; the Q049 stand-in m2_first.witness is no longer called]
Integer acceptance 6*min(a u mod D, D - a u mod D) >= D at the end of every path.
usage: chain6.py sample SEED PER_DIM | chain6.py sample-signed SEED PER_DIM (ZR off: signed C1-C3 path only) | chain6.py e0 SEED COUNT | chain6.py edge SEED FAMILIES"""
import sys, os, random, itertools, math, hashlib
from fractions import Fraction as F
from math import gcd, floor, comb
HERE = os.path.dirname(os.path.abspath(__file__))
Q049 = os.path.join(HERE, 'q049')                     # Q049 ZIP 49aba8da... unpacked unchanged (SHA256SUMS -c)
sys.path.insert(0, Q049)
import m2_first as M          # pins the frozen sources (witness is NOT used here)
import umn
CL7DIR = '/workspace/work/pt019/q029/g3/q067v3'
CL7PIN = '7272416bc0803fcafe5806f757817b9d84b4513d3858443b2739d9b4261ef4b0'   # cl7load v3.1
assert hashlib.sha256(open(os.path.join(CL7DIR, 'cl7load.py'), 'rb').read()).hexdigest() == CL7PIN, 'cl7load changed'
sys.path.insert(0, CL7DIR)
import cl7load
CL = cl7load.CL7(with_f5=True)   # Q092: + F5-INT; CL7 loader rule: full SHA + zip-member check + AST gate + capability proxies, identity re-check
A49TAB = []                   # (u, a, D, branch) for every sub-threshold call
A49FAIL = []                  # (u, repr(exception))
CHK = dict(ok=0, bad=0)
F5TAB = []                    # Q092: (site, v, branch, d, a, strict) for every F5-INT centre call
F5OOD = []                    # Q092: (site, v, reason) calls outside the F5-INT signed domain (not sent)
F5FAIL = []                   # Q092: (site, v, repr(exception))
KC2 = []                      # Q092: (r, rho denominator, k returned, IDEA bound k*)
CHK5 = dict(ok=0, bad=0)

class F5Fail(Exception):
    pass

def check6(u, a, D):
    """closed integer acceptance, written out independently: 0<a<D and 6*min(r, D-r) >= D, r = a*v mod D"""
    good = 0 < a < D and all(6 * min(a * v % D, D - a * v % D) >= D for v in u)
    CHK['ok' if good else 'bad'] += 1
    return good

class A49Fail(Exception):
    pass

N, n, H = 6, 5, 4
HN, HI = H * (n - 1) - 1, n * H - 1          # 15, 19
K1BOUND = 3 * H * H + HI * HI + HN * HN     # 634: max squared norm of a lift
USE_ZR = True
STATS = dict(zr_try=0, zr_fire=0, zr_fail=0, zr_fail_ratio=[], c1_hit=0, descents=0)

def nrm(x):
    x = x - floor(x); return min(x, 1 - x)

def dot(a, b): return sum(p * q for p, q in zip(a, b))

def solve(A, u):
    r = len(A[0]); Mx = [[F(A[i][j]) for j in range(r)] + [F(u[i])] for i in range(len(A))]
    piv = []; row = 0
    for c in range(r):
        p = next((i for i in range(row, len(Mx)) if Mx[i][c] != 0), None)
        if p is None: continue
        Mx[row], Mx[p] = Mx[p], Mx[row]
        for i in range(len(Mx)):
            if i != row and Mx[i][c] != 0:
                f = Mx[i][c] / Mx[row][c]; Mx[i] = [a - f * b for a, b in zip(Mx[i], Mx[row])]
        piv.append(c); row += 1
    assert len(piv) == r
    x = [Mx[k][r] / Mx[k][c] for k, c in enumerate(piv)]
    assert all(v.denominator == 1 for v in x); x = [int(v) for v in x]
    assert [dot(A[i], x) for i in range(len(A))] == list(u)
    return x

# ---------------- E0(6) ----------------
def folded_relation(u, i):
    """pair (i, 5): folded deduplicated rows over l != 5 (tfn_sr.fold), a nonzero c in [-4,4]^rows with c.rows = 0 mod d"""
    d, rows = M.SR.fold(u, i, n - 1)
    for c in itertools.product(range(-H, H + 1), repeat=len(rows)):
        if any(c) and dot(c, rows) % d == 0: return d, rows, c
    return d, rows, None

def e0_lift(u, i):
    d, rows, c = folded_relation(u, i)
    assert c is not None                       # E_6 holds on this pair
    y = [0] * (n - 1); used = set()
    for l in range(n - 1):
        x = u[l] % d; f = min(x, d - x); t = rows.index(f)
        if t in used: continue
        used.add(t); y[l] = c[t] if x == f else -c[t]
    assert any(y) and dot(y, u[:-1]) % d == 0 and max(map(abs, y)) <= H
    S = dot(y, u[:-1]); q = S // d; h = list(y) + [-q]; h[i] -= q
    assert dot(h, u) == 0 and any(h) and abs(h[-1]) <= HN and max(map(abs, h)) <= HI
    return tuple(h)

# ---------------- rank-2 endpoint ----------------
def f5_time(v, site):
    """Q092: closed 1/5 time from the frozen F5-INT centre (cl7load v3.1 CL7.f5_centre). Signed domain (F5(int), PT008
    F5-INT card sec 2): nonzero integers c_1..c_r, 1 <= r <= 4, after abs + dedupe (step 1 of the proof). Checked here."""
    v = list(v); k = len(set(abs(x) for x in v))
    why = None
    if not all(type(x) is int for x in v): why = 'non-int entry'
    elif any(x == 0 for x in v): why = 'zero entry'
    elif not 1 <= k <= 4: why = '#distinct |v| = %d' % k
    if why:
        F5OOD.append((site, tuple(v), why)); raise F5Fail('F5-INT out of domain at %s: v=%s (%s)' % (site, v, why))
    try:
        br, d, a, strict, qs = CL.f5_centre(v)            # wrapper: 5*min>=d on |v| (cl7load _cert)
    except Exception as e:
        F5FAIL.append((site, tuple(v), repr(e))); raise F5Fail('F5-INT failed/raised at %s on v=%s: %r' % (site, v, e))
    good = 0 < a < d and all(5 * min(a * abs(x) % d, d - a * abs(x) % d) >= d for x in v)
    CHK5['ok' if good else 'bad'] += 1
    F5TAB.append((site, tuple(v), br, d, a, strict))
    return F(a, d)

def certify2(u, A, x):
    A = [tuple(r) for r in A]
    w, v = umn.construct(A); assert len(set(map(abs, v))) <= 4
    t = f5_time(v, 'certify2'); th = (t * w[0], t * w[1])
    L = max(abs(a) + abs(b) for a, b in A); rho = F(1, 30 * L)
    assert all(rho * (abs(a) + abs(b)) <= nrm(a * th[0] + b * th[1]) - F(1, 6) for a, b in A)
    if abs(x[0]) + abs(x[1]) > 15 * L:
        tt = M.lr2sq_time(th, rho, x[0], x[1]); a_, D_ = tt.numerator, tt.denominator; how = 'LR2-SQ'
    else:
        try:
            r = CL.a49_select(tuple(u))                    # wrapper: return type pinned + 6*min>=D on |u|
        except Exception as e:
            A49FAIL.append((tuple(u), repr(e))); raise A49Fail('A49 select failed/raised on u=%s: %r' % (u, e))
        a_, D_ = r.time.numerator, r.time.denominator; how = 'table'
        A49TAB.append((tuple(u), a_, D_, r.branch))
    assert M.ok_closed(u, a_, D_) and check6(u, a_, D_)
    return how, a_, D_, L

# ---------------- UMN-r centre (rank r >= 3) ----------------
def umn_r(A):
    r = len(A[0]); rk = M.rank_exact
    i, j = next((i, j) for i, j in itertools.combinations(range(n), 2) if rk([A[i], A[j]]) == 2)
    inP = [k for k in range(n) if rk([A[i], A[j], A[k]]) == 2]
    def coords(l):
        for c1, c2 in itertools.combinations(range(r), 2):
            D = A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1]
            if D: return (F(l[c1] * A[j][c2] - l[c2] * A[j][c1], D), F(A[i][c1] * l[c2] - A[i][c2] * l[c1], D))
    reps = []
    for k in inP:
        a, b = coords(A[k]); s = 1 if (b > 0 or (b == 0 and a > 0)) else -1
        reps.append((math.atan2(float(s * b), float(s * a)), k, s, (s * a, s * b)))
    reps.sort(); lines = []
    for ang, k, s, ab in reps:
        if not lines or lines[-1][3][0] * ab[1] - lines[-1][3][1] * ab[0] != 0: lines.append((ang, k, s, ab))
    (_, k1, s1, _), (_, k2, s2, _) = lines[0], lines[1]
    m = [s1 * A[k1][c] + s2 * A[k2][c] for c in range(r)]
    assert all(rk([m, A[k]]) == 2 for k in range(n))
    E = M.int_kernel([m], r)
    # deterministic w = sum_q tau^q e_q: each l_k.w is a nonzero polynomial in tau of degree <= r-2 -> <= 5(r-2) bad tau
    for tau in range(0, 5 * (r - 2) + 1):
        w = [sum(tau ** q * E[q][c] for q in range(len(E))) for c in range(r)]
        if all(dot(A[k], w) != 0 for k in range(n)): break
    else: raise AssertionError('polynomial choice failed')
    v = [dot(A[k], w) for k in range(n)]; assert abs(v[k1]) == abs(v[k2]) and len(set(map(abs, v))) <= 4
    t = f5_time(v, 'umn_r%d' % r); th = [t * c for c in w]
    L = max(sum(map(abs, A[k])) for k in range(n)); rho = F(1, 30 * L)
    assert all(rho * sum(map(abs, A[k])) <= nrm(dot(A[k], th)) - F(1, 6) for k in range(n))
    return th, rho, L, tau

def k_C2(r, rho):
    """B1-15 C2 with rho = p/q: smallest certified k with q^(2k) > r(2k+1)(q^2-4p^2)^k.  Float only PROPOSES k; the
    certificate is exact: (1+a)^k >= sum_{j<=J} C(k,j) a^j with a = 4p^2/(q^2-4p^2), compared in Fractions."""
    p, q = rho.numerator, rho.denominator; a = F(4 * p * p, q * q - 4 * p * p)
    k = 1
    while not (k * math.log1p(float(a)) > math.log(r * (2 * k + 1)) + 1e-9): k = max(k + 1, int(k * 1.2))
    while True:
        s = F(0); term = F(1)
        for j in range(0, 80):
            if j: term = term * (k - j + 1) / j * a
            s += term
            if s > r * (2 * k + 1): return k
        k = int(k * 1.1) + 1

def k_star(r, rho):
    """Q092 IDEA bound for the C2 order (not signed): b = 4 rho^2 <= ln(1+a) (a = 4p^2/(q^2-4p^2)); with ln y <= y/e,
    k b > ln(3 r k) holds once k b >= ln(3r/b) / (1 - 1/e); 1/(1-1/e) < 1.6. So the C2 inequality holds at
    k* = floor(1.6 ln(3r/b) / b) + 1 (assumes 2k+1 <= 3k, i.e. k >= 1)."""
    b = 4 * rho * rho
    return int(F(16, 10) * F(math.log(3 * r / float(b))) / b) + 1

def k_C2_rec(r, rho):
    k = k_C2(r, rho); KC2.append((r, rho.denominator, k, k_star(r, rho))); return k

def reduced_relations(x):
    E = [list(e) for e in M.int_kernel([list(x)], len(x))]
    n2 = lambda v: sum(c * c for c in v); changed = True
    while changed:
        changed = False
        for i in range(len(E)):
            for j in range(len(E)):
                if i == j: continue
                qq = round(F(dot(E[i], E[j]), n2(E[j])))
                if qq:
                    c = [p - qq * s for p, s in zip(E[i], E[j])]
                    if n2(c) < n2(E[i]): E[i] = c; changed = True
    for m in E: assert any(m) and dot(m, x) == 0
    return sorted(E, key=lambda v: (sum(map(abs, v)), v))

def ext_unit(x):
    """integer y with y.x = 1 (x primitive), by iterated extended Euclid"""
    y = [0] * len(x); g = 0; coef = []
    for i, xi in enumerate(x):
        if g == 0: g = abs(xi); y = [0] * len(x); y[i] = 1 if xi >= 0 else -1; continue
        a, b = g, xi; s0, s1, t0, t1 = 1, 0, 0, 1
        while b: qq = a // b; a, b = b, a - qq * b; s0, s1 = s1, s0 - qq * s1; t0, t1 = t1, t0 - qq * t1
        if a < 0: a, s0, t0 = -a, -s0, -t0
        y = [s0 * c for c in y]; y[i] += t0; g = a
    assert g == 1 and dot(y, x) == 1
    return y

def zr_readout(x, th0, rho, Mrel):
    """IDEA (sec 7): theta in R x + Z^r  <=>  Mrel.theta in Z^(r-1).  Try the <= 2^(r-1) integer vectors k around Mrel.theta0
    (floor/ceil per coordinate); on each coset line theta_k + s x minimise |theta - theta0|_inf exactly over s (1-D, convex,
    piecewise linear); accept if < rho.  Then t = y.theta mod 1 with y.x = 1.  No denominator search."""
    r = len(x); target = [dot(m, th0) for m in Mrel]
    J = next(J for J in itertools.combinations(range(r), r - 1) if M.rank_exact([[m[c] for c in J] for m in Mrel]) == r - 1)
    best = None
    for k in itertools.product(*[(floor(z), floor(z) + 1) for z in target]):
        # particular solution theta_k with support J
        aug = [[F(m[c]) for c in J] + [F(kk)] for m, kk in zip(Mrel, k)]
        for c in range(r - 1):
            p = next(i for i in range(c, r - 1) if aug[i][c] != 0); aug[c], aug[p] = aug[p], aug[c]
            for i in range(r - 1):
                if i != c and aug[i][c] != 0:
                    f = aug[i][c] / aug[c][c]; aug[i] = [a - f * b for a, b in zip(aug[i], aug[c])]
        thk = [F(0)] * r
        for c, col in enumerate(J): thk[col] = aug[c][r - 1] / aug[c][c]
        a0 = [thk[c] - th0[c] for c in range(r)]
        cand = {F(0)}
        for i, j in itertools.combinations(range(r), 2):
            for sg in (1, -1):
                den = x[i] - sg * x[j]
                if den: cand.add(F(sg * a0[j] - a0[i], den))
        for i in range(r):
            if x[i]: cand.add(F(-a0[i], x[i]))
        for s in cand:
            dlt = max(abs(a0[c] + s * x[c]) for c in range(r))
            if best is None or dlt < best[0]: best = (dlt, [thk[c] + s * x[c] for c in range(r)])
    if best[0] < rho:
        th = best[1]; y = ext_unit(x); t = dot(y, th); t -= floor(t)
        assert all((t * x[c] - th[c]).denominator == 1 for c in range(r))
        return t, best[0]
    return None, best[0]

def chain(u, A, x, log):
    r = len(x)
    while r >= 3:
        th0, rho, L, tau = umn_r(A); k = k_C2_rec(r, rho); Mrel = reduced_relations(x)
        STATS['zr_try'] += 1
        t, dist = zr_readout(x, th0, rho, Mrel) if USE_ZR else (None, F(-1))
        b1 = Mrel[0]; h1 = max(map(abs, b1))
        if t is not None:
            STATS['zr_fire'] += 1
            assert M.ok_closed(u, t.numerator, t.denominator) and check6(u, t.numerator, t.denominator)
            log.append('rank %d: ZR readout fired (dist %.3g < rho=1/%d), t=%d/%d' % (r, float(dist), rho.denominator, t.numerator, t.denominator))
            return t.numerator, t.denominator, 'ZR'
        STATS['zr_fail'] += 1; STATS['zr_fail_ratio'].append(float(rho * sum(map(abs, b1))))
        log.append('rank %d: UMN-r rho=1/%d (tau=%d) k(C2)=%d; ZR failed (dist %.3g); shortest reduced relation |b1|_inf=%d, rho|b1|_1=%.3g'
                   % (r, rho.denominator, tau, k, float(dist), h1, float(rho * sum(map(abs, b1)))))
        if h1 > k: raise SystemExit('C1 hit branch: no relation of height <= k found by reduction (not reached in this TEST)')
        c = list(b1); g = 0
        for z in c: g = gcd(g, z)
        c = [z // g for z in c]
        B = M.int_kernel([c], r); Bm = [[B[q][i] for q in range(r - 1)] for i in range(r)]
        A = [[sum(A[row][i] * Bm[i][q] for i in range(r)) for q in range(r - 1)] for row in range(n)]
        x = solve(A, u); r -= 1; STATS['descents'] += 1
        g = 0
        for z in x: g = gcd(g, z)
        assert g == 1 and all(any(rw) for rw in A) and M.rank_exact(A) == r
    how, a_, D_, L = certify2(u, A, x)
    log.append('rank 2: %s witness %d/%d (L=%d |x|_1=%d 15L=%d)' % (how, a_, D_, L, abs(x[0]) + abs(x[1]), 15 * L))
    return a_, D_, how

# ---------------- dispatch for every dim L ----------------
def handle(u, cl):
    lv = cl['lifts']; d = cl['dimL']; log = []
    if d == 0: raise AssertionError('E0(6) violated: %s' % u)
    if d == 4:
        g = 0
        for v in u: g = gcd(g, v)
        assert sum(v * v for v in u) // (g * g) <= K1BOUND ** 4                   # K1(6): ||g||_2 <= 634^2
        Bl = M.basis_rows(lv); assert len(Bl) == 4
        res = []
        for drop in range(4):
            three = [b for q, b in enumerate(Bl) if q != drop]
            Kk = M.int_kernel(three, n); A = [[Kk[q][i] for q in range(2)] for i in range(n)]; x = solve(A, u)
            how, a_, D_, L = certify2(u, A, x); res.append(how)
            assert M.ok_closed(u, a_, D_)
        log.append('dim 4: K1 ok (|g|^2=%d <= 634^4); R12 four drops: %s' % (sum(v * v for v in u) // (g * g), ','.join(res)))
        return log, res[-1]
    Bl = M.basis_rows(lv); r = n - d
    Kk = M.int_kernel(Bl, n); A = [[Kk[q][i] for q in range(r)] for i in range(n)]; x = solve(A, u)
    a_, D_, how = chain(u, A, x, log)
    assert M.ok_closed(u, a_, D_) and check6(u, a_, D_)
    return log, how

def sample(seed, per):
    rng = random.Random(seed); out = {}; e0n = 0
    for target in (4, 3, 2, 1):
        r = n - target; got = tries = 0
        while got < per and tries < 6000:
            tries += 1
            if r == 1:
                u = sorted(rng.sample(range(33, 400), 5))
            else:
                A0 = [[rng.randint(0, 3) for _ in range(r)] for _ in range(n)]
                x0 = [rng.randint(60, 1500) for _ in range(r)]
                u = sorted(dot(rw, x0) for rw in A0)
            if u[0] <= 0 or len(set(u)) < 5 or u[-1] <= 32: continue
            g = 0
            for v in u: g = gcd(g, v)
            if g != 1: continue
            e, _ = M.entry(u)
            if not e: continue
            lv = M.lifts(u); dl = M.rank_exact(lv) if lv else 0
            h = e0_lift(u, 0); assert h in set(lv); e0n += 1                    # E0(6) constructive check
            if dl != target: continue
            df, _ = M.d_all_fail(u)
            if not df: continue
            try:
                log, how = handle(u, dict(lifts=lv, dimL=dl))
            except A49Fail as e:
                log, how = ['A49FAIL %s' % e], 'A49FAIL'
            except F5Fail as e:
                log, how = ['F5FAIL %s' % e], 'F5FAIL'
            got += 1; out[(target, how)] = out.get((target, how), 0) + 1
            print('u=%s dimL=%d | %s' % (','.join(map(str, u)), dl, ' ; '.join(log)), flush=True)
    print('CHAIN6 seed=%d: R6 inputs certified, by (dim L, final route): %s' % (seed, dict(sorted(out.items()))))
    print('E0(6) constructive lift checked on %d E_6 inputs (pair (1,5)), all nonzero and in L(u)' % e0n)
    fr = STATS['zr_fail_ratio']
    print('ZR (IDEA): tried %d, fired %d, failed %d; on failure rho*|b1|_1 max %.4g; descents %d'
          % (STATS['zr_try'], STATS['zr_fire'], STATS['zr_fail'], max(fr) if fr else float('nan'), STATS['descents']))
    a49_summary()

def a49_summary():
    br = {}
    for _, _, _, b in A49TAB: br[b] = br.get(b, 0) + 1
    print('Q089 A49: sub-threshold calls %d (distinct u %d), A49 branches %s, A49 fail/raise %d; CHECK6 pass %d fail %d'
          % (len(A49TAB), len({t[0] for t in A49TAB}), dict(sorted(br.items())), len(A49FAIL), CHK['ok'], CHK['bad']))
    for u, e in A49FAIL: print('Q089 A49FAIL u=%s %s' % (','.join(map(str, u)), e))
    f5_summary()
    tsv = os.environ.get('Q089_TSV')
    if tsv:
        with open(tsv, 'w') as f:
            for u, a_, D_, b in A49TAB: f.write('%s\t%d\t%d\t%s\n' % (','.join(map(str, u)), a_, D_, b))

def f5_summary():
    site = {}; br = {}; ks = {}
    for s_, v, b, d, a, st in F5TAB:
        site[s_] = site.get(s_, 0) + 1; br[b] = br.get(b, 0) + 1
        k = len(set(map(abs, v))); ks[k] = ks.get(k, 0) + 1
    maxd = max((t[3] for t in F5TAB), default=0); nstrict = sum(1 for t in F5TAB if t[5])
    print('Q092 F5: F5-INT centre calls %d (distinct v %d), by site %s, branches %s, #distinct|v| %s, strict %d, max d %d; '
          'out-of-domain %d, fail/raise %d; CHECK5 pass %d fail %d'
          % (len(F5TAB), len({tuple(sorted(set(map(abs, t[1])))) for t in F5TAB}), dict(sorted(site.items())),
             dict(sorted(br.items())), dict(sorted(ks.items())), nstrict, maxd, len(F5OOD), len(F5FAIL), CHK5['ok'], CHK5['bad']))
    for s_, v, why in F5OOD: print('Q092 F5OOD %s v=%s %s' % (s_, ','.join(map(str, v)), why))
    for s_, v, e in F5FAIL: print('Q092 F5FAIL %s v=%s %s' % (s_, ','.join(map(str, v)), e))
    if KC2:
        over = sum(1 for t in KC2 if t[2] > t[3])
        print('Q092 kC2: calls %d, k range %d..%d, k*/k range %.3f..%.3f, k > k* (IDEA bound violated) %d'
              % (len(KC2), min(t[2] for t in KC2), max(t[2] for t in KC2), min(t[3] / t[2] for t in KC2),
                 max(t[3] / t[2] for t in KC2), over))
    tsv = os.environ.get('Q092_F5TSV')
    if tsv:
        with open(tsv, 'w') as f:
            for s_, v, b, d, a, st in F5TAB: f.write('%s\t%s\t%d\t%d\t%s\t%s\n' % (s_, ','.join(map(str, v)), a, d, b, 'strict' if st else 'closed'))
    tsv = os.environ.get('Q092_KTSV')
    if tsv:
        with open(tsv, 'w') as f:
            for t in KC2: f.write('%d\t%d\t%d\t%d\n' % t)

def e0(seed, count):
    """E0(6) on random E_6 inputs (not restricted to R_6): for every max-speed pair (i,5) the folded relation lifts"""
    rng = random.Random(seed); done = zero = 0
    while done < count:
        u = sorted(rng.sample(range(1, 3000), 5))
        e, _ = M.entry(u)
        if not e: continue
        lv = set(M.lifts(u))
        for i in range(n - 1): assert e0_lift(u, i) in lv
        done += 1
    print('E0(6) TEST seed=%d: %d random E_6 inputs, all 4 max-speed pairs give a nonzero lift in L(u); dim L = 0 never' % (seed, done))

def edge(seed, fams):
    """rank-2 threshold regression: random rank-2 five-row families; members with |x|_1 in {15L-1, 15L, 15L+1, 15L+2}
    in the open positive cone: LR2-SQ is used only for |x|_1 > 15L; the equality layer goes to the table; all accepted."""
    rng = random.Random(seed); tot = {}
    for _ in range(fams):
        while True:
            A = [(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in range(n)]
            if all(a or b for a, b in A) and M.rank_exact([list(a) for a in A]) == 2: break
        L = max(abs(a) + abs(b) for a, b in A); T = 15 * L
        for X in (T - 1, T, T + 1, T + 2):
            for s in range(-X, X + 1):
                for sg in (1, -1):
                    p = sg * (X - abs(s))
                    if gcd(s, p) != 1: continue
                    u = [a * s + b * p for a, b in A]
                    if min(u) <= 0 or len(set(u)) < 5: continue
                    u = sorted(u)
                    try:
                        how, a_, D_, _ = certify2(u, A_sorted(A, s, p), (s, p))
                    except A49Fail:
                        how = 'A49FAIL'
                    except F5Fail:
                        how = 'F5FAIL'
                    tot[(X - T, how)] = tot.get((X - T, how), 0) + 1
    for (dx, how), c in sorted(tot.items()):
        assert how in ('A49FAIL', 'F5FAIL') or (how == 'LR2-SQ') == (dx > 0)
    print('EDGE seed=%d families=%d: |x|_1 - 15L -> route counts %s (LR2-SQ only above, equality layer to table, all accepted)'
          % (seed, fams, dict(sorted(tot.items()))))
    a49_summary()

def A_sorted(A, s, p):
    return sorted(A, key=lambda ab: ab[0] * s + ab[1] * p)

def zr_stress(seed, per):
    """IDEA TEST for ZR on random families (rank 2, 3, 4; five nonzero rows; entries in [-3,3]) and random primitive x.
    Records: fire rate; on failure the value rho*|b1|_1 (b1 = shortest reduced relation); rank 2: LR2-SQ condition => ZR fires."""
    rng = random.Random(seed)
    for r in (2, 3, 4):
        fire = fail = imp_bad = 0; worst = 0.0
        while fire + fail < per:
            A = [[rng.randint(-3, 3) for _ in range(r)] for _ in range(n)]
            if not all(any(rw) for rw in A) or M.rank_exact(A) != r: continue
            try:
                if r == 2:
                    w, v = umn.construct([tuple(a) for a in A]); t0 = f5_time(v, 'zr_stress2'); th0 = [t0 * w[0], t0 * w[1]]
                    L = max(sum(map(abs, a)) for a in A); rho = F(1, 30 * L)
                else:
                    th0, rho, L, _ = umn_r(A)
            except F5Fail:
                continue
            sc = 10 ** rng.randint(1, 5)
            x = [rng.randint(-sc, sc) for _ in range(r)]
            g = 0
            for z in x: g = gcd(g, z)
            if g != 1: continue
            u = [abs(dot(a, x)) for a in A]
            if 0 in u: continue
            Mrel = reduced_relations(x); t, dist = zr_readout(x, th0, rho, Mrel)
            if t is not None:
                fire += 1; assert M.ok_closed(u, t.numerator, t.denominator) if t.numerator else False
            else:
                fail += 1; worst = max(worst, float(rho * sum(map(abs, Mrel[0]))))
                if r == 2 and 2 * rho * (abs(x[0]) + abs(x[1])) > 1: imp_bad += 1
        extra = ('; LR2-SQ condition held but ZR failed: %d' % imp_bad) if r == 2 else ''
        print('ZR-STRESS seed=%d rank %d: %d families/x, fired %d, failed %d, on failure max rho*|b1|_1 = %.4f%s'
              % (seed, r, per, fire, fail, worst, extra), flush=True)
    f5_summary()

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'sample-signed': USE_ZR = False; a[0] = 'sample'
    {'sample': lambda: sample(int(a[1]), int(a[2])), 'e0': lambda: e0(int(a[1]), int(a[2])),
     'edge': lambda: edge(int(a[1]), int(a[2])), 'zr': lambda: zr_stress(int(a[1]), int(a[2]))}[a[0]]()
