"""PT019-Q211 (Hesper, A03) test211.py -- TEST of cl7chain_v5-test (swap211.py: g2cl7 -> g2cl7_v4, rank-2 tail umn.construct ->
umn_v2.construct, in memory).  WEB OFF, stdlib only.  python3 -I -u test211.py SECTION [ARGS]; run211.sh runs jobs211.txt, twice.
 T4 E XI TAG BUDGET   the 18 Q210 T4 downstream jobs (Q = 2^E, x = XS[XI], Q210 tail tag TAG in {umn, v2}):
        TAG umn -> run under cl7chain_v5-test (the 6 Q210 'consecutive-lines lemma violated' jobs are XI = 0, 1 here);
        TAG v2  -> Q210 method kept as cross-check (g2cl7_v4 + threefcl7.umn module rebound to umn_v2, frozen umn.construct untouched).
        Same printed lines as Q210 T4 plus: the rank-2 tail (A, x) handed to threefcl7.certify, frozen vs v2 construct on it, and
        the Q210 outcome of the same job (from q210/test210_run1.out).  BUDGET = wall seconds for chain_zr (SIGALRM).
 T5 E KIND BUDGET     directed near-parallel rank-2 tail inputs, Q = 2^E, through g2cl7.chain_zr (the full CL7 chain entry):
        KIND r3: rank-3 family Q210 fam(Q) with x = XS[1] (ZR fails, C3 to rank 2, rank-2 tail near-parallel, LR2-SQ route);
        KIND r2: rank-2 A = (1,0),(0,1),(1,1),(2,1),(Q,1),(Q+1,1), x = (s, p) = (21(2Q+4)+1, 1) (LR2-SQ route), rows sorted by u.
        For each: frozen chain (frozen g2cl7 umn_r7 for r3 + frozen umn.construct) outcome, and v5 outcome + independent re-check."""
import sys, os, hashlib, signal, time, importlib.util
H = os.path.dirname(os.path.abspath(__file__)); R = '/tmp/pt019a/02-m2/q029'; V4 = R + '/q132/cl7chain_v4'
sys.path.insert(0, H)
import swap211
from fractions import Fraction as F
from math import gcd

def fam(Q): return [[1, 0, 0], [0, 1, 0], [Q, 1, 0], [Q + 1, 1, 0], [0, 0, 1], [1, 0, 1]]
def XS(e):
    return ([3, 5, 11], [2 ** (e + 10) + 1, 2 ** (e + 11) + 3, 2 ** (e + 12) + 5], [3 * 2 ** (e + 10) + 1, 5 * 2 ** (e + 10) + 3, 7 * 2 ** (e + 10) + 5])
def h16(s): return hashlib.sha256(str(s).encode()).hexdigest()[:16]
def short(o): s = str(o); return s if len(s) < 120 else 'sha:' + h16(s) + ' (len %d)' % len(s)
class Slow(Exception): pass

def q210_outcome(e, xi, tag):
    L = open(R + '/q210/test210_run1.out').read().split('\n'); hd = '== T4 downstream certificates, Q=2^%d x=XS[%d] rank-2 tail=%s' % (e, xi, tag)
    i = L.index(hd); res = [l for l in L[i + 1:i + 7] if l.startswith('chain_zr')][0]
    return res

def frozen_construct(A):
    import umn
    U = swap211.ld('umn_frozen_copy', umn.__file__)            # fresh copy of the frozen module file (sha checked in setup)
    assert hashlib.sha256(open(U.__file__, 'rb').read()).hexdigest() == swap211.UMN_SHA
    try: return 'ok', U.construct(A)
    except AssertionError as ex: return 'AssertionError', str(ex)
    except Exception as ex: return type(ex).__name__, str(ex)[:60]

def table_work(At, big=10 ** 6):
    """exact size of the plane7.polygons list right after the first row with |a|+|b| > big (rows in family_prep order = At):
    prefix polygons computed by frozen plane7.polygons itself; for that row each window label of each polygon yields exactly one
    output polygon (plane7 v3 docstring, Lemma W), so the count is sum over P of the window length -- a lower bound on the work."""
    import plane7 as P7
    from math import ceil, floor
    rows = [tuple(r) for r in At]; j = next((i for i, (a, b) in enumerate(rows) if abs(a) + abs(b) > big), None)
    if j is None: return None
    res = P7.polygons(tuple(rows[:j])); a, b = rows[j]; vals = [0, a, a + b, b]; lo, hi = min(vals), max(vals) - 1; n = 0
    for lab, P in res:
        fs = [a * x + b * y for x, y in P]; k0 = max(lo, ceil(min(fs) - (1 - P7.TAU))); k1 = min(hi, floor(max(fs) - P7.TAU))
        n += max(0, k1 - k0 + 1)
    return j, rows[j], len(res), n

def run_chain(G, us, As, x, budget):
    import threefcl7 as T
    tail = []; _c = T.certify
    def cert(u, A, xx):
        tail.append((list(A), tuple(xx))); return _c(u, A, xx)
    T.certify = cert
    def _alarm(*_): raise Slow('chain_zr (table route d4.witness -> plane7) not finished within budget %d s' % budget)
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(budget); log = []; t0 = time.time()
    def go():
        a_, D_, how = G.chain_zr(us, As, list(x), log); return ('ok', a_, D_, how)
    try:
        try: out = go()
        except MemoryError: out = None                 # the partly built plane7 table is released when go() unwinds
    except Slow as ex: out = ('Slow', str(ex))
    except Exception as ex: out = (type(ex).__name__, str(ex)[:80])
    finally: signal.alarm(0); T.certify = _c
    if out is None:
        import plane7 as P7; P7._CACHE.clear()
        out = ('MemoryError', 'table route (d4.witness -> plane7.family_prep) exhausted the %s address-space cap' % os.environ.get('Q211_MEMCAP', '?'))
    sys.stderr.write('chain_zr wall %.1f s\n' % (time.time() - t0))
    return out, log, tail

def T4(e, xi, tag, budget):
    print('== T4 Q=2^%d x=XS[%d] Q210-tag=%s config=%s budget=%ds' % (e, xi, tag, 'cl7chain_v5-test' if tag == 'umn' else 'Q210 threef.umn=umn_v2 (cross-check)', budget))
    G, U2 = swap211.setup(swap_construct=(tag == 'umn'), banner=False)
    if tag == 'v2': G.threef.umn = U2
    A = fam(2 ** e); x = XS(e)[xi]; ok = True
    u = [G.dot(rw, x) for rw in A]
    th0, rho, L = G.umn_r7(A); Rb = G.rel_basis(x); t, dist = G.C6.zr_readout(x, th0, rho, Rb)
    if t is not None: ok = t.numerator > 0 and G.accept_strict(u, t.numerator, t.denominator); what = 'ZR output, strict accept %s' % ok
    else: ok, ratio = G.fail_bound(3, rho, Rb[0]); what = 'ZR failed, frozen r=3 failure bound held %s (ratio %.3g)' % (ok, ratio)
    print('rank-3 centre (unsorted rows): umn_r7 (v4) ok, %s' % what)
    perm = sorted(range(6), key=lambda k: u[k]); As = [A[k] for k in perm]; us = [u[k] for k in perm]
    out, log, tail = run_chain(G, us, As, x, budget)
    print('log: %s' % ' ; '.join(l if len(l) < 160 else l[:150] + '...' for l in log))
    for At, xt in tail:
        fc = frozen_construct(At); vc = U2.construct(At)
        print('rank-2 tail: A=%s x=%s | |x|_1=%d 21L=%d -> route %s | frozen umn.construct: %s | umn_v2.construct: ok w=%s'
              % (short(At), short(xt), abs(xt[0]) + abs(xt[1]), 21 * max(abs(a) + abs(b) for a, b in At),
                 'LR2-SQ' if abs(xt[0]) + abs(xt[1]) > 21 * max(abs(a) + abs(b) for a, b in At) else 'table',
                 fc[0] if fc[0] != 'ok' else 'ok (same as v2: %s)' % (fc[1] == vc), short(vc[0])))
        if abs(xt[0]) + abs(xt[1]) <= 21 * max(abs(a) + abs(b) for a, b in At):
            tw = table_work(At)
            if tw: print('table route work: plane7 family table after row %d %s (prefix %d polygons) has exactly %d polygons (log2 %.2f)'
                         % (tw[0], short(tw[1]), tw[2], tw[3], __import__('math').log2(tw[3])))
    if out[0] == 'ok':
        a_, D_, how = out[1:]; acc = G.d4.ok(us, a_, D_) and 0 < a_ < D_ and all(7 * min(a_ * v % D_, D_ - a_ * v % D_) >= D_ for v in us)
        ok &= acc; res = 'chain_zr certified: route %s, a/D sha %s, accept (7 min >= D) %s' % (how, h16('%d/%d' % (a_, D_)), acc)
    else:
        res = 'chain_zr not completed: %s %s' % out; ok = None
    print(res); print('Q210 same job: %s' % q210_outcome(e, xi, tag))
    print('T4', 'PASS' if ok else 'FAIL' if ok is False else 'NOT FINISHED (table route, %s)' % ('budget %d s' % budget if out[0] == 'Slow' else 'memory cap') if out[0] in ('Slow', 'MemoryError') else 'NOT REACHED')

def T5(e, kind, budget):
    Q = 2 ** e
    print('== T5 directed near-parallel rank-2 tail, Q=2^%d kind=%s budget=%ds' % (e, kind, budget))
    if kind == 'r3':
        A = fam(Q); x = XS(e)[1]
    else:
        A = [[1, 0], [0, 1], [1, 1], [2, 1], [Q, 1], [Q + 1, 1]]; x = [21 * (2 * Q + 4) + 1, 1]
    u = [sum(a * b for a, b in zip(rw, x)) for rw in A]; perm = sorted(range(6), key=lambda k: u[k])
    As = [A[k] for k in perm]; us = [u[k] for k in perm]
    g = 0
    for v in us: g = gcd(g, v)
    print('input: rank %d, sorted u strictly increasing %s, gcd(u)=%d, u sha %s' % (len(x), all(us[k] < us[k + 1] for k in range(5)), g, h16(us)))
    # frozen reference in a child process (frozen cl7chain_v4: frozen g2cl7 + frozen umn), same inputs
    import subprocess
    code = ('import sys; sys.path.insert(0, %r); import g2cl7 as G, hashlib\n'
            'us, As, x = %r, %r, %r\n'
            'try:\n  a, D, how = G.chain_zr(us, As, x, []); print("ok", how, hashlib.sha256(("%%d/%%d" %% (a, D)).encode()).hexdigest()[:16])\n'
            'except Exception as ex: print(type(ex).__name__, str(ex)[:80])\n') % (V4, us, As, list(x))
    try:
        fr = subprocess.run([sys.executable, '-I', '-c', code], capture_output=True, text=True, timeout=budget).stdout.strip()
    except subprocess.TimeoutExpired: fr = 'not finished within budget'
    print('frozen cl7chain_v4 chain_zr: %s' % fr)
    G, U2 = swap211.setup(swap_construct=True, banner=False)
    out, log, tail = run_chain(G, us, As, x, budget)
    print('log: %s' % ' ; '.join(l if len(l) < 160 else l[:150] + '...' for l in log))
    for At, xt in tail:
        fc = frozen_construct(At); w, v = U2.construct(At); L = max(abs(a) + abs(b) for a, b in At)
        dets = [a * w[1] - b * w[0] for a, b in At]   # w normal of m: l.w != 0 <=> l not parallel to m
        print('rank-2 tail: |x|_1=%d %s 21L=%d | frozen umn.construct: %s | umn_v2: all l.w != 0 %s, |v| distinct %d'
              % (abs(xt[0]) + abs(xt[1]), '>' if abs(xt[0]) + abs(xt[1]) > 21 * L else '<=', 21 * L,
                 fc[0] if fc[0] != 'ok' else 'ok (same as v2: %s)' % (fc[1] == (w, v)), all(vv != 0 for vv in v), len(set(map(abs, v)))))
    ok = None
    if out[0] == 'ok':
        a_, D_, how = out[1:]
        ok = 0 < a_ < D_ and all(7 * min(a_ * v % D_, D_ - a_ * v % D_) >= D_ for v in us)   # independent 7.14 re-check
        print('v5 chain_zr certified: route %s, a/D sha %s, independent closed acceptance %s' % (how, h16('%d/%d' % (a_, D_)), ok))
    else: print('v5 chain_zr not completed: %s %s' % out)
    print('T5', 'PASS' if ok else 'FAIL')

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'T4': T4(int(a[1]), int(a[2]), a[3], int(a[4]))
    elif a[0] == 'T5': T5(int(a[1]), a[2], int(a[3]))
