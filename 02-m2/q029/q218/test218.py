"""PT019-Q218 (Hesper, A03) test218.py -- joint regression of the G6 TEST candidate cl7chain_v6-lr7 (swap218.setup: cl7chain_v5-test
+ d4cl7 L28 R7 exit -> lr7bind6.lr7_read = LR7-IP).  WEB OFF, stdlib only, assertions ON:  python3.12 -I -B -u test218.py SECTION ...
stdout is deterministic (compared byte for byte between runs); wall-clock times go to stderr only ('TIME ...').
 N KIND E SEED NN   natural: the Q213 S generator (same code, same seeds: rng = Random(1000 E + SEED), KIND chain | low) through the
                    full dispatch7 under v6.  Per input: dim, exit (LR2-SQ / ZR / LR7 = the replaced table exit), certificate.
                    Per LR7 exit call: integer certificate (a, D) of LR7-IP, family_prep calls and plane7._CACHE size during the v6
                    call (must be 0 / 0), lr7ip nodes per depth, lr7ip max bit width, bitlen(D), max bitlen(u); then the frozen old
                    exit plane7.r7_read on the same (A, x, u): (a, D), table polygons; feasibility equal; both pass 7 min >= D.
                    Cross-check against the Q213 frozen route of the same u (q213/t1/*.txt, matched by the u hash).
 D WHAT E           directed boundaries:  xs0chain = chain_zr(fam(Q), x = XS[0] = (3,5,11)) as Q211 T4 (Q211 v5: MemoryError in
                    the table route); xs0disp = dispatch7(sorted u of XS[0]) (natural, Q213: dim 4 -> LR2-SQ) plus the adapter called
                    directly on that dispatch tail, compared with old r7_read (small L);  a00 = A00 family A* = ((1,0),(0,1),(1,1),
                    (2,1),(Q-2,1),(Q-1,1)), x = (1,2): adapter and d4cl7.witness; old r7_read only for E <= 12.
 ILL                four illegal entries (non-primitive x, zero component of A x, u != A x, rank A < 2) -> R7DomainError on the new
                    and the old exit; unexpected lr7ip status (stubbed, incl. one forged status) -> RuntimeError('LR7: unexpected solver status ..'); NONE (stubbed) -> None -> R7NoClosedTime.
 ACC                operation accounting by counting integers on the exact source expressions (closed acceptance of lr7bind6 L37,
                    d4cl7.ok, lr7ip.accept, lr7ip.solve L325 box / congruence asserts) and the adapter interface checks."""
import sys, os, hashlib, random, signal, math, time, ast, re, glob
from math import gcd
R = '/tmp/pt019a/02-m2/q029'; H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import swap218
G, U2 = swap218.setup(banner=False)
import dispatch7 as DP, plane7 as P7, d4cl7 as D4, lr7bind6 as LB, threefcl7 as T, g7
assert sys.flags.optimize == 0 and sys.flags.isolated == 1, 'run with python3.12 -I (assertions on, no -O)'
try:
    assert False; ASSERTS = False
except AssertionError: ASSERTS = True
assert ASSERTS
def h16(s): return hashlib.sha256(str(s).encode()).hexdigest()[:16]
def closed(u, a, D): return 0 < a < D and all(7 * min(a * v % D, D - a * v % D) >= D for v in u)
def bl(v): return abs(v).bit_length()
print('config cl7chain_v6-lr7 | python %s | flags isolated=%d optimize=%d asserts=%s | d4cl7 %s | lr7bind6 %s | lr7ip %s | plane7 %s' % (
    sys.version.split()[0], sys.flags.isolated, sys.flags.optimize, ASSERTS,
    *(hashlib.sha256(open(m.__file__, 'rb').read()).hexdigest()[:16] for m in (D4, LB, LB.lr7ip, P7))))

FP = [0]; _fp = P7.family_prep
def family_prep(A):
    FP[0] += 1; return _fp(A)
P7.family_prep = family_prep                  # counter (same object returned); plane7.r7_read looks family_prep up in the module
WIT = []; _wit = D4.witness
def witness(u, A, x):                         # recorder at the (replaced) table exit; result unchanged
    fp0, t0 = FP[0], time.perf_counter()
    try: r = _wit(u, A, x); err = None
    except Exception as ex: r = None; err = ex
    st = LB.LAST[0] if LB.LAST else None
    WIT.append(dict(u=list(u), A=[tuple(rw) for rw in A], x=tuple(x), r=r, err=err, fp=FP[0] - fp0, cache=len(P7._CACHE),
                    st=st, s=time.perf_counter() - t0))
    if err is not None: raise err
    return r
D4.witness = witness
class Slow(Exception): pass
COK = {}
def _site(f): return '%s:%d' % (os.path.basename(f.f_code.co_filename), f.f_lineno)
_ok = D4.ok
def ok_counted(u, a, D):                      # d4cl7.ok: every caller site counted (d4cl7 L32, threefcl7 L57, dispatch7 L55, g2cl7_v4 ...)
    k = _site(sys._getframe(1)); COK[k] = COK.get(k, 0) + 1; return _ok(u, a, D)
D4.ok = ok_counted
_acc = LB.lr7ip.accept
def acc_counted(u, a, D, n=7):                # lr7ip.accept (solve L330)
    k = _site(sys._getframe(1)); COK[k] = COK.get(k, 0) + 1; return _acc(u, a, D, n)
LB.lr7ip.accept = acc_counted
def _line_no(mod, pat):
    L = open(mod.__file__).read().split('\n'); i = [k for k, l in enumerate(L) if pat in l]; assert len(i) == 1; return i[0] + 1
INLINE = {(os.path.realpath(LB.__file__), _line_no(LB, 'assert 0 < a < D and all(7 * min(')): 'lr7bind6.py:%d' % _line_no(LB, 'assert 0 < a < D and all(7 * min('),
          (os.path.realpath(P7.__file__), _line_no(P7, "'R7-EX violated'")): 'plane7.py:%d' % _line_no(P7, "'R7-EX violated'")}
_lr = LB.lr7_read
def lr7_read_counted(A, x, u=None):           # lr7bind6 L37 is straight-line on the OK path: executed iff a certificate is returned
    r = _lr(A, x, u)
    if r is not None: k = INLINE[(os.path.realpath(LB.__file__), _line_no(LB, 'assert 0 < a < D and all(7 * min('))]; COK[k] = COK.get(k, 0) + 1
    return r
LB.lr7_read = lr7_read_counted                # d4cl7.witness calls LB.lr7_read at run time
_r7 = P7.r7_read
def r7_read_counted(A, x, u=None):            # plane7 L150: executed iff r7_read returns a certificate (same argument)
    r = _r7(A, x, u)
    if r is not None: k = INLINE[(os.path.realpath(P7.__file__), _line_no(P7, "'R7-EX violated'"))]; COK[k] = COK.get(k, 0) + 1
    return r
P7.r7_read = r7_read_counted
def traced(f):                                # returns (value, exception); C_ok sites are counted by the wrappers above
    try: return f(), None
    except Exception as ex: return None, ex
def cok_str(): return 'C_ok %d {%s}' % (sum(COK.values()), ', '.join('%s %d' % kv for kv in sorted(COK.items())))
def _alarm(*_): raise Slow('budget')

def lr7info(st):
    if st is None: return 'lr7ip: none'
    return 'lr7ip status %s m=%s tried=%s nodes(d1..6)=%s maxbr=%s babai=%d hull=%d swaps=%d width=%d' % (
        st['status'], st.get('m'), st.get('tried'), st['stats'].nodes[1:7], st['stats'].maxbr[1:7], st['stats'].babai,
        st['stats'].hull, st['stats'].swaps, st['width'])

def old_exit(A, x, u, budget=600):
    P7._CACHE.clear(); fp0 = FP[0]; t0 = time.perf_counter()
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(budget)
    COK.clear(); r, exn = traced(lambda: P7.r7_read(A, x, u)); oldcok = dict(COK)
    if exn is None: res = 'ok'
    elif isinstance(exn, Slow): r, res = None, 'NOT FINISHED (%d s)' % budget
    elif isinstance(exn, MemoryError): r, res = None, 'NOT FINISHED (MemoryError)'
    else: r, res = None, '%s %s' % (type(exn).__name__, str(exn)[:60])
    signal.alarm(0); key = tuple(tuple(rw) for rw in A)
    if res != 'ok': oldcok = {}
    npoly = len(P7._CACHE[key]) if key in P7._CACHE else None; calls = FP[0] - fp0; P7._CACHE.clear()
    return r, res, npoly, calls, time.perf_counter() - t0, oldcok

def report_lr7(w, tag, cmp_old=True, budget=600):
    """one line per LR7 exit call (+ old exit on the same call)"""
    u, A, x, r = w['u'], w['A'], w['x'], w['r']; ok_new = r is not None and closed(u, *r)
    line = ('%s LR7 exit: A sha %s x=%s L=%d |x|_1=%s 21L=%d | cert a/D=%s (sha %s) closed %s bitlen(D)=%d max bitlen(u)=%d | v6 family_prep calls %d, '
            '_CACHE %d | %s' % (tag, h16(A), x if max(map(abs, x)) < 10 ** 12 else 'sha:' + h16(x), max(abs(a) + abs(b) for a, b in A),
                                abs(x[0]) + abs(x[1]), 21 * max(abs(a) + abs(b) for a, b in A),
                                ('%d/%d' % r) if r and r[1] < 10 ** 30 else 'big', h16(r), ok_new, bl(r[1]) if r else -1,
                                max(map(bl, u)), w['fp'], w['cache'], lr7info(w['st'])))
    sys.stderr.write('TIME %s lr7 %.4f s\n' % (tag, w['s']))
    out = dict(new=r, ok_new=ok_new, fp=w['fp'], cache=w['cache'], nodes=sum(w['st']['stats'].nodes[1:7]) if w['st'] else 0,
               width=w['st']['width'] if w['st'] else 0)
    if cmp_old:
        ro, res, npoly, calls, s, oc = old_exit(A, x, u, budget)
        sys.stderr.write('TIME %s old %.4f s\n' % (tag, s))
        ok_old = ro is not None and closed(u, *ro)
        line += ' || old r7_read: %s a/D=%s closed %s table polygons %s family_prep calls %d inner C_ok %s | feasibility equal %s | same (a,D) %s' % (
            res, ('%d/%d' % ro) if ro else None, ok_old, npoly, calls, oc, (ro is not None) == (r is not None) if res == 'ok' else 'n/a',
            ro == r)
        out.update(old=ro, ok_old=ok_old, feas_eq=(res == 'ok' and (ro is not None) == (r is not None)), same=(ro == r), npoly=npoly)
    print(line)
    return out

CK = {}
def q213_routes():
    m = {}
    for f in sorted(glob.glob(R + '/q213/t1/*.txt')):
        for l in open(f):
            g = re.match(r'u=([0-9a-f]{16}) .* how (\S+) ', l)
            if g: m[g.group(1)] = g.group(2)
    return m

def N(kind, e, seed, n):
    print('== N natural kind=%s Q=2^%d seed=%d n=%d (Q213 S generator) under cl7chain_v6-lr7' % (kind, e, seed, n))
    Q = 2 ** e; rng = random.Random(1000 * e + seed); got = 0; tries = 0; agg = {}; ref = q213_routes(); S = []; CK.clear()
    while got < n and tries < 400 * n:
        tries += 1
        if kind == 'pair':
            v1 = [rng.randint(0, 3) for _ in range(6)]; v0 = [rng.randint(-20, 20) for _ in range(6)]
            u = sorted(Q * a + b for a, b in zip(v1, v0))
        else:
            r = 6 - rng.choice((1, 2, 3)); A0 = [[rng.randint(0, 3) for _ in range(r)] for _ in range(6)]
            x0 = [rng.randint(Q // 8, Q // 4) for _ in range(r)]; u = sorted(sum(a * b for a, b in zip(rw, x0)) for rw in A0)
        if u[0] <= 0 or len(set(u)) < 6 or u[-1] <= 32: continue
        g = 0
        for v in u: g = gcd(g, v)
        if g != 1 or not g7.entry(u) or not g7.d_fails_all(u): continue
        if kind == 'low':
            lv = g7.lifts(u)
            if (g7.rank(list(lv)) if lv else 0) > 3: continue
        got += 1; WIT.clear(); P7._CACHE.clear(); fp0 = FP[0]; t0 = time.perf_counter()
        signal.signal(signal.SIGALRM, _alarm); signal.alarm(600)
        COK.clear(); out, exn = traced(lambda: DP.dispatch7(u, [])); res = 'ok' if exn is None else ('NOT FINISHED' if isinstance(exn, Slow) else '%s %s' % (type(exn).__name__, str(exn)[:60]))
        cok = cok_str(); CK.setdefault((out['dim'] if out else '?', 'LR7' if out and out['how'] == 'table' else (out['how'] if out else '?')), set()).add(sum(COK.values()))
        signal.alarm(0); sys.stderr.write('TIME N %s dispatch %.4f s\n' % (h16(u), time.perf_counter() - t0))
        how = out['how'] if out else res.split()[0]; ex = 'LR7' if how == 'table' else how
        k = (out['dim'] if out else '?', ex); agg[k] = agg.get(k, 0) + 1
        rf = ref.get(h16(u))
        print('u=%s max u=2^%.2f dim %s exit %s cert sha %s closed %s | %s | dispatch family_prep calls %d _CACHE %d | LR7 calls %d | Q213 frozen route %s%s' % (
            h16(u), math.log2(u[-1]), out['dim'] if out else '?', ex, h16((out['a'], out['D'])) if out else None,
            closed(u, out['a'], out['D']) if out else None, cok, FP[0] - fp0, len(P7._CACHE), len(WIT),
            rf, '' if rf is None or (rf == 'table') == (ex == 'LR7') else ' ROUTE-MISMATCH'))
        ws = list(WIT)
        for i, w in enumerate(ws): S.append(report_lr7(w, '  [%s#%d]' % (h16(u), i)))
    nt = len(S)
    print('N-SUM kind=%s Q=2^%d inputs=%d tries=%d (dim,exit) %s | LR7 exit calls %d: closed %d, old closed %d, feasibility equal %d, '
          'same (a,D) %d, v6 family_prep calls %d, v6 _CACHE max %d, lr7ip nodes max %d, width max %d, old table polygons max %s' % (
        kind, e, got, tries, dict(sorted(agg.items(), key=str)), nt, sum(s['ok_new'] for s in S), sum(s['ok_old'] for s in S),
        sum(s['feas_eq'] for s in S), sum(s['same'] for s in S), sum(s['fp'] for s in S), max([s['cache'] for s in S] or [0]),
        max([s['nodes'] for s in S] or [0]), max([s['width'] for s in S] or [0]), max([s['npoly'] or 0 for s in S] or [0])))
    print('N-COK kind=%s Q=2^%d C_ok per dispatch by (dim, exit): %s' % (kind, e, {k: sorted(v) for k, v in sorted(CK.items(), key=str)}))

def fam(Q): return [[1, 0, 0], [0, 1, 0], [Q, 1, 0], [Q + 1, 1, 0], [0, 0, 1], [1, 0, 1]]

def D(what, e):
    Q = 2 ** e
    print('== D %s Q=2^%d' % (what, e))
    if what == 'xs0chain':
        A = fam(Q); x = [3, 5, 11]; u = [sum(a * b for a, b in zip(rw, x)) for rw in A]
        perm = sorted(range(6), key=lambda k: u[k]); As = [A[k] for k in perm]; us = [u[k] for k in perm]
        WIT.clear(); P7._CACHE.clear(); fp0 = FP[0]; log = []; t0 = time.perf_counter()
        COK.clear(); (a_, D_, how), exn = traced(lambda: G.chain_zr(us, As, list(x), log)); assert exn is None, exn
        sys.stderr.write('TIME D xs0chain %d chain_zr %.4f s\n' % (e, time.perf_counter() - t0))
        print('chain_zr(fam(Q), XS[0]): exit %s cert sha %s closed %s bitlen(D)=%d | chain_zr (no dispatch7 L55) %s | family_prep calls %d _CACHE %d | LR7 calls %d | log %s' % (
            'LR7' if how == 'table' else how, h16((a_, D_)), closed(us, a_, D_), bl(D_), cok_str(), FP[0] - fp0, len(P7._CACHE), len(WIT),
            ' ; '.join(l[:110] for l in log)))
        for i, w in enumerate(list(WIT)):
            print('  tail A=%s x=%s' % (w['A'] if e < 60 else 'sha:' + h16(w['A']), w['x']))
            report_lr7(w, '  [xs0chain %d#%d]' % (e, i), cmp_old=False)
        L211 = open(R + '/q211/test211_run1.out').read().split('\n'); hd = [i for i, l in enumerate(L211) if l.startswith('== T4 Q=2^%d x=XS[0] Q210-tag=umn' % e)]
        tw = [l for l in L211[hd[0]:hd[0] + 9] if l.startswith('table route work') or l.startswith('chain_zr not completed')] if hd else ['Q211 line not found']
        print('  old exit on this call: not run here; Q211 v5 same job: %s' % ' | '.join(l[:150] for l in tw))
    elif what == 'xs0disp':
        u = sorted([3, 5, 11, 14, 3 * Q + 5, 3 * Q + 8]); WIT.clear(); P7._CACHE.clear(); fp0 = FP[0]; t0 = time.perf_counter()
        COK.clear(); out, exn = traced(lambda: DP.dispatch7(u, [])); assert exn is None, exn
        sys.stderr.write('TIME D xs0disp %d dispatch %.4f s\n' % (e, time.perf_counter() - t0))
        print('dispatch7(XS[0] u): dim %d exit %s cert sha %s closed %s | %s | family_prep calls %d _CACHE %d | LR7 calls %d' % (
            out['dim'], 'LR7' if out['how'] == 'table' else out['how'], h16((out['a'], out['D'])), closed(u, out['a'], out['D']), cok_str(),
            FP[0] - fp0, len(P7._CACHE), len(WIT)))
        A = [(3, 0), (5, 0), (11, 0), (14, 0), (0, 1), (3, 1)]; x = (1, 3 * Q + 5)
        assert [a * x[0] + b * x[1] for a, b in A] == u
        WIT.clear(); D4.witness(u, A, x)                       # directed: the dispatch tail handed to the new exit itself
        report_lr7(WIT[0], '  [xs0disp-tail %d]' % e)
    elif what == 'a00':
        A = [(1, 0), (0, 1), (1, 1), (2, 1), (Q - 2, 1), (Q - 1, 1)]; x = (1, 2); u = [a * x[0] + b * x[1] for a, b in A]
        assert u == [1, 2, 3, 4, Q, Q + 1]
        WIT.clear(); P7._CACHE.clear(); COK.clear(); r, exn = traced(lambda: D4.witness(u, A, x)); assert exn is None, exn
        print('A00 family: d4cl7.witness -> %s; A00 witness (1,7) closed %s | witness only (L32 + adapter + solve) %s' % ('ok' if r else r, closed(u, 1, 7), cok_str()))
        report_lr7(WIT[0], '  [a00 %d]' % e, cmp_old=(e <= 12))

def ILL():
    print('== ILL four illegal entries + status handling')
    A = [(1, 0), (0, 1), (1, 1), (2, 1), (30, 1), (31, 1)]
    cases = [('x non-primitive', A, (2, 4), None), ('zero component of A x', A, (1, -1), None),
             ('u != A x', A, (1, 2), [1, 2, 3, 4, 32, 34]), ('rank A < 2', [(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6)], (1, 2), None)]
    for name, AA, x, u in cases:
        P7._CACHE.clear(); fp0 = FP[0]
        try: LB.lr7_read(AA, x, u); new = 'no error'
        except P7.R7DomainError as ex: new = 'R7DomainError (%s)' % ex
        nc, nfp = len(P7._CACHE), FP[0] - fp0; P7._CACHE.clear()
        try: P7.r7_read(AA, x, u); old = 'no error'
        except P7.R7DomainError as ex: old = 'R7DomainError (%s)' % ex
        P7._CACHE.clear()
        print('%-24s new: %s | new family_prep calls %d _CACHE %d | old: %s | %s' % (
            name, new, nfp, nc, old, 'PASS' if new.startswith('R7DomainError') and old.startswith('R7DomainError') and nc == 0 and nfp == 0 else 'FAIL'))
    _solve = LB.lr7ip.solve; A2 = [(1, 0), (0, 1), (1, 1), (2, 1), (30, 1), (31, 1)]; x2 = (1, 2); u2 = [1, 2, 3, 4, 32, 33]
    for name, stub in (('status MAYBE', lambda u: dict(status='MAYBE')), ('status missing', lambda u: dict(a=1, D=7)),
                       ('non-dict', lambda u: ('OK', 1, 7)), ('NONE', lambda u: dict(status='NONE'))):
        LB.lr7ip.solve = stub
        try: r = LB.lr7_read(A2, x2, u2); res = 'returned %r' % (r,)
        except RuntimeError as ex: res = '%s (%s) %s' % (type(ex).__name__, ex, 'PASS' if type(ex) is RuntimeError and str(ex).startswith('LR7: unexpected solver status') else 'FAIL')
        except Exception as ex: res = '%s %s' % (type(ex).__name__, ex)
        try: _wit(u2, A2, x2); res2 = 'witness returned'
        except D4.R7NoClosedTime: res2 = 'witness R7NoClosedTime'
        except RuntimeError as ex: res2 = 'witness %s' % type(ex).__name__
        except Exception as ex: res2 = 'witness %s' % type(ex).__name__
        print('stubbed lr7ip.solve -> %-16s adapter: %s | %s' % (name, res, res2))
    LB.lr7ip.solve = lambda u: dict(status='FORGED', a=1, D=7)      # Q219-A02 sec. 3.2: one forged unexpected status -> RuntimeError
    try: LB.lr7_read(A2, x2, u2); ft = 'FAIL (no exception: forged status read as a certificate)'
    except RuntimeError as ex: ft = 'PASS' if type(ex) is RuntimeError and str(ex) == "LR7: unexpected solver status 'FORGED'" else 'FAIL (%r)' % ex
    except Exception as ex: ft = 'FAIL (%s)' % type(ex).__name__
    print('FORGED-STATUS test (status FORGED with a valid-looking a=1, D=7): RuntimeError raised -> %s' % ft)
    LB.lr7ip.solve = _solve
    print('real solve restored:', LB.lr7_read(A2, x2, u2), '| _CACHE', len(P7._CACHE))

class C(int):
    """counting integer: every arithmetic / comparison on a C is counted by kind; results stay C"""
    N = {'mul': 0, 'mod': 0, 'sub': 0, 'add': 0, 'cmp': 0, 'eq': 0, 'floordiv': 0}
    def _r(k, f):
        def g(s, o): C.N[k] += 1; return C(f(int(s), int(o)))
        return g
    def _c(k, f):
        def g(s, o): C.N[k] += 1; return f(int(s), int(o))
        return g
    __mul__ = _r('mul', lambda a, b: a * b); __rmul__ = _r('mul', lambda a, b: b * a)
    __mod__ = _r('mod', lambda a, b: a % b); __rmod__ = _r('mod', lambda a, b: b % a)
    __sub__ = _r('sub', lambda a, b: a - b); __rsub__ = _r('sub', lambda a, b: b - a)
    __add__ = _r('add', lambda a, b: a + b); __radd__ = _r('add', lambda a, b: b + a)
    __floordiv__ = _r('floordiv', lambda a, b: a // b)
    __neg__ = lambda s: C(-int(s))
    __lt__ = _c('cmp', lambda a, b: a < b); __le__ = _c('cmp', lambda a, b: a <= b)
    __gt__ = _c('cmp', lambda a, b: a > b); __ge__ = _c('cmp', lambda a, b: a >= b)
    __eq__ = _c('eq', lambda a, b: a == b); __ne__ = _c('eq', lambda a, b: a != b)
    __hash__ = int.__hash__
def cnt(f):
    for k in C.N: C.N[k] = 0
    v = f(); return v, dict((k, n) for k, n in C.N.items() if n)

def src_line(mod, pat):
    L = open(mod.__file__).read().split('\n'); i = [k for k, l in enumerate(L) if pat in l]; assert len(i) == 1, (pat, i); return i[0] + 1, L[i[0]].strip()

def ACC():
    print('== ACC operation accounting (counting integers on the exact source expressions)')
    u = [1, 2, 3, 4, 2 ** 55, 2 ** 55 + 1]; a, D_ = 1, 7
    uu, a7, D7 = [C(v) for v in u], C(a), C(D_)
    ln, s = src_line(LB, 'assert 0 < a < D and all(7 * min(')
    expr = s[len('assert '):]
    v, n = cnt(lambda: eval(expr, {'all': all, 'min': min, 'a': a7, 'D': D7, 'uu': uu}))
    print('lr7bind6.py L%d (new closed-certificate acceptance on the LR7 exit): %s -> %s counts %s' % (ln, expr, v, n))
    v, n = cnt(lambda: D4.ok(uu, a7, D7)); print('d4cl7.ok (caller acceptance, d4cl7 L32 / threefcl7 L57 / dispatch7, unchanged): %s counts %s' % (v, n))
    v, n = cnt(lambda: LB.lr7ip.accept(uu, a7, D7, C(7))); print('lr7ip.accept (inside solve, L330): %s counts %s' % (v, n))
    ln, s = src_line(LB.lr7ip, 'assert all(lo <= x <= hi for x in z) and all((j * w[i] - z[i]) % N == 0')
    box, cong = s[len('assert '):].split(' and all((')
    cong = 'all((' + cong
    r = LB.lr7ip.solve(u); w = [v // 1 for v in u]; m = r['m']; N = 7 * w[m]; z = [(r['j'] * wi) % N for wi in w]
    env = {'lo': C(w[m]), 'hi': C(6 * w[m]), 'z': [C(t) for t in z], 'j': C(r['j']), 'w': [C(t) for t in w], 'N': C(N), 'range': range}
    v, n = cnt(lambda: eval(box, dict(env, all=all))); print('lr7ip.py L%d box check: %s -> %s counts %s' % (ln, box, v, n))
    v, n = cnt(lambda: eval(cong, dict(env, all=all))); print('lr7ip.py L%d congruence assert: %s -> %s counts %s' % (ln, cong, v, n))
    # adapter interface checks: lr7_read with counting inputs and the solver stubbed to the known certificate (so only adapter work counts)
    A = [(C(1), C(0)), (C(0), C(1)), (C(1), C(1)), (C(2), C(1)), (C(2 ** 55 - 2), C(1)), (C(2 ** 55 - 1), C(1))]; x = (C(1), C(2))
    uA = [C(1), C(2), C(3), C(4), C(2 ** 55), C(2 ** 55 + 1)]
    _solve = LB.lr7ip.solve; LB.lr7ip.solve = lambda uu_: dict(status='OK', a=C(1), D=C(7))
    try: v, n = cnt(lambda: LB.lr7_read(A, x, uA))
    finally: LB.lr7ip.solve = _solve
    print('lr7_read total with solver stubbed (A00 family Q=2^55, x=(1,2)): %s counts %s' % (v, n))
    print('  = check_family (zero-row tests, 2x2 minors until the first nonzero, column asserts) + x primitive (gcd, not counted) + u=Ax (12 mul, 6 add) + 6 zero tests + u==Ax list compare (6 eq) + status tests (str) + the L37 acceptance above')
    print('ACC rule (Q217-A00 sec. 4): each closed-certificate acceptance on the new exit = 18 mul / 12 mod / 6 sub / 14 cmp; box checks, congruence asserts and interface checks are listed above separately')

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'N': N(a[1], int(a[2]), int(a[3]), int(a[4]))
    elif a[0] == 'D': D(a[1], int(a[2]))
    elif a[0] == 'ILL': ILL()
    elif a[0] == 'ACC': ACC()
