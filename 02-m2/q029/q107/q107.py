"""PT019-Q107 (Hesper, A03; TEST only): degenerate-clip (DC) and chord-interpolation (CH) supplement for poly45 v2,
answering Kimi PT019-Q104-A04 sec.2.2/2.3/5.  Code under test, used byte-unchanged from PT019-Q093-A02.zip
(adecff10413299ee0108cda9340f16cb936c385754cfc12d04990e3f5468e5f2):
  q093/a49v2/poly45.py  a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e   (v2, under test)
  q093/a49v2/lattice.py da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb   (only lll/dot used, plane generation)
Nothing here edits them. All decisions in exact arithmetic (fractions.Fraction / int); no floats in any check.
Modes:
  dc SEED N        DC group: clip() on point / segment / general convex-polygon inputs (targeted zero-value endpoints, lines
                   through vertices / along edges, coincident-intersection dedupe) + in-situ clip calls replayed from
                   polygons() on random LLL planes and on the Q087 plane.  Checks: no consecutive duplicate, first != last,
                   output length <= 1 / 2 / n+1, every output vertex in the CLOSED half-plane, and conv(out) == independent
                   reference conv(input ∩ half-plane) (hull of kept vertices + edge/line crossings, own code).
  ch SEED          CH group: rule() hits on random LLL planes (a, b random primitive, 64..65536 bits), Fibonacci pairs on
                   random LLL planes, and the Q087 plane with Fibonacci (a, b); per hit: first-hit equality against an
                   independent A45 first-hit search (own lexicographic label DFS with vertex-enumeration feasibility, own hull,
                   own Bezout via pow), adjacency of X_m, X_p in P, closed integer certificate 6*min(r, D-r) >= D, the
                   congruence t*U_i == p_i X_x + q_i X_y (mod 1), delta bounds of Q087-A02-v2 sec.4.2, den(t) | delta(X).
Output: one line per sample (TSV) on stdout-file + a summary block; every RNG seed is printed."""
import sys, os, hashlib, random, math, time, importlib.util, itertools, platform
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__)); V2 = os.path.join(HERE, 'q093', 'a49v2')
PIN = {'poly45.py': 'a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e',
       'lattice.py': 'da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb'}
for f, h in PIN.items():
    assert hashlib.sha256(open(os.path.join(V2, f), 'rb').read()).hexdigest() == h, ('PIN', f)
def load(f, name):
    s = importlib.util.spec_from_file_location(name, os.path.join(V2, f)); m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m); return m
P2 = load('poly45.py', 'poly45_v2'); LT = load('lattice.py', 'lattice_v2')
PP, QQ = (0, -1, 0, 1, 0), (-1, -5, -5, -6, -8)          # Q087 / Q093 plane
SIX, FIVE6 = F(1, 6), F(5, 6)

# ---------------- independent geometry (own code) ----------------
def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
def hull(pts):
    """extreme points of a finite point set (monotone chain, collinear points dropped); returns sorted-unique for <= 2."""
    P = sorted(set(pts))
    if len(P) <= 2: return P
    lo, up = [], []
    for p in P:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    H = lo[:-1] + up[:-1]
    if len(H) < 2: H = [P[0], P[-1]]
    return H
def shape(pts):
    s = set(pts)
    if not s: return 'empty'
    if len(s) == 1: return 'point'
    return 'segment' if len(hull(list(s))) == 2 else 'general'
def ref_clip(poly, A, B, C):
    """reference: conv(poly) ∩ {A x + B y + C >= 0} as its extreme-point set.  Uses vertices with value >= 0 and the crossing
    of every pair of input points with opposite strict signs (covers all edges and chords; superset is fine for a hull)."""
    pts = list(set(poly)); val = {v: A * v[0] + B * v[1] + C for v in pts}
    keep = [v for v in pts if val[v] >= 0]
    for u, w in itertools.combinations(pts, 2):
        fu, fw = val[u], val[w]
        if (fu < 0 < fw) or (fw < 0 < fu):
            c = fu / (fu - fw); keep.append((u[0] + c * (w[0] - u[0]), u[1] + c * (w[1] - u[1])))
    return hull(keep) if keep else []

def strip_lines(p, q, k):
    """closed constraints g(x, y) = A x + B y + C >= 0 of square ∩ prefix strips k"""
    L = [(F(1), F(0), F(0)), (F(-1), F(0), F(1)), (F(0), F(1), F(0)), (F(0), F(-1), F(1))]
    for pi, qi, ki in zip(p, q, k):
        L.append((F(pi), F(qi), -(ki + SIX))); L.append((F(-pi), F(-qi), ki + FIVE6))
    return L
def region_vertices(L):
    """vertex enumeration of the bounded closed region ∩ L (own code): all feasible pairwise line intersections, hull."""
    V = set()
    for (a1, b1, c1), (a2, b2, c2) in itertools.combinations(L, 2):
        det = a1 * b2 - a2 * b1
        if det == 0: continue
        x = (-c1 * b2 + c2 * b1) / det; y = (-a1 * c2 + a2 * c1) / det
        if all(A * x + B * y + C >= 0 for A, B, C in L): V.add((x, y))
    return hull(list(V)) if V else []
def ref_first_hit(p, q, a, b, budget):
    """independent A45 first-hit search: labels per coordinate scanned over a deliberately WIDER range
    [min l - 2, max l + 1] (feasibility prunes), lexicographic DFS, nonemptiness by vertex enumeration; first full label
    vector whose region has an integer in [min h, max h].  Returns (k, hullverts) or None, or 'budget'."""
    ranges = []
    for pi, qi in zip(p, q):
        vals = [0, pi, qi, pi + qi]; ranges.append(range(min(vals) - 2, max(vals) + 2))
    cnt = [0]
    def dfs(i, k):
        cnt[0] += 1
        if cnt[0] > budget: raise TimeoutError
        L = strip_lines(p, q, k); V = region_vertices(L)
        if not V: return None
        if i == len(p):
            hs = sorted(b * x - a * y for x, y in V)
            if math.floor(hs[-1]) >= hs[0]: return (tuple(k), V)   # integer in [m, M]  <=>  floor(M) >= m
            return None
        for ki in ranges[i]:
            r = dfs(i + 1, k + [ki])
            if r is not None: return r
        return None
    try: return dfs(0, [])
    except TimeoutError: return 'budget'
def bez_pow(a, b):
    m = abs(b)
    if m == 1: return 0, (1 if b > 0 else -1)
    if b == 0: return (1 if a > 0 else -1), 0
    al = pow(a, -1, m); be = (1 - al * a) // b; assert al * a + be * b == 1; return al, be
def den(X): return math.lcm(X[0].denominator, X[1].denominator)
def closed_ok(U, t):
    n, d = t.numerator, t.denominator
    return all(6 * min(u * n % d, d - u * n % d) >= d for u in U)

def rand_plane(rng):  # same construction as q093.py / q100_stress.py rand_plane
    while True:
        e = rng.choice([1, 2, 3, 5, 8, 13])
        v1 = [rng.randint(-e, e) for _ in range(5)]; v2 = [rng.randint(-e, e) for _ in range(5)]
        if LT.dot(v1, v1) * LT.dot(v2, v2) - LT.dot(v1, v2) ** 2 == 0: continue
        _, base = LT.lll([v1, v2], [v1, v2]); p, q = base
        if any(x == 0 and y == 0 for x, y in zip(p, q)): continue
        return tuple(p), tuple(q)
def fib_pair(n):
    def fd(k):
        if k == 0: return 0, 1
        x, y = fd(k >> 1); c = x * (2 * y - x); d = x * x + y * y
        return (d, c + d) if k & 1 else (c, d)
    fn, fn1 = fd(n); return fn, fn1 - fn

# ---------------- DC ----------------
def dc_check(poly, A, B, C, stats, sub, fails):
    out = P2.clip(poly, A, B, C); n = len(poly); ins = shape(poly)
    f = [A * x + B * y + C for x, y in poly]
    zero = any(v == 0 for v in f)
    # instrumentation only: replay of the raw append list to see whether the dedupe step actually removed something
    raw = []
    for i in range(n):
        S, E = poly[i - 1], poly[i]; fs, fe = f[i - 1], f[i]
        if fe >= 0:
            if fs < 0: c = fs / (fs - fe); raw.append((S[0] + c * (E[0] - S[0]), S[1] + c * (E[1] - S[1])))
            raw.append(E)
        elif fs >= 0:
            c = fs / (fs - fe); raw.append((S[0] + c * (E[0] - S[0]), S[1] + c * (E[1] - S[1])))
    dedup = len(raw) > len(out)
    e = []
    if len(out) > (1 if n == 1 else 2 if n == 2 else n + 1): e.append('len>bound')
    if ins in ('point',) and len(set(out)) > 1: e.append('point->more')
    if ins == 'segment' and shape(out) == 'general': e.append('segment->2d')
    if n == 2 and len(out) > 2: e.append('2list->len>2')
    if not all(A * x + B * y + C >= 0 for x, y in out): e.append('halfplane')
    if any(out[i] == out[i + 1] for i in range(len(out) - 1)): e.append('consecdup')
    if len(out) > 1 and out[0] == out[-1]: e.append('firstlast')
    ref = ref_clip(poly, A, B, C)
    if sorted(hull(out)) != sorted(ref): e.append('hull!=ref')
    outs = shape(out)
    key = (sub, ins, outs)
    stats[key] = stats.get(key, 0) + 1
    for flag, on in (('zero', zero), ('dedup', dedup)):
        stats[(sub, ins, flag)] = stats.get((sub, ins, flag), 0) + on
    stats[(sub, ins, 'n')] = stats.get((sub, ins, 'n'), 0) + 1
    if e: fails.append('%s %s %s %s %s' % (sub, ins, e, [(str(x), str(y)) for x, y in poly], (str(A), str(B), str(C))))
def rpt(rng, d=6): return (F(rng.randint(0, d), d), F(rng.randint(0, d), d))
def line_through(u, w, sgn):
    A = (w[1] - u[1]); B = -(w[0] - u[0]); C = -(A * u[0] + B * u[1])
    return (A * sgn, B * sgn, C * sgn)
def rand_convex(rng):
    poly = [(F(0), F(0)), (F(1), F(0)), (F(1), F(1)), (F(0), F(1))]
    for _ in range(rng.randint(0, 5)):
        A, B = rng.randint(-5, 5), rng.randint(-5, 5); C = F(rng.randint(-30, 30), 6)
        Q = P2.clip(poly, F(A), F(B), C)
        if Q: poly = Q
    return poly
def mode_dc(seed, N):
    rng = random.Random(seed); stats = {}; fails = []; t0 = time.time()
    for it in range(N):
        kind = rng.choice(['point', 'segment', 'general'])
        if kind == 'point':
            v = rpt(rng); poly = [v]
            if rng.random() < 0.3: poly = [v, v] if rng.random() < 0.5 else [v, v, v]   # degenerate lists of one point
        elif kind == 'segment':
            u = rpt(rng); w = rpt(rng)
            while w == u: w = rpt(rng)
            poly = [u, w]
            if rng.random() < 0.3:  # segment given as a collinear 3-list (as polygons() can produce)
                c = F(rng.randint(1, 5), 6); poly = [u, (u[0] + c * (w[0] - u[0]), u[1] + c * (w[1] - u[1])), w]
        else:
            poly = rand_convex(rng)
        # line choice: targeted degeneracies
        mode = rng.choice(['rand', 'thru1', 'thru2', 'edge', 'thru1', 'touch'])
        V = list(set(poly)); sgn = rng.choice([1, -1])
        if mode == 'rand':
            A, B = F(rng.randint(-6, 6)), F(rng.randint(-6, 6)); C = F(rng.randint(-36, 36), 6)
        elif mode == 'thru1' or len(V) < 2:     # line through one vertex, random direction (zero-value endpoint)
            v = rng.choice(V); A, B = F(rng.randint(-6, 6)), F(rng.randint(-6, 6))
            if A == 0 and B == 0: A = F(1)
            C = -(A * v[0] + B * v[1]); A, B, C = A * sgn, B * sgn, C * sgn
        elif mode == 'thru2':                   # line through two vertices (two zero endpoints, may be a diagonal)
            u, w = rng.sample(V, 2); A, B, C = line_through(u, w, sgn)
        elif mode == 'edge':                    # line along an edge of the list
            i = rng.randrange(len(poly)); u, w = poly[i - 1], poly[i]
            if u == w: u, w = rng.sample(V, 2)
            A, B, C = line_through(u, w, sgn)
        else:                                   # touch: through a vertex, other vertices strictly on one side if possible
            v = rng.choice(V); d = (rng.randint(-6, 6), rng.randint(-6, 6))
            if d == (0, 0): d = (1, 0)
            A, B = F(d[0]), F(d[1]); C = -(A * v[0] + B * v[1])
            vals = [A * x + B * y + C for x, y in V]
            if min(vals) >= 0 or max(vals) <= 0: pass
            A, B, C = A * sgn, B * sgn, C * sgn
        dc_check(poly, A, B, C, stats, 'DC-T:' + mode, fails)
    # in-situ: replay every clip call polygons() makes (same loop as polygons(), own copy, calling P2.clip)
    rng2 = random.Random(seed + 1); planes = [(PP, QQ)] + [rand_plane(rng2) for _ in range(40)]
    insitu = 0; used = 0
    for p, q in planes:
        used += 1
        sq = [(F(0), F(0)), (F(1), F(0)), (F(1), F(1)), (F(0), F(1))]; res = [((), sq)]
        for pi, qi in zip(p, q):
            vals = [pi * x + qi * y for x, y in sq]; lo = math.ceil(min(vals) - FIVE6); hi = math.floor(max(vals) - SIX)
            new = []
            for k, P in res:
                for ki in range(lo, hi + 1):
                    dc_check(P, F(pi), F(qi), -(ki + SIX), stats, 'DC-S', fails); insitu += 1
                    Q = P2.clip(P, F(pi), F(qi), -(ki + SIX))
                    if Q:
                        dc_check(Q, F(-pi), F(-qi), ki + FIVE6, stats, 'DC-S', fails); insitu += 1
                        Q = P2.clip(Q, F(-pi), F(-qi), ki + FIVE6)
                    if Q: new.append((k + (ki,), Q))
            res = new
            if insitu > 200000: break
        assert p != PP or res == P2.polygons(p, q) or insitu > 200000
        if insitu > 200000: break
    print('#DC seed=%d (targeted) seed=%d (in-situ planes, %d replayed incl. Q087 first) N_targeted=%d in-situ clip calls=%d secs=%.1f'
          % (seed, seed + 1, used, N, insitu, time.time() - t0))
    subs = sorted(set(k[0] for k in stats))
    print('#sub\tinput\tn\tout_empty\tout_point\tout_segment\tout_general\tzero_endpoint\tdedupe_fired')
    for s in subs:
        for ins in ('point', 'segment', 'general'):
            n = stats.get((s, ins, 'n'), 0)
            if not n: continue
            print('%s\t%s\t%d\t%d\t%d\t%d\t%d\t%d\t%d' % (s, ins, n, *(stats.get((s, ins, o), 0) for o in ('empty', 'point', 'segment', 'general')),
                                                       stats.get((s, ins, 'zero'), 0), stats.get((s, ins, 'dedup'), 0)))
    tot = sum(stats.get((s, i, 'n'), 0) for s in subs for i in ('point', 'segment', 'general'))
    for x in fails[:50]: print('FAIL ' + x)
    print('DC total=%d failures=%d VERDICT %s (TEST)' % (tot, len(fails), 'ALL-PASS' if not fails else 'FAIL'))

# ---------------- CH ----------------
CH = []
def ch_one(sub, bits_label, p, q, a, b, polys, budget, pass_none):
    if math.gcd(a, b) != 1: return None
    t0 = time.time()
    r = P2.rule(p, q, a, b) if pass_none else P2.rule(p, q, a, b, polys=polys)
    rec = {'sub': sub, 'bits': bits_label, 'hit': r is not None}
    errs = []
    if r is None:
        ref = ref_first_hit(p, q, a, b, budget)
        rec.update(kind='none', adj='', ref='budget' if ref == 'budget' else ('eq' if ref is None else 'DIFF'))
        if ref not in (None, 'budget'): errs.append('ref_hit_but_v2_none')
        rec['errs'] = errs; rec['secs'] = time.time() - t0; return rec
    t, k, X, kind, deg = r
    P = dict(polys)[k]; n = len(P)
    hs = [b * x - a * y for x, y in P]; m = min(hs); M = max(hs); im = hs.index(m); iM = hs.index(M)
    adj = 'same' if im == iM else ('adjacent' if (iM - im) % n in (1, n - 1) else 'nonadjacent')
    j = math.ceil(m); c = None if m == M else (j - m) / (M - m)
    real_chord = (kind == 'interp' and adj == 'nonadjacent' and 0 < c < 1)
    rec.update(kind=kind, deg=deg, nverts=n, adj=adj, endpoint=(c is not None and c in (0, 1)), chord=real_chord,
               ties=(hs.count(m) > 1 or hs.count(M) > 1))
    # independent first-hit search
    ref = ref_first_hit(p, q, a, b, budget)
    if ref == 'budget': rec['ref'] = 'budget'
    elif ref is None: rec['ref'] = 'DIFF'; errs.append('ref_none')
    else:
        rk, RV = ref
        ok = rk == k and sorted(hull(P)) == sorted(RV)
        # independent X: point on [Xm*, Xp*] with h = ceil(min h); unique extremes -> must equal exactly
        rh = {v: b * v[0] - a * v[1] for v in RV}; rm = min(rh.values()); rM = max(rh.values())
        mins = [v for v in RV if rh[v] == rm]; maxs = [v for v in RV if rh[v] == rM]
        if rm != m or rM != M: ok = False; errs.append('minmax')
        if b * X[0] - a * X[1] != (j if m != M else m): errs.append('h(X)')
        if not all(A * X[0] + B * X[1] + C >= 0 for A, B, C in strip_lines(p, q, k)): errs.append('X_not_in_region')
        if len(mins) == 1 and len(maxs) == 1:
            u, w = mins[0], maxs[0]
            if rm == rM: RX = u
            else: cc = (math.ceil(rm) - rm) / (rM - rm); RX = (u[0] + cc * (w[0] - u[0]), u[1] + cc * (w[1] - u[1]))
            if RX != X: errs.append('X!=refX')
        else:
            if not any(cross(u, w, X) == 0 and min(u[0], w[0]) <= X[0] <= max(u[0], w[0]) and min(u[1], w[1]) <= X[1] <= max(u[1], w[1])
                       for u in mins for w in maxs): errs.append('X_not_on_extreme_chord')
        al, be = bez_pow(a, b); rt = (al * X[0] + be * X[1]) % 1
        if rt != t: errs.append('t!=ref_t')
        if not ok: errs.append('k_or_polygon')
        rec['ref'] = 'eq' if not errs else 'DIFF'
    # certificates and bounds
    U = [a * x + b * y for x, y in zip(p, q)]
    if not closed_ok(U, t): errs.append('closed_cert')
    if not all((t * u - (pi * X[0] + qi * X[1])).denominator == 1 for u, pi, qi in zip(U, p, q)): errs.append('tU_congruence')
    if not (0 <= t < 1): errs.append('t_range')
    Lam = 12 * max(map(abs, p)) * max(map(abs, q))
    Xm, Xp = P[im], P[iM]; dm, dp = den(Xm), den(Xp); dX = den(X)
    if not (dm <= Lam and dp <= Lam): errs.append('dm,dp>Lam')
    if dX % t.denominator != 0: errs.append('den(t)!|dX')
    if kind == 'interp':
        mu = b * (Xm[0] * dm) - a * (Xm[1] * dm); nu = b * (Xp[0] * dp) - a * (Xp[1] * dp)
        assert mu.denominator == 1 and nu.denominator == 1; mu, nu = int(mu), int(nu)
        Nn = nu * dm - mu * dp
        if not (Nn > 0 and Nn <= 2 * (abs(a) + abs(b)) * dm * dp): errs.append('N_bound')
        if (dm * Nn) % dX != 0: errs.append('dX!|dm*N')
        bnd = 2 * (abs(a) + abs(b)) * dm * dm * dp
        if not (dX <= bnd <= 2 * (abs(a) + abs(b)) * Lam ** 3): errs.append('dX_bound')
        rec['ratio'] = F(dX.bit_length(), max(1, bnd.bit_length()))
    else:
        if dX != dm: errs.append('m=M:dX!=dm')
    rec['errs'] = errs; rec['secs'] = time.time() - t0; rec['dXbits'] = dX.bit_length()
    return rec

NPL = {64: 400, 256: 300, 1024: 200, 4096: 120, 16384: 50, 65536: 16}
BITS = [64, 256, 1024, 4096, 16384, 65536]
COLS = ('sub', 'bits', 'case', 'seed', 'hit', 'kind', 'deg', 'nverts', 'adj', 'endpoint', 'chord', 'ties', 'ref', 'dXbits', 'ratio', 'errs', 'secs')
def cells():
    C = [('CH-R', b, part) for b in BITS for part in range(4 if b == 65536 else 1)]
    C += [('CH-RF', b, part) for b in BITS for part in range(2 if b == 65536 else 1)]
    C += [('CH-F', b, part) for b in BITS for part in range(3 if b == 65536 else 1)]
    C += [('CH-F0', 'le24', 0), ('CH-S', 'le20', 0), ('CH-S', 'le1000000', 0)]
    return C
def cell_seed(seed, sub, bits, part):
    return int(hashlib.sha256(('%d|%s|%s|%d' % (seed, sub, bits, part)).encode()).hexdigest()[:12], 16)
def mode_ch(seed, sub, bits, part, outtsv):
    part = int(part); bits = int(bits) if bits.isdigit() else bits
    cs = cell_seed(seed, sub, bits, part); rng = random.Random(cs); t0 = time.time(); recs = []
    budget = 4000
    def randab(bits):
        while True:
            a = rng.getrandbits(bits) | (1 << (bits - 1)); b = rng.getrandbits(bits) | (1 << (bits - 1))
            if rng.random() < 0.5: a = -a
            if rng.random() < 0.5: b = -b
            if math.gcd(a, b) == 1: return a, b
    def plane_ok():
        while True:
            p, q = rand_plane(rng); pol = P2.polygons(p, q)
            if len(pol) <= 20000: return p, q, pol
    if sub == 'CH-R':     # random LLL plane, random primitive (a, b) of the given bit length
        npart = 4 if bits == 65536 else 1
        for i in range(NPL[bits] // npart):
            p, q, pol = plane_ok(); a, b = randab(bits); recs.append(ch_one(sub, bits, p, q, a, b, pol, budget, False))
    elif sub == 'CH-RF':  # random LLL plane, Fibonacci-type (a, b): +-F_n, +-F_(n-1) in either order, F_n of the given bit length
        npart = 2 if bits == 65536 else 1; n0 = int(bits / 0.6942419) + 1
        for i in range(max(8, NPL[bits] // 4) // npart):
            p, q, pol = plane_ok()
            n = n0 + rng.randint(0, 3); fa, fb = fib_pair(n); s1, s2 = rng.choice([(1, -1), (-1, 1), (1, 1), (-1, -1)])
            a, b = (s1 * fa, s2 * fb) if rng.random() < 0.5 else (s2 * fb, s1 * fa)
            r = ch_one(sub, bits, p, q, a, b, pol, budget, False)
            if r: r['case'] = 'n=%d' % n; recs.append(r)
    elif sub == 'CH-F':   # Q087 plane, Fibonacci (a, b) and sign / order / shift variants
        pol = P2.polygons(PP, QQ); n0 = int(bits / 0.6942419) + 1
        dns = [0, 1, 2, 3, 4, 5] if bits != 65536 else [[0, 1], [2, 3], [4, 5]][part]
        for dn in dns:
            n = n0 + dn; fa, fb = fib_pair(n)
            for nm, (a, b) in (('Fn,-Fn-1', (fa, -fb)), ('-Fn,Fn-1', (-fa, fb)), ('Fn,Fn-1', (fa, fb)), ('Fn-1,-Fn', (fb, -fa)),
                               ('Fn+1,-Fn', (fa + fb, -fa))):
                r = ch_one(sub, bits, PP, QQ, a, b, pol, budget, nm == 'Fn,-Fn-1')   # canonical pair: rule builds polygons itself
                if r: r['case'] = 'n=%d %s' % (n, nm); recs.append(r)
    elif sub == 'CH-F0':  # Q087 plane, every primitive (a, b) with |a|, |b| <= 24
        pol = P2.polygons(PP, QQ)
        for a in range(-24, 25):
            for b in range(-24, 25):
                if math.gcd(a, b) != 1: continue
                r = ch_one(sub, bits, PP, QQ, a, b, pol, budget, False)
                if r: r['case'] = '%d,%d' % (a, b); recs.append(r)
    elif sub == 'CH-S':   # small |a|, |b| on random planes (as in Q093 chord), later polygons get hit
        big = int(bits[2:])
        for i in range(500):
            p, q, pol = plane_ok(); a, b = rng.randint(-big, big), rng.randint(-big, big)
            if math.gcd(a, b) != 1 or (a == 0 and b == 0): continue
            recs.append(ch_one(sub, bits, p, q, a, b, pol, budget, False))
    recs = [r for r in recs if r]
    for r in recs: r['seed'] = cs; r['ratio'] = ('%.4f' % float(r['ratio'])) if 'ratio' in r else ''
    with open(outtsv + '.part', 'w') as f:
        for r in recs: f.write('\t'.join(str(r.get(x, '')) for x in COLS) + '\n')
        f.write('#end %s %s %d seed=%d rows=%d fail=%d secs=%.1f\n' % (sub, bits, part, cs, len(recs), sum(bool(r['errs']) for r in recs), time.time() - t0))
    os.replace(outtsv + '.part', outtsv)

def mode_chsum(files):
    recs = []; ends = []
    for fn in files:
        for ln in open(fn):
            ln = ln.rstrip('\n')
            if ln.startswith('#end'): ends.append(ln); continue
            v = ln.split('\t'); recs.append(dict(zip(COLS, v)))
    print('#CH merged %d cells, %d samples; python %s' % (len(ends), len(recs), sys.version.split()[0]))
    for e in ends: print(e)
    print('#sub\tbits\tn\thits\tm=M\tinterp\tinterp_adjacent\tinterp_nonadj\treal_chord(nonadj,0<c<1)\tendpoint_c\tties\tref_eq\tref_budget\tdeg_point/segment/2d\tmax_dX_bits\tmax_logratio\tfail')
    keys = []
    for r in recs:
        kk = (r['sub'], r['bits'])
        if kk not in keys: keys.append(kk)
    tot = {}
    for kk in keys:
        R = [r for r in recs if (r['sub'], r['bits']) == kk]; H = [r for r in R if r['hit'] == 'True']
        row = (len(R), len(H), sum(r['kind'] == 'm=M' for r in H), sum(r['kind'] == 'interp' for r in H),
               sum(r['adj'] == 'adjacent' and r['kind'] == 'interp' for r in H), sum(r['adj'] == 'nonadjacent' and r['kind'] == 'interp' for r in H),
               sum(r['chord'] == 'True' for r in H), sum(r['endpoint'] == 'True' for r in H), sum(r['ties'] == 'True' for r in H),
               sum(r['ref'] == 'eq' for r in R), sum(r['ref'] == 'budget' for r in R))
        degs = '%d/%d/%d' % tuple(sum(r['deg'] == d for r in H) for d in ('point', 'segment', '2d'))
        nf = sum(r['errs'] != '[]' for r in R); rat = [float(r['ratio']) for r in H if r['ratio']]
        print('%s\t%s\t%s\t%s\t%s\t%s\t%d' % (kk[0], kk[1], '\t'.join(map(str, row)), degs, max([int(r['dXbits']) for r in H] or [0]),
                                            ('%.4f' % max(rat)) if rat else '-', nf))
        for i, v in enumerate(row + (nf,)): tot[i] = tot.get(i, 0) + v
    print('TOTAL\t\t' + '\t'.join(str(tot[i]) for i in range(len(tot))))
    fl = [r for r in recs if r['errs'] != '[]']
    for r in fl[:50]: print('FAIL', r['sub'], r['bits'], r['case'], r['errs'])
    print('CH total=%d failures=%d VERDICT %s (TEST)' % (len(recs), len(fl), 'ALL-PASS' if not fl else 'FAIL'))

if __name__ == '__main__':
    print('# PT019-Q107 python %s %s; recursion limit %d; poly45 v2 sha %s' % (sys.version.split()[0], platform.platform(),
          sys.getrecursionlimit(), PIN['poly45.py']))
    a = sys.argv[1:]
    if a[0] == 'dc': mode_dc(int(a[1]), int(a[2]))
    elif a[0] == 'cells': print('\n'.join('%s %s %d' % c for c in cells()))
    elif a[0] == 'ch': mode_ch(int(a[1]), a[2], a[3], a[4], a[5])
    elif a[0] == 'chsum': mode_chsum(a[1:])
