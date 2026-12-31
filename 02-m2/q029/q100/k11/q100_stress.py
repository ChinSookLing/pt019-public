"""PT019-Q100 (Hesper, TEST only): large-bitlength stress test of Opus's frozen poly45 v2 (PT019-Q093-A02, iterative egcd).
Code under test is used byte-unchanged from PT019-Q093-A02.zip (sha256 adecff10...e5f2):
  opus/a49v2/poly45.py  a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e  (v2, iterative egcd)
  opus/a49/poly45.py    22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0  (frozen v1, recursive egcd; crash records only)
  opus/a49*/lattice.py  da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb
  opus/a49*/selector.py 43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad
This file never edits them. Counting wraps the module attribute egcd with a pass-through wrapper that calls the original
function, returns its result unchanged and adds the Euclid step count of (a, b) (a pure function of the inputs).
Modes:
  plan PROFILE                 print task ids (one per line), PROFILE = pilot | full
  task ID OUTFILE              run one task, write TSV rows + '#end ID rows=N fail=F' (atomic via .part)
  summary FILE...              merge per-task TSVs into a summary (counts of fail, max iters/bound ratio, crash table)
Per row: task, case, bits, noexc, ref_ok, iters, bound, iter_ok, info, secs.  ref = independent reference
(egcd: math.gcd + Bezout identity + own Euclid; rule: own A45 hit search + Bezout from pow(); select: closed certificate).
Bound column: Q084-A00 per-select egcd bound 24*lam + 8L + 200 evaluated with L dropped (24*lam + 200, stricter since
L >= 0), lam = floor(log2 max|input|) -- used here as a per-call / per-select yardstick; TEST, not a PROOF claim.
Big integers are never converted to decimal str (CPython 4300-digit limit); only bit lengths and sha256 of bytes."""
import sys, os, hashlib, random, math, time, importlib.util
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__)); OP = os.path.join(HERE, 'opus')
PIN = {'a49/poly45.py': '22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0',
       'a49v2/poly45.py': 'a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e',
       'a49/lattice.py': 'da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb',
       'a49v2/lattice.py': 'da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb',
       'a49/selector.py': '43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad',
       'a49v2/selector.py': '43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad'}
for f, h in PIN.items():
    assert hashlib.sha256(open(os.path.join(OP, f), 'rb').read()).hexdigest() == h, ('PIN', f)

def load(d, f, name):
    s = importlib.util.spec_from_file_location(name, os.path.join(OP, d, f)); m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m); return m
P1 = load('a49', 'poly45.py', 'poly45_frozen')     # recursive (crash records only)
P2 = load('a49v2', 'poly45.py', 'poly45_v2')       # under test
LT = load('a49v2', 'lattice.py', 'lattice_v2')
PP, QQ = (0, -1, 0, 1, 0), (-1, -5, -5, -6, -8)     # Q087 / Q093 long-mode plane
DEFAULT_LIMIT = sys.getrecursionlimit()

# ---------- independent references ----------
def ref_steps(a, b):
    n = 0
    while b: a, b = b, a % b; n += 1
    return n
def ref_egcd(a, b):  # own Euclid, written independently (floor division, tuple form)
    r0, r1, s0, s1, t0, t1 = a, b, 1, 0, 0, 1
    while r1 != 0:
        qq = r0 // r1
        r0, r1 = r1, r0 - qq * r1; s0, s1 = s1, s0 - qq * s1; t0, t1 = t1, t0 - qq * t1
    if r0 < 0: r0, s0, t0 = -r0, -s0, -t0
    return r0, s0, t0
def bez_pow(a, b):  # Bezout via modular inverse, needs gcd(a, b) = 1 and b != 0
    m = abs(b)
    if m == 1: return 0, (1 if b > 0 else -1)
    al = pow(a, -1, m); be = (1 - al * a) // b; assert al * a + be * b == 1; return al, be
def ref_rule(p, q, a, b):  # own A45 first-hit search on the same polygon list; t from an independent Bezout pair
    al, be = bez_pow(a, b)
    for k, P in P2.polygons(p, q):
        hs = [b * x - a * y for x, y in P]; m = min(hs); M = max(hs); j = math.ceil(m)
        if j > M: continue
        im = hs.index(m); iM = hs.index(M)
        X = P[im] if m == M else tuple(P[im][c] + (j - m) / (M - m) * (P[iM][c] - P[im][c]) for c in (0, 1))
        return (al * X[0] + be * X[1]) % 1, k, X
    return None
def closed_ok(U, t):
    n, d = t.numerator, t.denominator
    return all(6 * min(u * n % d, d - u * n % d) >= d for u in U)
def lam_of(*xs): return max(1, max(abs(x) for x in xs)).bit_length() - 1
def bound(*xs): return 24 * lam_of(*xs) + 200
def hb(x): return hashlib.sha256(x.to_bytes((x.bit_length() + 8) // 8 + 1, 'big', signed=True)).hexdigest()[:12]
def fib_pair(n):  # (F_n, F_(n-1)), standard F_0 = 0, F_1 = 1, fast doubling
    def fd(k):
        if k == 0: return 0, 1
        a, b = fd(k >> 1); c = a * (2 * b - a); d = a * a + b * b
        return (d, c + d) if k & 1 else (c, d)
    fn, fn1 = fd(n); return fn, fn1 - fn

ROWS = []
def row(task, case, bits, noexc, ref_ok, iters, bnd, info, secs):
    it_ok = '' if (iters == '' or bnd == '') else ('1' if iters <= bnd else '0')
    ROWS.append('\t'.join(map(str, (task, case, bits, int(noexc), int(ref_ok), iters, bnd, it_ok, info, '%.3f' % secs))))

def check_egcd(task, case, a, b):
    t0 = time.time()
    try: g, x, y = P2.egcd(a, b); noexc = True; err = ''
    except Exception as e: noexc = False; err = type(e).__name__
    dt = time.time() - t0
    if not noexc:
        row(task, case, lam_of(a, b) + 1, False, False, '', '', 'EXC=' + err, dt); return
    st = ref_steps(a, b)
    ok = (g == math.gcd(a, b) and x * a + y * b == g and g >= 0 and (g, x, y) == ref_egcd(a, b) and (g, x, y) == LT.egcd(a, b))
    row(task, case, lam_of(a, b) + 1, True, ok, st, bound(a, b), 'g=%s' % hb(g), dt)

def rand_plane(rng):  # same construction as q093.py rand_plane
    while True:
        e = rng.choice([1, 2, 3, 5, 8, 13])
        v1 = [rng.randint(-e, e) for _ in range(5)]; v2 = [rng.randint(-e, e) for _ in range(5)]
        if LT.dot(v1, v1) * LT.dot(v2, v2) - LT.dot(v1, v2) ** 2 == 0: continue
        _, base = LT.lll([v1, v2], [v1, v2]); p, q = base
        if any(x == 0 and y == 0 for x, y in zip(p, q)): continue
        return tuple(p), tuple(q)

def check_rule(task, case, p, q, a, b, frozen_cmp):
    t0 = time.time()
    try: r = P2.rule(p, q, a, b); noexc = True; err = ''
    except Exception as e: noexc = False; err = type(e).__name__; r = None
    dt = time.time() - t0
    if not noexc: row(task, case, lam_of(a, b) + 1, False, False, '', '', 'EXC=' + err, dt); return
    ref = ref_rule(p, q, a, b)
    U = [a * x + b * y for x, y in zip(p, q)]
    if r is None: ok = ref is None; info = 'none'
    else:
        ok = ref is not None and r[0] == ref[0] and r[1] == ref[1] and r[2] == ref[2] and 0 <= r[0] < 1
        if all(u > 0 for u in U): ok = ok and closed_ok(U, r[0])
        info = 'tden_bits=%d' % r[0].denominator.bit_length()
    if frozen_cmp:  # frozen recursive rule as a second reference, recursion limit raised only for this call
        need = ref_steps(a, b) + 200; old = sys.getrecursionlimit()
        try:
            sys.setrecursionlimit(max(old, need)); rf = P1.rule(p, q, a, b); info += ';frozen_hi=%s' % ('eq' if rf == r else 'DIFF')
            ok = ok and rf == r
        except RecursionError: info += ';frozen_hi=RecursionError'
        finally: sys.setrecursionlimit(old)
    row(task, case, lam_of(a, b) + 1, True, ok, ref_steps(a, b), bound(a, b), info, dt)

# ---------- tasks ----------
BITS_P = [64, 256, 1024, 4096, 8192]
BITS_F = [64, 128, 256, 512, 1024, 2048, 4096, 8192, 16384, 32768, 65536, 131072, 262144, 524288, 1048576]
FIB_P = [100, 999, 1000, 1001, 5000, 12000]
FIB_F = [100, 998, 999, 1000, 1001, 1002, 1100, 1500, 3000, 5000, 10000, 12000, 25000, 50000, 100000, 200000, 400000,
         800000, 1500000]
def n_rand(bits, prof): return max(4 if prof == 'full' else 2, (200000 if prof == 'full' else 4000) * 64 // bits // 8)
def plan(prof):
    bits = BITS_P if prof == 'pilot' else BITS_F; fibs = FIB_P if prof == 'pilot' else FIB_F
    T = ['E0:edge']
    T += ['ER:%d:%s' % (b, prof) for b in bits]
    T += ['EF:%d' % n for n in fibs]
    T += ['RR:%d:%s' % (b, prof) for b in bits]
    T += ['RF:%d' % n for n in fibs]
    T += ['SV:%d' % n for n in ([1000, 3000] if prof == 'pilot' else [1000, 3000, 10000, 25000, 50000, 100000])]
    lims = [1000, 2000] if prof == "pilot" else [1000, 1500, 2000, 5000, 20000, 50000]
    pads = [0, 100] if prof == 'pilot' else [0, 1, 37, 100, 500]
    T += ['CR:%d:%d:%s' % (l, pd, ent) for l in lims for pd in pads for ent in ('egcd', 'rule')]
    T += ['CS:%s' % ('pilot' if prof == 'pilot' else 'full')]
    return sorted(T, key=lambda t: -est(t))  # heaviest first (wall = longest task), ties keep list order

def est(t):  # rough relative cost (sandbox-measured scaling, seconds); only orders the tasks
    p = t.split(':'); k = p[0]
    if k == 'EF': return 71.0 * (int(p[1]) / 2e5) ** 2
    if k == 'ER': b = int(p[1]); return 1.3 * (b / 65536) ** 2 * n_rand(b, p[2])
    if k == 'RR': b = int(p[1]); return 1.5 * (b / 65536) ** 2 * max(2, n_rand(b, p[2]) // 8)
    if k == 'RF': return 4.6 * (int(p[1]) / 1e5) ** 2
    if k == 'SV': return 23.0 * (int(p[1]) / 1e4) ** 2.6
    if k == 'CR': return 1.0 * (int(p[1]) / 2e4) ** 2
    return 1.0

def t_edge(task):
    cases = [(0, 0), (0, 5), (5, 0), (0, -5), (-5, 0), (1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (2 ** 4096, 0),
             (0, -(2 ** 8191)), (-(2 ** 8191) + 1, 2 ** 8191 - 1), (2 ** 8192, 2 ** 8192), (3 ** 5000, 2 ** 7000)]
    for i, (a, b) in enumerate(cases): check_egcd(task, 'edge%d' % i, a, b)

def t_rand(task, bits, prof):
    rng = random.Random(100 * 2 ** 32 + bits); n = n_rand(bits, prof)
    for i in range(n):
        a = rng.getrandbits(bits) | (1 << (bits - 1)); b = rng.getrandbits(bits - rng.randint(0, min(bits - 1, 64)))
        if rng.random() < 0.5: a = -a
        if rng.random() < 0.5: b = -b
        if i % 4 == 3: m = rng.getrandbits(min(bits, 256)) | 1; a, b = a * m, b * m  # common factor
        check_egcd(task, 'r%d' % i, a, b)

def t_fib(task, n):
    a, b = fib_pair(n)
    for nm, (x, y) in (('Fn,Fn-1', (a, b)), ('Fn,-Fn-1', (a, -b)), ('-Fn,Fn-1', (-a, b)), ('Fn-1,Fn', (b, a)),
                       ('Fn+1,Fn', (a + b, a))):
        check_egcd(task, nm, x, y)

def t_rrand(task, bits, prof):
    rng = random.Random(200 * 2 ** 32 + bits); n = max(2, n_rand(bits, prof) // 8); done = 0; tries = 0
    while done < n and tries < 50 * n:
        tries += 1; p, q = rand_plane(rng)
        a = rng.getrandbits(bits) | (1 << (bits - 1)); b = rng.getrandbits(bits) | (1 << (bits - 1))
        if rng.random() < 0.5: a = -a
        if rng.random() < 0.5: b = -b
        if math.gcd(a, b) != 1: continue
        check_rule(task, 'p%d' % done, p, q, a, b, frozen_cmp=bits <= 65536); done += 1
    if done < n: row(task, 'short', bits, True, False, '', '', 'only %d of %d planes' % (done, n), 0)

def t_rfib(task, n):
    a, b = fib_pair(n)
    check_rule(task, 'Fn,-Fn-1', PP, QQ, a, -b, frozen_cmp=n <= 100000)

class Counter:
    def __init__(s, f): s.f = f; s.calls = 0; s.iters = 0; s.maxit = 0
    def __call__(s, a, b):
        r = s.f(a, b); k = ref_steps(a, b); s.calls += 1; s.iters += k; s.maxit = max(s.maxit, k); return r

def t_select(task, n):
    sys.path.insert(0, os.path.join(OP, 'a49v2'))
    import selector as S, lattice as L, poly45 as PY
    assert hashlib.sha256(open(PY.__file__, 'rb').read()).hexdigest() == PIN['a49v2/poly45.py']
    assert hashlib.sha256(open(L.__file__, 'rb').read()).hexdigest() == PIN['a49v2/lattice.py']
    assert hashlib.sha256(open(S.__file__, 'rb').read()).hexdigest() == PIN['a49v2/selector.py']
    cl = Counter(L.egcd); L.egcd = cl; cp = Counter(PY.egcd); PY.egcd = cp
    a, b = fib_pair(n); U = [a * x - b * y for x, y in zip(PP, QQ)]
    t0 = time.time()
    try: r = S.select(U); noexc = True; err = ''
    except Exception as e: noexc = False; err = type(e).__name__
    dt = time.time() - t0
    if not noexc: row(task, 'select', max(U).bit_length(), False, False, '', '', 'EXC=' + err, dt); return
    ok = closed_ok(U, r.time)
    lam = lam_of(*U)
    row(task, 'select', max(U).bit_length(), True, ok, cl.iters, 24 * lam + 200,
        'branch=%s;Z=%s;D=%s;lattice_egcd_calls=%d;poly45_egcd_calls=%d;poly45_egcd_iters=%d;poly45_max=%d'
        % (r.branch, r.shortest_relation_squared, r.plane_determinant, cl.calls, cp.calls, cp.iters, cp.maxit), dt)

def deep(k, fn):
    if k == 0: return fn()
    return deep(k - 1, fn)

def t_crash(task, lim, pad, ent):
    """frozen recursive v1: smallest n with RecursionError for (F_n, F_(n-1)) at recursion limit lim, called under pad extra
    Python frames, entry egcd or rule; binary search (failure is monotone in n for this input family). v2 on n* returns."""
    fibs = {}
    def call(mod, n):
        a, b = fibs[n] if n in fibs else fibs.setdefault(n, fib_pair(n))
        if ent == 'egcd': return mod.egcd(a, b)
        return mod.rule(PP, QQ, a, -b)
    def fails(n):
        old = sys.getrecursionlimit(); sys.setrecursionlimit(lim)
        try: deep(pad, lambda: call(P1, n)); return False
        except RecursionError: return True
        finally: sys.setrecursionlimit(old)
    t0 = time.time(); lo, hi = 1, 2
    while not fails(hi) and hi < 4 * lim + 10: lo, hi = hi, hi * 2
    if not fails(hi): row(task, 'no-crash', '', True, True, '', '', 'lim=%d pad=%d no crash up to n=%d' % (lim, pad, hi), time.time() - t0); return
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if fails(mid): hi = mid
        else: lo = mid
    nstar = hi; a, b = fibs.get(nstar) or fib_pair(nstar)
    try:
        old = sys.getrecursionlimit(); sys.setrecursionlimit(lim); r2 = deep(pad, lambda: call(P2, nstar)); v2ok = True
    except Exception as e: v2ok = False; r2 = type(e).__name__
    finally: sys.setrecursionlimit(old)
    refok = v2ok and (ent != 'egcd' or r2 == ref_egcd(a, b))
    row(task, 'n*', fib_pair(nstar)[0].bit_length(), v2ok, refok, nstar - 1, '',
        'py=%s;lim=%d;pad=%d;entry=%s;frozen_first_RecursionError_n=%d;frozen_ok_n=%d;v2_on_n*=%s'
        % (sys.version.split()[0], lim, pad, ent, nstar, lo, 'returned' if v2ok else r2), time.time() - t0)

def t_crashscan(task, prof):
    """frozen v1 at the default limit: per n in a window, does egcd(F_n, F_(n-1)) raise? (shows the exact edge on this host)"""
    lim = DEFAULT_LIMIT
    for n in range(985, 1006) if prof == 'pilot' else range(960, 1041):
        a, b = fib_pair(n)
        try: P1.egcd(a, b); fr = 'returned'
        except RecursionError: fr = 'RecursionError'
        g = P2.egcd(a, b); ok = g == ref_egcd(a, b)
        row(task, 'n=%d' % n, a.bit_length(), True, ok, ref_steps(a, b), bound(a, b), 'lim=%d;frozen=%s;v2=returned' % (lim, fr), 0)

def run_task(tid, out):
    p = tid.split(':'); k = p[0]
    if k == 'E0': t_edge(tid)
    elif k == 'ER': t_rand(tid, int(p[1]), p[2])
    elif k == 'EF': t_fib(tid, int(p[1]))
    elif k == 'RR': t_rrand(tid, int(p[1]), p[2])
    elif k == 'RF': t_rfib(tid, int(p[1]))
    elif k == 'SV': t_select(tid, int(p[1]))
    elif k == 'CR': t_crash(tid, int(p[1]), int(p[2]), p[3])
    elif k == 'CS': t_crashscan(tid, p[1])
    else: raise SystemExit('unknown task ' + tid)
    fail = sum(1 for r in ROWS if r.split('\t')[3] != '1' or r.split('\t')[4] != '1' or r.split('\t')[7] == '0')
    with open(out + '.part', 'w') as f:
        f.write('\n'.join(ROWS) + '\n'); f.write('#end %s rows=%d fail=%d\n' % (tid, len(ROWS), fail))
    os.replace(out + '.part', out)

def summary(files):
    rows = []; ends = []
    for fn in files:
        for ln in open(fn):
            ln = ln.rstrip('\n')
            if ln.startswith('#end'): ends.append(ln)
            elif ln: rows.append(ln.split('\t'))
    nf = [r for r in rows if r[3] != '1' or r[4] != '1' or r[7] == '0']
    print('PT019-Q100 poly45 v2 stress summary (TEST only; nothing here is PROOF). python %s' % sys.version.split()[0])
    print('tasks %d, rows %d, failing rows %d' % (len(ends), len(rows), len(nf)))
    for kind in ('E0', 'ER', 'EF', 'RR', 'RF', 'SV', 'CR', 'CS'):
        R = [r for r in rows if r[0].split(':')[0] == kind]
        if not R: continue
        bits = [int(r[2]) for r in R if r[2]]
        rat = [int(r[5]) / int(r[6]) for r in R if r[5] and r[6]]
        print('%s rows=%d noexc=%d ref_ok=%d iter<=bound=%d/%d max_bits=%s max_iters/bound=%s max_secs=%s' % (
            kind, len(R), sum(r[3] == '1' for r in R), sum(r[4] == '1' for r in R), sum(r[7] == '1' for r in R),
            sum(r[7] in ('0', '1') for r in R), max(bits) if bits else '-', ('%.4f' % max(rat)) if rat else '-',
            max(r[9] for r in R) if R else '-'))
    print('frozen v1 crash records (CR: first n with RecursionError for (F_n, F_(n-1)); stack-frame dependent):')
    for r in rows:
        if r[0].startswith('CR:'): print('  ' + r[0] + '  ' + r[8])
    cs = [r for r in rows if r[0].startswith('CS:')]
    if cs:
        e = [r[1] for r in cs if 'frozen=RecursionError' in r[8]]
        print('CS default-limit scan: frozen raises at %d of %d n values; first %s; v2 returned on all, ref_ok %d/%d' % (
            len(e), len(cs), e[0] if e else '-', sum(r[4] == '1' for r in cs), len(cs)))
    for r in nf: print('FAIL ' + '\t'.join(r))
    print('VERDICT %s (TEST)' % ('ALL-PASS' if not nf else 'FAILURES=%d' % len(nf)))

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'plan': print('\n'.join(plan(a[1])))
    elif a[0] == 'task': run_task(a[1], a[2])
    elif a[0] == 'summary': summary(a[1:])
