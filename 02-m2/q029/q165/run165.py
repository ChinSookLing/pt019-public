"""PT019-Q165-A02 (Opus): TEST harness for the totality argument of chain6_v8 dim L = 1, 2, 3, 4 (PT019-Q165-A02 sec 2-5).

What runs: the chain6_v8.py source (c54ee376...) executed verbatim EXCEPT its cl7load block (lines 102-123: loader for the A49 /
C45 / F5-INT packages, not available in this sandbox), which is replaced by a stub object CL with
  f5_centre(v): the frozen f5int.F5int (8ac56bce..., SHA checked) followed by the same closed 1/5 certificate as cl7load _cert;
  a49_select(u): P5 boundary stand-in -- a closed 1/6 time from the frozen umn.lrc_time(u, 6) (exhaustive, first hit), branch
                 'stub'.  A49-T01 itself is NOT exercised here (row 6.9 / A1-A5, P5).
Everything else (handle, _chain, umn_r, relation_basis, zr_readout, fail_check, the Q161 L146 guard, C3, solve, certify2 up to
the A49 call, LR2-SQ) is the v8 code.  Wrappers (pure observers, they call the v8 function and return its value unchanged):
  handle      records u and the dim;
  umn_r       (I) invariant of sec 2.2 on A, and FP-ORDER: the float atan2 line order of v8 L266-270 selects the same two
              lines (k1, s1), (k2, s2) as the exact order of sec 3.2;
  relation_basis  (I) on (A, x): u = A x, x primitive, rows nonzero, rank r;
  certify2    C2 preconditions (sec 5): A n x 2 integer, rows nonzero, rank 2, x primitive, A x = u, u positive.
Any exception (assertion, F5Fail, ZRBound, A49Fail, StopIteration, ZeroDivisionError ...) is a violation and stops the run.
usage: python3 -I run165.py ENVDIR V8PATH sample SEED PER [SEED PER ...]
       python3 -I run165.py ENVDIR V8PATH fpdemo"""
import sys, os, hashlib, types, itertools, math, random
from fractions import Fraction as F

V8_SHA = 'c54ee37608a73ef8285758ae22bab20b8e80c9ed0e4ff3efcc01d17f8a773d50'
F5_SHA = '8ac56bce72e1151779df728d997fd1f52f35d5ad4627ba0949db459ed1a2f186'
STUB = '''
class _StubSel:
    def __init__(self, t, branch): self.time = t; self.branch = branch
class _StubCL:
    def __init__(self, f5):
        self.f5 = f5
    def f5_centre(self, v):
        br, d, a, strict, qs = self.f5.F5int(v)
        assert 0 < a < d and all(5 * min(a * abs(x) % d, d - a * abs(x) % d) >= d for x in v), 'stub _cert 5'
        return br, d, a, strict, qs
    def a49_select(self, u):
        c, D = umn.lrc_time([abs(x) for x in u], 6)
        assert all(6 * min(c * abs(x) % D, D - c * abs(x) % D) >= D for x in u), 'stub _cert 6'
        return _StubSel(F(c, D), 'stub')
CL = _StubCL(_F5)
'''


def load_v8(envdir, v8path):
    src = open(v8path, 'rb').read(); assert hashlib.sha256(src).hexdigest() == V8_SHA, 'v8 sha'
    f5p = os.path.join(envdir, 'f5int.py'); assert hashlib.sha256(open(f5p, 'rb').read()).hexdigest() == F5_SHA, 'f5int sha'
    lines = src.decode('utf-8').split('\n')
    assert lines[101].startswith("CL7DIR = os.path.join(HERE, 'cl7')") and lines[122].startswith("sys.stderr.write('Q109 A49 BIND")
    body = '\n'.join(lines[:101] + [STUB] + lines[123:])
    import importlib.util
    spec = importlib.util.spec_from_file_location('f5int', f5p); f5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(f5)
    ns = {'__name__': 'chain6_v8_harness', '__file__': os.path.join(envdir, 'chain6_v8.py'), '_F5': f5}
    exec(compile(body, 'chain6_v8.py', 'exec'), ns)
    return ns


ST = {}
def bump(k, v=1): ST[k] = ST.get(k, 0) + v


def exact_key(a, b):
    """exact angle order on the upper half plane [0, pi): b == 0 (angle 0) first, then -a/b increasing"""
    return (0, F(0)) if b == 0 else (1, -F(a) / F(b))


def lines_choice(ns, A, exact):
    """v8 L256-270 with the float key (exact=False, verbatim) or the exact key (exact=True); returns ((k1, s1), (k2, s2))"""
    n = ns['n']; rk = ns['M'].rank_exact; r = len(A[0])
    i, j = next((i, j) for i, j in itertools.combinations(range(n), 2) if rk([A[i], A[j]]) == 2)
    inP = [k for k in range(n) if rk([A[i], A[j], A[k]]) == 2]
    def coords(l):
        for c1, c2 in itertools.combinations(range(r), 2):
            D = A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1]
            if D: return (F(l[c1] * A[j][c2] - l[c2] * A[j][c1], D), F(A[i][c1] * l[c2] - A[i][c2] * l[c1], D))
    reps = []
    for k in inP:
        a, b = coords(A[k]); s = 1 if (b > 0 or (b == 0 and a > 0)) else -1
        key = exact_key(s * a, s * b) if exact else math.atan2(float(s * b), float(s * a))
        reps.append((key, k, s, (s * a, s * b)))
    reps.sort(); lines = []
    for ang, k, s, ab in reps:
        if not lines or lines[-1][3][0] * ab[1] - lines[-1][3][1] * ab[0] != 0: lines.append((ang, k, s, ab))
    (_, k1, s1, _), (_, k2, s2, _) = lines[0], lines[1]
    return (k1, s1), (k2, s2)


def install(ns):
    CUR = {}
    o_handle, o_umn, o_rel, o_c2 = ns['handle'], ns['umn_r'], ns['relation_basis'], ns['certify2']
    M = ns['M']; n = ns['n']; dot = ns['dot']; gcd = math.gcd

    def inv(A, x, u, r, tag):
        assert len(A) == n and all(len(rw) == r for rw in A), (tag, 'shape')
        assert all(any(rw) for rw in A), (tag, 'zero row')
        assert M.rank_exact(A) == r, (tag, 'rank')
        g = 0
        for z in x: g = gcd(g, z)
        assert g == 1, (tag, 'x not primitive')
        assert [dot(rw, x) for rw in A] == list(u), (tag, 'u != A x')
        bump('inv_' + tag)

    def w_handle(u, cl):
        CUR.clear(); CUR['u'] = list(u); bump('dim%d' % cl['dimL'])
        return o_handle(u, cl)

    def sep(A):
        # Lemma FIN diagnostics: entry height H_A and the minimal angular gap between consecutive distinct in-plane lines
        r = len(A[0]); rk = M.rank_exact; HA = max(abs(z) for rw in A for z in rw)
        ST['max_HA_r%d' % r] = max(ST.get('max_HA_r%d' % r, 0), HA)
        i, j = next((i, j) for i, j in itertools.combinations(range(n), 2) if rk([A[i], A[j]]) == 2)
        c1, c2 = next((c1, c2) for c1, c2 in itertools.combinations(range(r), 2) if A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1])
        D = A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1]; P = []
        for k in range(n):
            if rk([A[i], A[j], A[k]]) != 2: continue
            a = A[k][c1] * A[j][c2] - A[k][c2] * A[j][c1]; b = A[i][c1] * A[k][c2] - A[i][c2] * A[k][c1]
            if b < 0 or (b == 0 and a < 0): a, b = -a, -b
            P.append((a, b))
        ST['max_P_r%d' % r] = max(ST.get('max_P_r%d' % r, 0), max(max(abs(a), abs(b)) for a, b in P))
        P.sort(key=lambda ab: (0, F(0)) if ab[1] == 0 else (1, -F(ab[0], ab[1])))
        d = [p for q, p in enumerate(P) if q == 0 or P[q - 1][0] * p[1] - P[q - 1][1] * p[0] != 0]
        for p, q in zip(d, d[1:]):
            s_ = abs(p[0] * q[1] - p[1] * q[0]) / (math.hypot(*p) * math.hypot(*q))
            key = 'min_sin_gap_r%d' % r
            ST[key] = min(ST.get(key, 9.0), s_)

    def w_umn(A):
        f = lines_choice(ns, A, False); e = lines_choice(ns, A, True)
        bump('fp_order_calls'); bump('fp_order_same' if f == e else 'fp_order_DIFF')
        assert f == e, ('FP-ORDER', A)
        CUR['A'] = [list(rw) for rw in A]
        sep(A)
        out = o_umn(A); bump('umn_r%d' % len(A[0])); return out

    def w_rel(x):
        inv(CUR['A'], x, CUR['u'], len(x), 'layer_r%d' % len(x))
        return o_rel(x)

    def w_c2(u, A, x):
        assert all(v > 0 for v in u), 'u positive'
        inv([list(rw) for rw in A], list(x), u, 2, 'C2')
        how, a_, D_, L = o_c2(u, A, x); bump('certify2_' + how); return how, a_, D_, L

    ns['handle'], ns['umn_r'], ns['relation_basis'], ns['certify2'] = w_handle, w_umn, w_rel, w_c2


def run_sample(ns, seed, per):
    """the v8 sample() input generator (L557-579), but every input goes through handle with NO exception caught"""
    M = ns['M']; n = ns['n']; dot = ns['dot']; rng = random.Random(seed); got_all = {}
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
            for v in u: g = math.gcd(g, v)
            if g != 1: continue
            e, _ = M.entry(u)
            if not e: continue
            lv = M.lifts(u); dl = M.rank_exact(lv) if lv else 0
            if dl != target: continue
            df, _ = M.d_all_fail(u)
            if not df: continue
            log, how = ns['handle'](u, dict(lifts=lv, dimL=dl))          # any exception propagates = violation
            got += 1; got_all[(target, how)] = got_all.get((target, how), 0) + 1
            bump('inputs')
    return got_all


def fpdemo(ns):
    """a synthetic rank-3 family (NOT claimed reachable from the CL6 domain) on which the v8 float order picks
    non-consecutive lines and the L272 assertion fires; the exact key picks consecutive lines and the assertion holds"""
    P, Q = 2 ** 60, 1
    A = [[1, 0, 0], [0, 1, 0], [P, Q, 0], [P + 1, Q, 0], [0, 0, 1]]
    f = lines_choice(ns, A, False); e = lines_choice(ns, A, True)
    print('FPDEMO family rows', A)
    print('  float order picks', f, '; exact order picks', e)
    (k1, s1), (k2, s2) = f; m = [s1 * A[k1][c] + s2 * A[k2][c] for c in range(3)]
    par = [k for k in range(5) if ns['M'].rank_exact([m, A[k]]) < 2]
    print('  float choice: m =', m, ' rows parallel to m:', par, '-> v8 L272 assertion', 'FIRES' if par else 'holds')
    (k1, s1), (k2, s2) = e; m = [s1 * A[k1][c] + s2 * A[k2][c] for c in range(3)]
    par = [k for k in range(5) if ns['M'].rank_exact([m, A[k]]) < 2]
    print('  exact choice: m =', m, ' rows parallel to m:', par, '-> assertion', 'FIRES' if par else 'holds')
    try:
        ns['_orig_umn'](A); print('  v8 umn_r returned (unexpected)')
    except AssertionError as ex:
        print('  v8 umn_r on this family raises AssertionError (L272), as predicted')


if __name__ == '__main__':
    a = sys.argv[1:]; ns = load_v8(a[0], a[1])
    if a[2] == 'fpdemo':
        ns['_orig_umn'] = ns['umn_r']; fpdemo(ns); sys.exit(0)
    install(ns)
    allgot = {}
    rest = a[3:]
    for i in range(0, len(rest), 2):
        g = run_sample(ns, int(rest[i]), int(rest[i + 1]))
        for k, v in g.items(): allgot[k] = allgot.get(k, 0) + v
    print('RUN165: inputs by (dim L, route):', dict(sorted(allgot.items())))
    print('L146 guard passes (v8 L508-510):', ns['L146CHK'])
    for k in sorted(ST): print('  %-24s %s' % (k, ST[k]))
    print('VIOLATIONS 0 (no exception on any input; invariants, FP-ORDER agreement and C2 preconditions held at every call)')
