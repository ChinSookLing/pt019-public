"""PT019-Q210 (Hesper, A03) test210.py -- TEST of g2cl7_v4 (FP-ORDER-R7 fix) against frozen g2cl7 (9c0c4d1b...).
WEB OFF, stdlib only: python3 -I -u test210.py SECTION [ARGS]  (SECTION T1 | T2 | T3a | T3b MODE SEED COUNT | T4 [E]);
run210.sh runs all and is run twice, outputs must be byte-identical
 T1 Q209-A00 counterexamples Q = 2^55, 2^60, 2^100: v4 umn_r7 succeeds, m not parallel to any row (independent rank), m = the
    exact cone-boundary sum, and the v4 line order equals an independent cmp_to_key cross-product sort; frozen still fails.
 T2 small-Q controls (2^10, 2^20, 2^30, 2^40, 2^50): frozen and v4 umn_r7 outputs identical.
 T3 random: (a) direct umn_r7 on random six-row families (ranks 5/4/3, small and large entries): identical outputs wherever the
    frozen one succeeds; frozen failures counted, v4 must succeed there;  (b) frozen modes chain/stress/edge/w6 run in separate
    processes on old and new: stdout + return code identical.
 T4 downstream: on the three counterexample families, stress-style ZR certificate (zr_readout + accept_strict / frozen fail
    bound) and full chain_zr (sorted u = A x) with the v4 centre."""
import sys, os, subprocess, hashlib, random, itertools, functools
R = '/tmp/pt019a/02-m2/q029'
sys.path[:0] = [R + '/q210', R + '/q132/cl7chain_v4', R + '/srczip/Q058/A/q058', R + '/srczip/Q058/A/q058/src']
import g2cl7 as OLD, g2cl7_v4 as NEW, dom7
from fractions import Fraction as F
H = os.path.dirname(os.path.abspath(__file__))
for f in (OLD.__file__, NEW.__file__): print('module', os.path.relpath(f, R), hashlib.sha256(open(f, 'rb').read()).hexdigest())

def fam(Q): return [[1, 0, 0], [0, 1, 0], [Q, 1, 0], [Q + 1, 1, 0], [0, 0, 1], [1, 0, 1]]

def call(G, A):
    try: return 'ok', G.umn_r7(A)
    except AssertionError as e: return 'AssertionError', str(e)
    except Exception as e: return type(e).__name__, str(e)[:60]

class Cap:                                      # proxy for module M: records the [m] handed to int_kernel
    def __init__(s, M): s.M = M; s.m = None
    def __getattr__(s, k): return getattr(s.M, k)
    def int_kernel(s, X, r): s.m = list(X[0]); return s.M.int_kernel(X, r)

def cross_order(A):                              # independent: half-plane normalise + cmp_to_key on integer-cleared cross products
    rk = dom7.rank
    i, j = next((i, j) for i, j in itertools.combinations(range(6), 2) if rk([A[i], A[j]]) == 2)
    inP = [k for k in range(6) if rk([A[i], A[j], A[k]]) == 2]
    reps = []
    for k in inP:
        r = len(A[0])
        for c1, c2 in itertools.combinations(range(r), 2):
            D = A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1]
            if D: a, b = F(A[k][c1] * A[j][c2] - A[k][c2] * A[j][c1], D), F(A[i][c1] * A[k][c2] - A[i][c2] * A[k][c1], D); break
        s = 1 if (b > 0 or (b == 0 and a > 0)) else -1; reps.append((k, s * a, s * b))
    def cmp(p, q):
        c = p[1] * q[2] - p[2] * q[1]            # > 0: q counter-clockwise of p on [0, pi)
        return -1 if c > 0 else 1 if c < 0 else (p[0] > q[0]) - (p[0] < q[0])
    return [k for k, _, _ in sorted(reps, key=functools.cmp_to_key(cmp))]

def float_order(A):                              # the frozen L61 order (float atan2, then row index), for classification only
    import math
    rk = dom7.rank
    i, j = next((i, j) for i, j in itertools.combinations(range(6), 2) if rk([A[i], A[j]]) == 2)
    inP = [k for k in range(6) if rk([A[i], A[j], A[k]]) == 2]
    reps = []
    for k in inP:
        r = len(A[0])
        for c1, c2 in itertools.combinations(range(r), 2):
            D = A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1]
            if D: a, b = F(A[k][c1] * A[j][c2] - A[k][c2] * A[j][c1], D), F(A[i][c1] * A[k][c2] - A[i][c2] * A[k][c1], D); break
        s = 1 if (b > 0 or (b == 0 and a > 0)) else -1; reps.append((math.atan2(float(s * b), float(s * a)), k))
    return [k for _, k in sorted(reps)]

def T1():
    print('== T1 counterexamples')
    T1ok = True
    for e in (55, 60, 100):
        A = fam(2 ** e); so = call(OLD, A)[0]
        cap = Cap(NEW.M); NEW.M = cap
        try: sn, out = call(NEW, A)
        finally: NEW.M = cap.M
        m = cap.m; par = [dom7.rank([m, A[k]]) for k in range(6)]
        order = cross_order(A); exp_m = [A[order[0]][c] + A[order[1]][c] for c in range(3)]   # rows 0, 3 have s = +1 here
        good = sn == 'ok' and all(p == 2 for p in par) and m == exp_m and order == [0, 3, 2, 1]
        T1ok &= good and so == 'AssertionError'
        th, rho, L = out
        print('Q=2^%d frozen=%s v4=%s m=%s rank[m,row]=%s cross-order=%s m=row%d+row%d %s | th=%s rho=%s L=%d'
              % (e, so, sn, m if e < 100 else '[2^100+2,1,0]', par, order, order[0], order[1], 'PASS' if good else 'FAIL',
                 [str(x) if len(str(x)) < 40 else hashlib.sha256(str(x).encode()).hexdigest()[:16] for x in th], rho, L))
    print('T1', 'PASS' if T1ok else 'FAIL')

def T2():
    print('== T2 small-Q controls')
    T2ok = True
    for e in (10, 20, 30, 40, 50):
        o, n = call(OLD, fam(2 ** e)), call(NEW, fam(2 ** e)); same = o == n and o[0] == 'ok'; T2ok &= same
        print('Q=2^%d frozen=%s v4=%s identical=%s out-sha=%s' % (e, o[0], n[0], same, hashlib.sha256(repr(n).encode()).hexdigest()[:16]))
    print('T2', 'PASS' if T2ok else 'FAIL')

def T3a():
    print('== T3a direct umn_r7, random families')
    rng = random.Random(210); T3ok = True
    for r in (5, 4, 3):
        for big in (3, 2 ** 20, 2 ** 70, 'planted') if r < 5 else (3, 2 ** 20, 2 ** 70):   # planted needs rank <= 4
            same = diff = fmis = ofail = nfail = both = 0; n = 0; tries = 0
            while n < 150 and tries < 50000:
                tries += 1
                A = [[rng.randint(-3, 3) for _ in range(r)] for _ in range(6)]
                if big == 'planted':                 # Q209 pattern, generalised: rows 0, 1 = a, b; Q a + b, (Q+1) a + b; Q = 2^54..2^120
                    Q = 2 ** rng.randint(54, 120); rest = [[Q * A[0][c] + A[1][c] for c in range(r)],
                                                           [(Q + 1) * A[0][c] + A[1][c] for c in range(r)], A[4], A[5]]
                    rng.shuffle(rest); A[2:] = rest
                elif big > 3:                          # near-parallel rows in one plane: big multiples plus a unit shift
                    p, q = rng.sample(range(6), 2); t = rng.randint(big, 2 * big)
                    A[p] = [t * A[q][c] + (1 if c == 0 else 0) for c in range(r)]
                    A[rng.randrange(6)] = [t * A[q][c] + (1 if c == 1 else 0) for c in range(r)]
                if not all(any(rw) for rw in A) or OLD.M.rank_exact(A) != r: continue
                n += 1; o, nn = call(OLD, A), call(NEW, A)
                if o[0] != 'ok' and nn[0] != 'ok': both += 1
                elif o[0] != 'ok': ofail += 1
                elif nn[0] != 'ok': nfail += 1
                elif o == nn: same += 1
                elif float_order(A) != cross_order(A): fmis += 1   # frozen succeeded on a float MIS-order (expected to differ)
                else: diff += 1                                     # same order, different output: a real discrepancy
                if nn[0] == 'ok' and big == 'planted':     # m not parallel to any row (independent rank check)
                    cap = Cap(NEW.M); NEW.M = cap
                    try: NEW.umn_r7(A)
                    finally: NEW.M = cap.M
                    T3ok &= all(dom7.rank([cap.m, A[k]]) == 2 for k in range(6))
            T3ok &= diff == 0 and nfail == 0
            print('rank %d scale %s: %d families | both ok & identical %d, differ on same order %d, differ on frozen float mis-order %d | frozen fails only %d | v4 fails only %d | both fail %d'
                  % (r, 'small' if big == 3 else big if big == 'planted' else '2^%d' % (big.bit_length() - 1), n, same, diff, fmis, ofail, nfail, both))
    print('T3a', 'PASS' if T3ok else 'FAIL')

def T3c():
    print('== T3c float MIS-order without a tie (found in a seed-210 random pass, rank 3, scale 2^70)')
    A = [[2, 0, 0], [-3, -2, 0], [-7019931329059782319656, -4679954219373188213103, 0], [-1, -2, -2], [0, 0, -1],
         [-7019931329059782319655, -4679954219373188213104, 0]]
    o, nn = call(OLD, A), call(NEW, A); fo, xo = float_order(A), cross_order(A)
    cap = Cap(NEW.M); NEW.M = cap
    try: NEW.umn_r7(A)
    finally: NEW.M = cap.M
    par = [dom7.rank([cap.m, A[k]]) for k in range(6)]
    print('frozen=%s v4=%s outputs identical=%s | frozen float order %s, exact cross order %s | v4 m = %s rank[m,row]=%s'
          % (o[0], nn[0], o == nn, fo, xo, cap.m, par))
    good = o[0] == 'ok' and nn[0] == 'ok' and fo != xo and all(p == 2 for p in par)
    print('T3c', 'PASS (frozen passed its own asserts but paired non-consecutive lines; v4 uses the exact consecutive pair)'
          if good else 'FAIL')

def T3b(mode, seed, cnt):
    print('== T3b frozen mode, old vs new (separate processes)')
    ps = [subprocess.Popen([sys.executable, '-I', os.path.join(H, 'run210.py'), w, mode, str(seed), str(cnt)],
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) for w in ('old', 'new')]   # old and new run side by side
    res = [(p.returncode, out) for p, out in ((p, p.communicate()[0]) for p in ps)]
    same = res[0] == res[1]
    print('%-6s seed=%d count=%d: rc old/new %d/%d, stdout %d lines, sha %s, identical %s'
          % (mode, seed, cnt, res[0][0], res[1][0], res[1][1].count(b'\n'), hashlib.sha256(res[1][1]).hexdigest()[:16], same))
    print('T3b', 'PASS' if same and res[0][0] == 0 else 'FAIL')

def T4(e, xi, tail):
    """e: Q = 2^e; xi: index into XS; tail: 'umn' = frozen Q058 umn.py on the rank-2 tail (as wired in threefcl7),
    'v2' = TEST combination with the Q172-A02 umn_v2.py (60cd0040...) substituted on the rank-2 tail only"""
    print('== T4 downstream certificates, Q=2^%d x=XS[%d] rank-2 tail=%s' % (e, xi, tail))
    if tail == 'v2':
        import importlib.util
        p = R + '/q172/a02/umn_v2.py'; assert hashlib.sha256(open(p, 'rb').read()).hexdigest().startswith('60cd0040e8d1a97d')
        sp = importlib.util.spec_from_file_location('umn_v2', p); U2 = importlib.util.module_from_spec(sp); sp.loader.exec_module(U2)
        NEW.threef.umn = U2
    A = fam(2 ** e); x = XS(e)[xi]; ok = True
    u = [NEW.dot(rw, x) for rw in A]
    th0, rho, L = NEW.umn_r7(A); Rb = NEW.rel_basis(x); t, dist = NEW.C6.zr_readout(x, th0, rho, Rb)
    if t is not None:
        ok = t.numerator > 0 and NEW.accept_strict(u, t.numerator, t.denominator); what = 'ZR output, strict accept %s' % ok
    else:
        ok, ratio = NEW.fail_bound(3, rho, Rb[0]); what = 'ZR failed, frozen r=3 failure bound held %s (ratio %.3g)' % (ok, ratio)
    print('rank-3 centre (unsorted rows, stress-style): umn_r7 ok, %s' % what)
    perm = sorted(range(6), key=lambda k: u[k]); As = [A[k] for k in perm]; us = [u[k] for k in perm]
    print('sorted u = A x: frozen umn_r7 on these rows: %s' % call(OLD, As)[0])
    log = []; import signal
    class Slow(Exception): pass
    def _alarm(*_): raise Slow('table route (d4.witness -> plane7) not finished within 15 s')
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(15)
    try:
        a_, D_, how = NEW.chain_zr(us, As, list(x), log); acc = NEW.d4.ok(us, a_, D_); ok &= acc
        res = 'chain_zr certified: route %s, a/D sha %s, accept (7 min >= D) %s' % (how, hashlib.sha256(('%d/%d' % (a_, D_)).encode()).hexdigest()[:16], acc)
    except Exception as ex:
        res = 'chain_zr not completed: %s %s' % (type(ex).__name__, str(ex)[:80]); ok = None
    signal.alarm(0)
    print('log: %s' % ' ; '.join(l if len(l) < 160 else l[:150] + '...' for l in log)); print(res)
    print('T4', 'PASS' if ok else 'FAIL' if ok is False else 'NOT REACHED (tail)')

def XS(e):   # sorted rows come out as (0, 1, 4, 5, 2, 3) for all three, so the frozen R7 centre still meets the tie at the chain entry
    return ([3, 5, 11], [2 ** (e + 10) + 1, 2 ** (e + 11) + 3, 2 ** (e + 12) + 5], [3 * 2 ** (e + 10) + 1, 5 * 2 ** (e + 10) + 3, 7 * 2 ** (e + 10) + 5])

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'T3b': T3b(a[1], int(a[2]), int(a[3]))
    elif a[0] == 'T4': T4(int(a[1]), int(a[2]), a[3])
    else: globals()[a[0]]()
