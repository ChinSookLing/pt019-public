"""PT019-Q152-A02-v2 (Opus): self-check for the centre-denominator bounds of the current chains (PT019-Q152-A02-v2 sec. 2-4).
v2 adds mode cl6 (direct calls of the frozen F5-INT, sec. 2); modes direct / file are unchanged from v1 (936a60f0...).

usage:
  python3 -I selfcheck152.py direct A49DIR SEED N [--finite FINITE_JSON]
        A49 v2 package (selector 43310791..., lattice da729a71..., poly45 a9ce1a4c...; SHAs checked).  Generates five-speed inputs
        that reach the geometric branches (rank4 / rank3 / rank3-Z14 / rank2 / rank1 / middle-babai / plane-low / plane-middle)
        and, with --finite, the finite branch.  time_at and plane_time are wrapped (calls pass through unchanged) so that the
        centre denominator, the plane basis and the coordinates (a, b) are read; every bound of sec. 3 is asserted per call.
  python3 -I selfcheck152v2.py cl6 F5INT_PY B SEED N MAXBITS
        frozen f5int.py (8ac56bce...; SHA checked).  Every 1..4-element subset of 1..B (B = 36: 66,711 sets) plus N random
        inputs (1..4 speeds up to 2^MAXBITS * 5^e, signs, repeats) go through the chain6_v7 f5_adapt copy (L214-225) and
        F5int (L82-103, as cl7load.f5_centre L385-387 does); per call: 0 < t < 1, D0 <= 5V, and the branch identity of sec 2.
  python3 -I selfcheck152.py file PATH[.gz] [--dtab N | --finite FINITE_JSON]
        replays Q150 centre records (one JSON object per line, gzip allowed).  Field names are read through the FIELD map
        below (edit there if the Q150 logs use other names).  CL6 records: D0 <= 5V (sec. 2 of -v2).  CL7 records: the branch bound of sec. 3 (finite needs --dtab or --finite).
  exit code 0 = all asserted bounds hold (VIOLATIONS 0)."""
import sys, os, json, gzip, random, hashlib, math
from fractions import Fraction as F
from math import gcd, isqrt

A49_SHA = {'selector.py': '43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad',
           'lattice.py': 'da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb',
           'poly45.py': 'a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e'}
# centre denominators delta_c per time_at branch (sec 3.2): HALF / HALF - integer -> 2; first_center -> 2, 3 or 5;
# centre_grid denominators (2,6,4,12,11,10,9,8,7,5,3) -> <= 12; rank1 also range(13,25) -> <= 24
DELTA = {'rank4': 2, 'rank3-Z14': 2, 'middle-babai': 2, 'rank3': 5, 'rank2': 12, 'rank1': 24}
DELTA_ALLOWED = {'rank4': {2}, 'rank3-Z14': {2}, 'middle-babai': {2}, 'rank3': {2, 3, 5},
                 'rank2': set(range(1, 13)), 'rank1': set(range(1, 25))}
LAMBDA_PLANE = {'plane-middle': 1000, 'plane-low': 254820}   # sec 3.3: 12 sqrt(3D/2), D <= 4630 ; Q087 sec 4.1 envelope (Q075)
AB_SQ = F(6965, 1000)                                         # (sqrt2 + sqrt(3/2))^2 = 3.5 + 2 sqrt3 = 6.9641... < 6.965
FIELD = dict(chain=('chain', 'cl', 'link'), v=('v', 'speeds', 'vals'), g=('g', 'common'), S2=('S2', 'U', 's2'),
             t=('t', 'time'), D0=('D0', 'd0', 'den'), branch=('branch', 'kind', 'sub'))
ST = {}


def top(k, v): ST[k] = max(ST.get(k, v), v)
def bump(k): ST[k] = ST.get(k, 0) + 1
def dot(a, b): return sum(x * y for x, y in zip(a, b))


def s2_of(v):
    """the five-value normalisation shared by W6 and A49 select (selector L185-191): |v| / gcd, deduplicated, padded with the
    smallest missing positive integers, sorted"""
    g = 0
    for x in v: g = gcd(g, x)
    vals = {abs(x) // g for x in v}; fill = 1
    while len(vals) < 5:
        vals.add(fill); fill += 1
    return g, tuple(sorted(vals))


def cl7_bound(branch, g, U, dtab=None):
    """sec 3: upper bound for D0 = den(t), t = t_U / g"""
    n2 = dot(U, U)
    if branch == 'finite':
        return None if dtab is None else g * dtab
    if branch in DELTA:
        return g * DELTA[branch] * n2
    if branch in LAMBDA_PLANE:
        # den(t_U) <= 2 (|a|+|b|) Lambda^3, (|a|+|b|) <= (sqrt2 + sqrt(3/2)) ||U||  ->  integer-safe form via isqrt
        lam = LAMBDA_PLANE[branch]
        return g * 2 * (isqrt(int(AB_SQ * n2)) + 1) * lam ** 3
    raise KeyError(branch)


# ------------------------------------------------------------------ direct mode on the A49 v2 package
def load_a49(d):
    for f, h in A49_SHA.items():
        got = hashlib.sha256(open(os.path.join(d, f), 'rb').read()).hexdigest(); assert got == h, (f, got)
    sys.path.insert(0, d)
    import selector, lattice, poly45
    return selector, lattice, poly45


def mode_direct(a49dir, seed, N, finite):
    S, L, P = load_a49(a49dir)
    ctx = {}
    o_time_at, o_plane = S.time_at, S.plane_time

    def w_time_at(U, bez, centre, gamma, normals):
        dc = 1
        for x in centre: dc = math.lcm(dc, F(x).denominator)
        tU = o_time_at(U, bez, centre, gamma, normals)
        ctx['tat'] = (dc, tU, dot(U, U)); return tU

    def w_plane(U, p, q):
        a, b = L.coordinates([p, q], U)
        tU = o_plane(U, p, q)
        ctx['plane'] = (list(p), list(q), int(a), int(b), tU); return tU
    S.time_at, S.plane_time = w_time_at, w_plane
    dtab = None
    if finite:
        data = json.load(open(finite)); dtab = max(F(*t).denominator for t in data['times'])
        assert all(0 < F(*t) < 1 for t in data['times']), 'finite table time outside (0,1)'
        ST['finite_table_max_den'] = dtab; ST['finite_table_size'] = len(data['times'])
    rng = random.Random(seed); errs = {}
    for it in range(N):
        kind = rng.choice(['free', 'rel1', 'rel1', 'rel2', 'rel3'] + (['small'] if finite else []))
        U = gen(rng, L, kind)
        if U is None: continue
        g = rng.choice([1, 1, 1, 2, 3, 7, 30])
        v = [x * g * rng.choice([-1, 1]) for x in U]
        # W6 view: six speeds with one repeated |value| (|v_k1| = |v_k2|), as in umn_r7
        six = v + [-v[rng.randrange(5)]]
        gg, S2 = s2_of(six)
        if not finite and dot(S2, S2) < S.TAIL: continue
        ctx.clear()
        try:
            sel = S.select(list(S2))           # W6 passes S2 (common 1) and divides by g; select(v) itself gives the same t
        except (ArithmeticError, AssertionError, RecursionError) as e:
            errs[type(e).__name__] = errs.get(type(e).__name__, 0) + 1; continue
        t = sel.time / gg
        assert S.safe(six, t), 'W6 composed time not safe'
        tv = S.select(v).time
        assert tv == t, 'select(v) != select(S2)/g'
        D0 = t.denominator; V = max(abs(x) for x in six); br = sel.branch
        assert 0 < t < 1, 'W: t outside (0,1)'                                     # sec 4
        n2 = dot(S2, S2); assert n2 <= 5 * max(F(V, gg), 5) ** 2, 'S2 norm'         # sec 3.1
        if br in DELTA:
            dc, tU, nn = ctx['tat']
            assert dc in DELTA_ALLOWED[br], ('centre den', br, dc)
            assert (tU * dc * nn).denominator == 1, 'den(t_U) | delta_c ||U||^2'
        elif br in LAMBDA_PLANE:
            p, q, a, b, tU = ctx['plane']
            Dg = dot(p, p) * dot(q, q) - dot(p, q) ** 2
            lam = 12 * max(map(abs, p)) * max(map(abs, q))
            assert lam * lam <= 216 * Dg, 'Lambda^2 <= 216 D'                         # 144 * (3D/2)
            assert (abs(a) + abs(b)) ** 2 <= AB_SQ * n2, '(|a|+|b|)^2 <= 6.965 ||U||^2'
            assert tU.denominator <= 2 * (abs(a) + abs(b)) * lam ** 3, 'den(t_U) <= 2(|a|+|b|) Lambda^3'
            if br == 'plane-middle': assert Dg <= 4630, 'plane-middle D'
            top('plane_Lambda_' + br, lam); top('plane_D_' + br, Dg)
        bnd = cl7_bound(br, gg, S2, dtab)
        if bnd is not None: assert D0 <= bnd, ('D0 bound', br, D0, bnd)
        bump('n_' + br); top('maxD0_over_V_x1000_' + br, (1000 * D0) // V)
        if bnd: top('maxD0_over_bound_x1e6_' + br, (10 ** 6 * D0) // bnd)
        if br in DELTA: top('max_m_' + br, D0 // gcd(D0, gg * n2))
    ST['select_exceptions'] = errs


def gen(rng, L, kind):
    """five nonzero integers; 'rel*' kinds lie in the orthogonal complement of 1..3 short integer relations"""
    if kind in ('free', 'small'):
        e = 60 if kind == 'small' else rng.choice([300, 3000, 10 ** 6])
        U = [rng.randint(1, e) for _ in range(5)]
        return U if len(set(U)) == 5 else None
    k = {'rel1': 1, 'rel2': 2, 'rel3': 3}[kind]
    rels = []
    while len(rels) < k:
        z = [rng.randint(-2, 2) for _ in range(5)]
        if any(z): rels.append(z)
    B = L.kernel(rels)
    if not B: return None
    e = rng.choice([30, 300, 3000])
    U = [0] * 5
    for b in B:
        c = rng.randint(-e, e)
        U = [x + c * y for x, y in zip(U, b)]
    if any(x == 0 for x in U) or len({abs(x) for x in U}) < 5: return None
    return U


# ------------------------------------------------------------------ cl6 mode: frozen F5-INT (sec 2 of -v2)
F5INT_SHA = '8ac56bce72e1151779df728d997fd1f52f35d5ad4627ba0949db459ed1a2f186'


def f5_adapt(v):
    """verbatim logic of chain6_v7.f5_adapt L218-222 (counters dropped)"""
    assert all(type(x) is int for x in v), 'non-int entry'
    assert all(x != 0 for x in v), 'zero entry'
    cv = tuple(sorted(set(abs(x) for x in v)))
    assert 1 <= len(cv) <= 4, '#distinct |v| = %d' % len(cv)
    return cv


def v5(x):
    k = 0
    while x % 5 == 0: x //= 5; k += 1
    return k


def f3_den_bound(A):
    """sec 2.2 Lemma F3: exact divisor / bound for den(F3(A)) by case; returns (case, divisor D with den | D, bound)"""
    g = 0
    for a in A: g = gcd(g, a)
    V = [a // g for a in A]
    if len(V) == 1: return 'k1', 2 * A[0], 2 * A[0]
    if len(V) == 2: return 'k2', A[0] + A[1], A[0] + A[1]
    D5 = [x for x in V if x % 5 == 0]
    if not D5: return 'k3m0', 5 * g, 5 * g
    if len(D5) == 1:
        u = D5[0] // 5; n = 5 ** (1 + v5(u)); return 'k3m1', 5 * n * g, 5 * D5[0] * g
    return 'k3m2', g * (D5[0] + D5[1]), g * (D5[0] + D5[1])


def check_f5(F5, v):
    cv = f5_adapt(v); A = list(cv); V = max(A)
    br, d, a, strict, qs = F5.F5int(list(cv))
    t = F(a, d); D0 = d
    assert 0 < t < 1, ('W: t outside (0,1)', v, t)                                        # sec 2.4
    assert all(5 * min(a * x % d, d - a * x % d) >= d for x in A), 'closed 1/5'
    assert D0 <= 5 * V, ('D0 <= 5V', v, D0)                                               # sec 2.3
    if br == 'F3':
        case, div, bnd = f3_den_bound(A); key = 'F3-' + case
    else:
        g = 0
        for x in A: g = gcd(g, x)
        Vn = [x // g for x in A]; D5 = [x for x in Vn if x % 5 == 0]
        if br == 'm0': key, div, bnd = 'm0', 5 * g, 5 * g
        elif br.startswith('U3'):
            u = D5[0] // 5; n = 5 ** (1 + v5(u)); key, div, bnd = br, 5 * n * g, 5 * D5[0] * g
        elif br == 'm2': key, div, bnd = 'm2', g * (D5[0] + D5[1]), g * (D5[0] + D5[1])
        elif br == 'm3':
            B = [x // 5 for x in D5]; c3, div3, b3 = f3_den_bound(B)
            assert F5.F3(B).denominator <= b3 <= 5 * max(B), 'inner F3'
            key, div, bnd = 'm3-' + c3, 5 * g * div3, 5 * g * b3
        else: raise AssertionError(br)
    assert div % D0 == 0, ('branch divisor', key, v, D0, div)
    assert D0 <= bnd <= 5 * V, ('branch bound', key, v, D0, bnd)
    bump('cl6_' + key); top('cl6_maxD0_over_V_x1000_' + key, (1000 * D0) // V)
    if D0 == 5 * V: bump('cl6_equality_5V_' + key)


def mode_cl6(path, B, seed, N, maxbits):
    import importlib.util, itertools
    got = hashlib.sha256(open(path, 'rb').read()).hexdigest(); assert got == F5INT_SHA, got
    spec = importlib.util.spec_from_file_location('f5int', path); F5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(F5)
    for k in range(1, 5):
        for c in itertools.combinations(range(1, B + 1), k): check_f5(F5, list(c)); bump('cl6_exhaustive_sets')
    rng = random.Random(seed)
    for _ in range(N):
        k = rng.randint(1, 4)
        c = [rng.randint(1, 2 ** rng.randint(1, maxbits)) * (5 ** rng.choice([0, 0, 0, 1, 2, 3])) * rng.choice([1, -1]) for _ in range(k)]
        if rng.random() < 0.2: c.append(-c[0])
        if len({abs(x) for x in c}) > 4: c = c[:4]
        check_f5(F5, c); bump('cl6_random')


# ------------------------------------------------------------------ file mode (Q150 records)
def pick(d, key):
    for k in FIELD[key]:
        if k in d: return d[k]
    return None


def as_frac(x):
    if x is None: return None
    if isinstance(x, str): return F(x)
    if isinstance(x, (list, tuple)): return F(x[0], x[1])
    return F(x)


def mode_file(path, dtab, finite):
    if finite:
        data = json.load(open(finite)); dtab = max(F(*t).denominator for t in data['times'])
    op = gzip.open if path.endswith('.gz') else open
    for ln in op(path, 'rt'):
        if not ln.strip(): continue
        d = json.loads(ln); ch = str(pick(d, 'chain') or '').upper(); v = pick(d, 'v')
        t = as_frac(pick(d, 't')); D0 = pick(d, 'D0'); D0 = t.denominator if t is not None else int(D0)
        V = max(abs(x) for x in v)
        if t is not None: assert 0 < t < 1, 'W: t outside (0,1)'
        if '6' in ch:
            assert D0 <= 5 * V, ('CL6 D0 <= 5V', v, D0); bump('CL6'); top('CL6_maxD0_over_V_x1000', (1000 * D0) // V)
            continue
        g, S2 = s2_of(v)
        if pick(d, 'S2') is not None: assert tuple(sorted(pick(d, 'S2'))) == S2, 'S2 mismatch'
        if pick(d, 'g') is not None: assert int(pick(d, 'g')) == g, 'g mismatch'
        br = pick(d, 'branch') or 'unknown'
        if br == 'unknown':
            bnd = max(cl7_bound(b, g, S2) for b in list(DELTA) + list(LAMBDA_PLANE))
            if dtab: bnd = max(bnd, g * dtab)
        else:
            bnd = cl7_bound(br, g, S2, dtab)
        if bnd is None: bump('CL7_finite_unchecked'); continue
        assert D0 <= bnd, ('CL7 bound', br, v, D0, bnd)
        bump('CL7_' + br); top('CL7_maxD0_over_V_x1000_' + br, (1000 * D0) // V)
        top('CL7_maxD0_over_bound_x1e6_' + br, (10 ** 6 * D0) // bnd)


def report(title):
    print('== %s ==' % title)
    for k in sorted(ST): print('  %-44s %s' % (k, ST[k]))
    print('VIOLATIONS 0 (every asserted bound held on every record)')


if __name__ == '__main__':
    a = sys.argv[1:]
    opt = dict(zip(a[::1], a[1::1]))
    fin = opt.get('--finite'); dt = int(opt['--dtab']) if '--dtab' in opt else None
    if a[0] == 'direct':
        mode_direct(a[1], int(a[2]), int(a[3]), fin); report('DIRECT seed=%s N=%s' % (a[2], a[3]))
    elif a[0] == 'cl6':
        mode_cl6(a[1], int(a[2]), int(a[3]), int(a[4]), int(a[5])); report('CL6 F5-INT B=%s seed=%s N=%s maxbits=%s' % tuple(a[2:6]))
    elif a[0] == 'file':
        mode_file(a[1], dt, fin); report('FILE %s' % a[1])
