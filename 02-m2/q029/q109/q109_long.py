"""PT019-Q109 (Hesper, A03) long-input / plane-low regression on the CL6 chain path (TEST).
usage: python3 -I q109_long.py v1|v2 FAMILY OUT.tsv
  v1 -> imports run/chain6_v5.py (A49 package = frozen v0.1 zip, poly45 22fa8940..., recursive egcd)
  v2 -> imports run/chain6_v6.py (A49 package = Q109 zip a67b381d..., poly45 a9ce1a4c..., iterative egcd)
Both are the chain modules themselves (cl7load v3.1, SHA/AST/capability checks); nothing is patched.
Entries per input V (normalized: gcd, abs, distinct, sorted -- the form the chain passes):
  E1 = CL.a49_select(V): the exact call made in certify2 (wrapper pins return type and checks 6*min>=D on |V|)
  E2 = certify2(V, A, (1,0)) with A rows (V_i, w_i), w = (1,2,3,5,8): the real CL6 rank-2 endpoint (F5-INT centre,
       umn.construct, |x|_1 = 1 <= 15L -> sub-threshold A49 'table' route, then M.ok_closed + check6). umn.construct uses
       math.atan2 on the rows, so E2 is limited to |V_i| < 1e308 (float range); larger V are not run on E2 (stated limit).
  CERT = independent closed integer certificate on V and on the signed U: 0<a<D and 6*min(r, D-r) >= D, r = a*v mod D.
FAMILY: fib  -> Q087/Q090 plane p=(0,-1,0,1,0), q=(-1,-5,-5,-6,-8), U = F_n p - F_{n-1} q  (Q090 COUNTEREXAMPLE family)
        pl   -> plane-low inputs from work/plane_low_inputs.tsv (U<TAB>Z<TAB>D)
        pllong -> for each plane-low input, its plane (p,q) as read by select (plane_time), U' = F_n p + F_{n-1} q, n=1100,2000"""
import sys, os, math, time, platform
HERE = os.path.dirname(os.path.abspath(__file__)); RUN = os.path.join(HERE, 'run'); sys.path.insert(0, RUN)
var, fam, out = sys.argv[1], sys.argv[2], sys.argv[3]
sys.argv = [sys.argv[0]]
if var == 'v1': import chain6_v5 as C
else: import chain6_v6 as C
P45 = C.CL.p['a49'].mods['poly45']; PSHA = C._sha(P45.__file__)
assert PSHA == {'v1': '22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0',
                'v2': 'a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e'}[var]
W = (1, 2, 3, 5, 8)
def fib(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a
def norm(U):
    g = math.gcd(*U); return sorted({abs(v) // g for v in U})
def cert(vals, a, D): return 0 < a < D and all(6 * min(a * v % D, D - a * v % D) >= D for v in vals)
def run1(tag, U):
    V = norm(U); row = [tag, str(max(V).bit_length())]
    t0 = time.time()
    try:
        r = C.CL.a49_select(tuple(V)); a, D = r.time.numerator, r.time.denominator
        row += ['OK', r.branch, '%d' % D.bit_length(), str(int(cert(V, a, D))), str(int(cert([abs(x) for x in U], a, D))),
                __import__('hashlib').sha256(('%d/%d' % (a, D)).encode()).hexdigest()[:16], '%s/%s' % (a, D) if D.bit_length() <= 64 else 'a%d/D%d' % (a % 10**9, D % 10**9)]
    except RecursionError as e: row += ['RecursionError', '-', '-', '-', '-', '-', '-']
    except Exception as e: row += ['EXC:' + type(e).__name__, '-', '-', '-', '-', '-', repr(e)[:80]]
    row.append('%.3f' % (time.time() - t0))
    if max(V) < 10**300:
        A = [(V[i], W[i]) for i in range(5)]
        try:
            how, a2, D2, L = C.certify2(V, A, (1, 0)); row += ['OK', how, str(int(cert(V, a2, D2))),
                                                               str(int(how == 'table' and C.A49TAB[-1][0] == tuple(V)))]
        except C.A49Fail as e: row += ['A49Fail:' + ('RecursionError' if 'RecursionError' in str(e) else 'other'), '-', '-', '-']
        except RecursionError: row += ['RecursionError', '-', '-', '-']
        except Exception as e: row += ['EXC:' + type(e).__name__, '-', '-', '-']
    else: row += ['not-run(float range)', '-', '-', '-']
    return row
rows = []
if fam == 'fib':
    p, q = (0, -1, 0, 1, 0), (-1, -5, -5, -6, -8)
    NS = list(range(900, 980, 10)) + list(range(980, 1011)) + list(range(1100, 1500, 50)) + list(range(1500, 5001, 500)) + [10000]
    for n in NS: rows.append(run1('fib n=%d' % n, [fib(n) * x - fib(n - 1) * y for x, y in zip(p, q)]))
elif fam == 'pl':
    for ln in open(os.path.join(HERE, 'work', 'plane_low_inputs.tsv')):
        U = list(map(int, ln.split('\t')[0].split(','))); rows.append(run1('pl ' + ln.split('\t')[0], U))
elif fam == 'pllong':
    sys.path.insert(0, os.path.join(RUN, 'ext', 'a49v2')); import selector as S   # plain import, only to read the plane (p,q)
    cap = []; orig = S.plane_time
    def pt(U, p, q): cap.append((tuple(p), tuple(q))); return orig(U, p, q)
    S.plane_time = pt
    for ln in open(os.path.join(HERE, 'work', 'plane_low_inputs.tsv')):
        U = list(map(int, ln.split('\t')[0].split(','))); cap.clear(); r = S.select(U); assert r.branch == 'plane-low'
        p, q = cap[-1]
        for n in (1100, 2000):
            for s in (1, -1):
                U2 = [fib(n) * x + s * fib(n - 1) * y for x, y in zip(p, q)]
                if all(U2) and len(set(map(abs, U2))) == 5: break
            rows.append(run1('pllong %s n=%d s=%d' % (ln.split('\t')[0], n, s), U2))
hdr = ['input', 'maxbits', 'E1', 'branch', 'Dbits', 'certV', 'certU', 'thash', 'time', 'sec', 'E2', 'E2route', 'E2cert', 'E2viaA49']
with open(out, 'w') as f:
    f.write('# var=%s poly45=%s python=%s recursionlimit=%d family=%s\n' % (var, PSHA, platform.python_version(), sys.getrecursionlimit(), fam))
    f.write('\t'.join(hdr) + '\n')
    for r in rows: f.write('\t'.join(r) + '\n')
print('done', var, fam, len(rows))
