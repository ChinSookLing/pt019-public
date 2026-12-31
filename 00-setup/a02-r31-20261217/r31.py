"""PT019-R31-A02 (Opus) TEST harness, standard library only, exact integers/Fractions, deterministic LCG.
Part A: C14c = R24 sec. 2 five-runner formula (entry check, positive cases, off-entry MISS), trials vs bit cost.
Part B: C23 = candidate Reduce (G3a / G3b / G4 of R30-E sec. 3-4): entry, child list (signed rows, chosen indices, H),
        child-certificate SOURCE (C01 gate on the child, then C14b on the child; otherwise MISS), lift k < d, D10 record,
        original-row acceptance.  Comparison with C14b, C01 and the C05 vote bound on the same parent inputs.
python3 -I r31.py > r31.out"""
import sys
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from fractions import Fraction as F
from math import gcd, floor, ceil
from functools import reduce
from b30lib import dp_contig, execute

def margins(V, N, a, D):
    return tuple(N * min((a * v) % D, (-a * v) % D) - D for v in V)
def ok(V, N, a, D): return 0 < a < D and min(margins(V, N, a, D)) >= 0

# ---------------- Part A: C14c
def c14c(V):
    """entry: N = 5 (four rows), sorted distinct |v| = (1, K-6, K-3, K), K >= 1000, 5 | K.  returns (a, D) or None (MISS)"""
    if len(V) != 4: return None
    U = sorted(abs(v) for v in V)
    if len(set(U)) != 4 or U[0] != 1: return None
    K = U[3]
    if K < 1000 or K % 5 or U[1] != K - 6 or U[2] != K - 3: return None
    t = (ceil(F(7 * K, 30) - F(1, 5)) + F(1, 5)) / K
    return t.numerator, t.denominator

def partA():
    print('== A  C14c (R24 sec. 2): t* = (ceil(7K/30 - 1/5) + 1/5)/K on V = (1, K-6, K-3, K), K >= 1000, 5 | K, N = 5')
    pos = [(1, 994, 997, 1000), (-997, 1, 1000, -994), (1, 999, 1002, 1005), (1, 10 ** 6 - 6, 10 ** 6 - 3, 10 ** 6),
           (1, 5 * 10 ** 30 - 6, 5 * 10 ** 30 - 3, 5 * 10 ** 30)]
    for V in pos:
        r = c14c(V); a, D = r
        print('  positive V=%s -> t=%d/%d  accept=%s  margins=%s  | trials=1, bitlen(a)=%d bitlen(D)=%d'
              % (V if max(map(abs, V)) < 10 ** 7 else '(1, 5e30-6, 5e30-3, 5e30)', a, D, ok(V, 5, a, D),
                 margins(V, 5, a, D) if D < 10 ** 8 else 'all >= 0', a.bit_length(), D.bit_length()))
    neg = [(1, 989, 992, 995), (1, 995, 998, 1001), (1, 994, 996, 1000), (2, 994, 997, 1000), (1, 994, 997, 1000, 7)]
    for V in neg:
        r = c14c(V)
        info = ''
        if len(V) == 4:
            K = max(abs(v) for v in V); t = (ceil(F(7 * K, 30) - F(1, 5)) + F(1, 5)) / K
            info = '(formula outside entry would give %s: accept=%s)' % (t, ok(V, 5, t.numerator, t.denominator))
        print('  off-entry V=%s -> %s %s' % (V, 'MISS' if r is None else r, info))
    print('  cost: entry = sort + 4 comparisons + one mod-5 test; output = one ceil of 7K/30 - 1/5 (integer division) ;'
          ' verification = 4 products a*v and 4 reductions mod D ; trials = 1 (D12b)')

# ---------------- Part B: C23
def c23_child(V, d):
    """R30-E sec. 3-4 entries.  V signed, distinct |v|.  returns dict or None (entry fails)."""
    N = len(V) + 1; p = d // 2
    if d % 2 or p % 2 == 0 or p < 3: return None
    fixed = [i for i, v in enumerate(V) if v % d == 0]
    movers = [i for i, v in enumerate(V) if v % d]
    if not fixed or len(set(abs(v) for v in V)) != N - 1: return None
    X = [abs(V[i]) // d for i in fixed]
    units = [i for i in movers if gcd(V[i], d) == 1]
    evens = [i for i in movers if gcd(V[i], d) == 2]
    if len(units) + len(evens) != len(movers): return None
    r = len(evens)
    g3a = p >= 5 and 3 * p <= 2 * N < 4 * p and 2 * r == p - 3
    g3b = 3 * p - 1 <= N < 4 * p and r == p - 2
    if len(units) == 2 and (g3a or g3b):
        ia, ib = units; a, b = abs(V[ia]), abs(V[ib])
        for sg in (1, -1):
            z = sg * b
            if (a - z) % p == 0:
                h = abs(a - z) // p
                return dict(branch='G3a' if g3a else 'G3b', d=d, fixed=fixed, units=units, evens=evens, sign_b=sg,
                            H=h, child=X + [h])
        return dict(branch='G3a' if g3a else 'G3b', d=d, fixed=fixed, units=units, evens=evens, sign_b=None,
                    H=None, child=X)
    if len(units) == p and r == 0 and 2 * p <= N < 4 * p and (p - 1) * (4 * p - N) * (N - p + 1) <= 2 * N * p:
        u = abs(V[units[0]])
        Z = [(abs(V[i]) if (abs(V[i]) - u) % d == 0 else -abs(V[i])) for i in units]
        if all((w - u) % d == 0 for w in Z):
            for j in reversed(range(len(Z))):
                h = abs(sum(Z) - p * Z[j]) // d
                if h:
                    return dict(branch='G4', d=d, fixed=fixed, units=units, evens=evens, signs=[1 if w > 0 else -1 for w in Z],
                                j=units[j], H=h, child=X + [h])
    return None

def c01(U, N):                                    # unit-denominator gate: 2 <= d <= N with no multiple -> 1/d
    for dd in range(2, N + 1):
        if all(u % dd for u in U): return (1, dd)
    return None
def c14b(U, N):
    W = sorted(set(abs(u) for u in U))
    plan = dp_contig(W, N)
    if plan is None: return None
    t, _ = execute(plan, N)
    t = t - floor(t)
    return (t.numerator, t.denominator) if ok(W, N, t.numerator, t.denominator) else None

def child_cert(U):
    Nc = len(U) + 1
    for name, f in (('C01', c01), ('C14b', c14b)):
        r = f(U, Nc)
        if r and ok(U, Nc, *r): return name, r
    return None, None

def c23(V):
    N = len(V) + 1
    for d in range(6, 2 * N + 1, 4):              # d = 2p, p odd >= 3
        e = c23_child(V, d)
        if e is None: continue
        src, sc = child_cert(e['child'])
        if sc is None: return dict(e, status='MISS (no child certificate)', src=None)
        a0, D0 = sc
        for k in range(d):
            A, B = a0 + k * D0, d * D0
            if ok(V, N, A, B):
                return dict(e, status='HIT', src=src, sub=(a0, D0), Nc=len(e['child']) + 1, k=k, a=A, D=B,
                            margins=margins(V, N, A, B))
        return dict(e, status='LIFT FAILED (contradicts the R30-E claim)', src=src, sub=sc)
    return None

def c05_bound(V):                                 # some d with a nonempty fixed group and vote bound B_d < d
    N = len(V) + 1
    for d in range(2, 2 * N + 1):
        if not any(v % d == 0 for v in V): continue
        B = 0
        for v in V:
            if v % d:
                g = gcd(v, d); B += g * (-(-2 * d // (N * g)))
        if B < d: return d
    return None

seed = [31]
def rnd(k):
    seed[0] = (seed[0] * 6364136223846793005 + 1442695040888963407) % (1 << 64); return (seed[0] >> 11) % k

def gen(kind):
    """random primitive N = 8 inputs in the C23 entries (kind G3a: d=10; G3b, G4: d=6)"""
    d = 10 if kind == 'G3a' else 6
    while True:
        X = set()
        while len(X) < 4: X.add(1 + rnd(25))
        rows = [d * x for x in X]
        def unit():
            while True:
                w = 1 + rnd(400)
                if gcd(w, d) == 1: return w
        def even():
            while True:
                w = 2 * (1 + rnd(200))
                if gcd(w, d) == 2: return w
        if kind == 'G4':
            u = unit(); ms = []
            while len(ms) < 3:
                w = unit()
                if w % d in (u % d, (-u) % d): ms.append(w)
        else:
            ms = [unit(), unit(), even()]
        V = rows + ms
        if len(set(V)) != 7 or reduce(gcd, V) != 1: continue
        V = [v * (1 if rnd(2) else -1) for v in V]
        if c23_child(V, d) is None: continue
        return V

def partB():
    print('== B  C23 candidate Reduce on N = 8 inputs in the entries (signed, primitive, distinct |v|)')
    stats = {}; shown = 0; mat = {}
    for kind in ('G3a', 'G3b', 'G4'):
        st = dict(entry=0, child_cert=0, MISS=0, HIT=0, FAIL=0, C01=0, C05=0, unique=0)
        for _ in range(200):
            V = gen(kind); N = 8
            res = c23(V); st['entry'] += 1
            if res['status'] == 'HIT': st['HIT'] += 1; st['child_cert'] += 1
            elif res['status'].startswith('MISS'): st['MISS'] += 1
            else: st['FAIL'] += 1; st['child_cert'] += 1
            p01 = c01([abs(v) for v in V], N); p05 = c05_bound(V); pb = c14b(V, N)
            st['C01'] += p01 is not None; st['C05'] += p05 is not None
            hit23 = res['status'] == 'HIT'
            if hit23 and p01 is None and p05 is None and pb is None: st['unique'] += 1
            key = ('C14b' if pb else '-') + '/' + ('C23' if hit23 else '-')
            mat[key] = mat.get(key, 0) + 1
            if hit23 and shown < 3 and res['branch'] == kind:
                shown += 1
                print('  example %s: V=%s' % (kind, V))
                print('    D10: d=%d fixed idx=%s units idx=%s evens idx=%s %s H=%s child=%s N_c=%d child cert %d/%d (source %s)'
                      % (res['d'], res['fixed'], res['units'], res['evens'],
                         ('sign_b=%s' % res['sign_b']) if 'sign_b' in res else ('signs=%s j=%s' % (res['signs'], res['j'])),
                         res['H'], res['child'], res['Nc'], res['sub'][0], res['sub'][1], res['src']))
                print('    lift k=%d  t=%d/%d  residues=%s  margins=%s  accept=%s'
                      % (res['k'], res['a'], res['D'], tuple((res['a'] * v) % res['D'] for v in V), res['margins'],
                         ok(V, N, res['a'], res['D'])))
        stats[kind] = st
    for kind, st in stats.items():
        print('  %s: entry %d | child certificate obtained %d (MISS for lack of child cert %d) | final accept %d | lift failures %d'
              ' | parent C01 hits %d, C05 vote-bound hits %d | C23 unique (no C01, no C05 bound, no C14b) %d'
              % (kind, st['entry'], st['child_cert'], st['MISS'], st['HIT'], st['FAIL'], st['C01'], st['C05'], st['unique']))
    print('  C14b vs C23 on the same 600 inputs (C14b/C23): %s' % dict(sorted(mat.items())))

def partB2():
    print('== B2  R30-E worked inputs through the same pipeline')
    for V in ([20, 30, 40, 50, 1, 49, 48], [10, 30, 40, 50, 1, 11, 6], [12, 96, 138, 150, 35, 133, 139], [40, 110, 160, 300, 37, 73, 42]):
        res = c23(V)
        print('  V=%s -> %s branch=%s H=%s child=%s source=%s k=%s t=%s' % (V, res['status'], res['branch'], res['H'], res['child'],
              res.get('src'), res.get('k'), ('%d/%d' % (res['a'], res['D'])) if 'a' in res else '-'))
        pb = c14b(V, 8)
        print('       C14b on parent: %s ; C01: %s ; C05 bound d: %s' % (pb, c01([abs(v) for v in V], 8), c05_bound(V)))

partA(); partB(); partB2()
