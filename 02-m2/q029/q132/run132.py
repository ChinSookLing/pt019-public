"""PT019-Q132 (Hesper, A03) run132.py -- TEST driver for cl7chain_v4 (= Q130 cl7chain_v3 with plane7 v3, Q129-A02).
Derived from Q130 run130.py; adds: replay reference file (REF), chain mode, per-family family_prep timing (PRE.fam.tsv).
usage: python3 -I run130.py nat MODE SEED N PRE          MODE in edge | stress | w6 (g2cl7.mode_*, same args as Q126 run126)
       python3 -I run132.py replay PRE REF IDX[,IDX..|all] replay inputs (REF .out, u= lines) through dispatch7(u)
       python3 -I run132.py chain SEED N PRE REF            g2cl7.mode_chain(SEED, N); stdout compared with REF
       python3 -I run130.py dir DIM SEED COUNT PRE CAP_S   directed inputs of dim L = DIM (0 / 4 / 5) through dispatch7(u)
       python3 -I run130.py bad PRE                        malformed / out-of-domain inputs at each entry (expect DomainError7)
Outputs PRE.out (mode stdout or one line per input), PRE.tsv (per input), PRE.stats (json).  Every certificate re-checked here:
0 < a < D and 7 min >= D; eq = (7 min == D).  witness (R7) outcomes counted: ok / None / R7DomainError / other."""
import sys, os, time, io, contextlib, collections, json, random, traceback
from math import gcd
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'cl7chain_v4'))
import dom7 as DOM, dispatch7 as DP, g2cl7 as G, threefcl7 as T, d4cl7 as D4, plane7 as P7, cl7bind as CLB, g7
assert G.threef is T and T.d4 is D4 and DP.T is T and DP.G is G and G.DOM is DOM and T.DOM is DOM and DP.DOM is DOM
assert os.path.dirname(os.path.realpath(T.__file__)) == os.path.join(HERE, 'cl7chain_v4')
import hashlib
P7SHA = hashlib.sha256(open(P7.__file__, 'rb').read()).hexdigest(); assert P7SHA == '6f9d792d68e634c9c48a4bc64dbd31316f45a1d3fef5342e4cbe4b6011034c1c'
PREPT = {}
_fp = P7.family_prep
def fp(A):
    k = tuple(tuple(r) for r in A)
    if k in P7._CACHE: return _fp(A)
    t = time.perf_counter(); r = _fp(A); PREPT[k] = (time.perf_counter() - t, len(r), sum(abs(a) + abs(b) for a, b in k)); return r
P7.family_prep = fp
R7ROWS = []
Q126LOG = '/tmp/pt019a/02-m2/q029/q126/logs'
EX = collections.Counter(); CALLS = collections.Counter()
_wit = D4.witness
def wit(u, A, x):
    CALLS['r7.calls'] += 1
    try: a, D = _wit(u, A, x)
    except D4.R7NoClosedTime: EX['r7.None'] += 1; raise
    except P7.R7DomainError: EX['r7.DomainError'] += 1; raise
    R7ROWS.append((u, [tuple(r) for r in A], tuple(x), a, D))
    m = DP.minsafe(u, a, D); CALLS['r7.ok'] += 1; CALLS['r7.closed'] += (0 < a < D and 7 * m >= D); CALLS['r7.eq'] += (7 * m == D)
    return a, D
D4.witness = wit
_cert = T.certify
def cert(u, A, x):
    CALLS['certify.calls'] += 1; r = _cert(u, A, x); CALLS['certify.route.' + r[0]] += 1
    m = DP.minsafe(u, r[1], r[2]); CALLS['certify.eq'] += (7 * m == r[2]); return r
T.certify = cert
_red = T.reduce12
def red(u, lv, drop=None):
    CALLS['reduce12.calls'] += 1; return _red(u, lv, drop)
T.reduce12 = red
_cz = G.chain_zr
def cz(u, A, x, log):
    CALLS['chain_zr.calls'] += 1; return _cz(u, A, x, log)
G.chain_zr = cz
args = sys.argv[1:]; kind = args[0]; t0 = time.time(); rows = []; lines = []

def run_one(u):
    n0 = CALLS['reduce12.calls']; t = time.time()
    try:
        r = DP.dispatch7(u)
        st = 'ok'; ok = D4.ok(u, r['a'], r['D'])
        row = dict(u=u, status=st, dim=r['dim'], route=r['route'], how=r['how'], a=r['a'], D=r['D'], closed=ok, eq=r['eq'],
                   reduce12=CALLS['reduce12.calls'] - n0, s=round(time.time() - t, 2), log=' ; '.join(r['log']))
    except DOM.DomainError7 as e: row = dict(u=u, status='DomainError7', msg=str(e)[:160], s=round(time.time() - t, 2))
    except DP.E0Violation as e: row = dict(u=u, status='E0Violation', msg=str(e)[:160])
    except Exception as e: row = dict(u=u, status='EXC:' + type(e).__name__, msg=repr(e)[:200], tb=traceback.format_exc()[-800:])
    rows.append(row); return row

if kind == 'nat':
    mode, seed, n, pre = args[1], int(args[2]), int(args[3]), args[4]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        {'stress': G.mode_stress, 'edge': G.mode_edge, 'w6': G.mode_w6}[mode](seed, n)
    open(pre + '.out', 'w').write(buf.getvalue())
    ref = open(os.path.join(Q126LOG, os.path.basename(pre) + '.out')).read()
    res = dict(identical_to_q126=(buf.getvalue() == ref))
elif kind == 'replay':
    pre = args[1]; ref = [l.rstrip('\n') for l in open(args[2]) if l.startswith('u=')]
    idx = list(range(len(ref))) if args[3] == 'all' else [int(i) for i in args[3].split(',')]
    same = 0
    for i in idx:
        l = ref[i]; u = list(map(int, l.split()[0][2:].split(','))); dref = int(l.split()[1][5:])
        r = run_one(u)
        line = 'u=%s dimL=%d | %s' % (','.join(map(str, u)), r.get('dim', -1), r.get('log', r.get('msg', '')))
        r['idx'] = i; r['same_line_as_q126'] = (line == l); same += (line == l); lines.append(line)
        print(i, r['status'], r.get('how'), r['same_line_as_q126'], r.get('s'), flush=True)
    res = dict(replayed=len(idx), identical_lines=same)
elif kind == 'chain':
    seed, n, pre, reff = int(args[1]), int(args[2]), args[3], args[4]
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf): G.mode_chain(seed, n)
    open(pre + '.out', 'w').write(buf.getvalue()); ref = open(reff).read()
    a_ = buf.getvalue().splitlines(); b_ = ref.splitlines()
    res = dict(identical_to_ref=(buf.getvalue() == ref), lines=len(a_), ref_lines=len(b_), same_lines=sum(x == y for x, y in zip(a_, b_)))
elif kind == 'dir':
    dim, seed, count, pre, cap = int(args[1]), int(args[2]), int(args[3]), args[4], float(args[5])
    rng = random.Random(seed); seen = set(); tried = collections.Counter(); extra = []
    if dim == 5: extra = [[1, 2, 3, 4, 5, 6]]       # the tight set (tight130.py): every closed witness is an equality exit
    def gen():
        if extra: return extra.pop()
        if dim == 4:                                 # g7.sample generator (Q040): u = P x + Q y, |P|,|Q| <= 3, x,y in 30..300
            P = [rng.randint(-3, 3) for _ in range(6)]; Q = [rng.randint(-3, 3) for _ in range(6)]
            x, y = rng.randint(30, 300), rng.randint(30, 300)
            return sorted(p * x + q * y for p, q in zip(P, Q))
        if dim == 5:                                 # small speeds: many short relations
            return sorted(rng.sample(range(1, rng.choice([12, 20, 30, 45, 60]) + 1), 6))
        if dim == 0:                                 # large / medium generic speeds
            return sorted(rng.sample(range(1, 10 ** rng.randint(3, 7)), 6))
    while sum(1 for r in rows if r.get('dim0') == dim) < count and time.time() - t0 < cap:
        u = gen(); tu = tuple(u)
        if tu in seen or u[0] <= 0 or len(set(u)) < 6: continue
        g = 0
        for v in u: g = gcd(g, v)
        if g != 1: continue
        seen.add(tu); tried['gen'] += 1
        if dim != 0:
            if u[-1] <= 32 and dim == 4: continue
            if not g7.entry(u): tried['E7false'] += 1; continue
            lv, d = DP.dimL(u)
            if d != dim: tried['dim%d' % d] += 1; continue
            if not g7.d_fails_all(u): tried['dholds'] += 1; continue
        else:
            lv, d = DP.dimL(u)
            if d != 0: tried['dim%d' % d] += 1; continue
        r = run_one(u); r['dim0'] = d
        print(len(rows), u, r['status'], r.get('how'), r.get('eq'), r.get('s'), flush=True)
    res = dict(dim=dim, seed=seed, got=len(rows), tried=dict(tried), capped=time.time() - t0 >= cap)
elif kind == 'bad':
    pre = args[1]
    cases = [('dispatch7', [1, 2, 3, 4, 5]), ('dispatch7', [1, 2, 3, 4, 5, 6, 7]), ('dispatch7', [0, 2, 3, 4, 5, 6]),
             ('dispatch7', [-1, 2, 3, 4, 5, 6]), ('dispatch7', [2, 1, 3, 4, 5, 6]), ('dispatch7', [1, 2, 3, 3, 5, 6]),
             ('dispatch7', [2, 4, 6, 8, 10, 12]), ('dispatch7', [1, 2, 3, 4, 5, 6.0]), ('dispatch7', [1, 2, 3, 4, 5, True]),
             ('dispatch7', [101, 1013, 10007, 100003, 1000003, 10000019])]
    for site, u in cases:
        r = run_one(u); r['site'] = site
    A = [(1, 0), (0, 1), (1, 1), (1, 2), (2, 1), (2, 3)]
    def cerr(f, *a):
        try: f(*a); return 'no error'
        except DOM.DomainError7 as e: return 'DomainError7: ' + str(e)[:120]
        except Exception as e: return 'EXC:%s %r' % (type(e).__name__, e)
    u0 = [a * 5 + b * 7 for a, b in A]
    U = [5, 7, 12, 17, 19, 31]; A = [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2), (2, 3)]
    for name, call in [('certify zero row', (T.certify, U, [(1, 0), (0, 1), (1, 1), (0, 0), (1, 2), (2, 3)], (5, 7))),
                       ('certify x not primitive', (T.certify, [10, 14, 24, 34, 38, 62], A, (10, 14))),
                       ('certify u != A x', (T.certify, [5, 7, 12, 17, 19, 32], A, (5, 7))),
                       ('certify not increasing', (T.certify, [7, 5, 12, 17, 19, 31], [(0, 1), (1, 0)] + A[2:], (5, 7))),
                       ('certify rank 1', (T.certify, [5, 10, 15, 20, 25, 30], [(1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0)], (5, 1))),
                       ('chain_zr gcd(u)>1', (G.chain_zr, [2, 4, 6, 8, 10, 12], [[1, 0, 0], [0, 1, 0], [0, 0, 1], [1, 1, 0], [1, 0, 1], [0, 1, 1]], [2, 4, 6], [])),
                       ('chain_zr wrong rank', (G.chain_zr, U, [[1, 0, 0], [0, 1, 0], [1, 1, 0], [2, 1, 0], [1, 2, 0], [2, 3, 0]], [5, 7, 1], [])),
                       ('reduce12 drop argument', (T.reduce12, [1, 2, 3, 4, 5, 6], g7.lifts([1, 2, 3, 4, 5, 6]), 2)),
                       ('reduce12 unsorted', (T.reduce12, [2, 1, 3, 4, 5, 6], set(), None))]:
        rows.append(dict(site=name, status=cerr(*call)))
    res = dict(cases=len(rows))
wall = round(time.time() - t0, 1)
pre = {'nat': lambda: args[4], 'replay': lambda: args[1], 'chain': lambda: args[3], 'dir': lambda: args[4], 'bad': lambda: args[1]}[kind]()
if kind in ('replay',): open(pre + '.out', 'w').write('\n'.join(lines) + '\n')
with open(pre + '.tsv', 'w') as f:
    keys = ['idx', 'site', 'u', 'status', 'dim', 'route', 'how', 'a', 'D', 'closed', 'eq', 'reduce12', 'same_line_as_q126', 's', 'msg', 'log']
    f.write('\t'.join(keys) + '\n')
    for r in rows: f.write('\t'.join(str(r.get(k, '')) for k in keys) + '\n')
st = collections.Counter(r['status'] if not r['status'].startswith('DomainError7:') else 'DomainError7' for r in rows)
okr = [r for r in rows if r['status'] == 'ok']
summ = dict(kind=kind, argv=args, wall_s=wall, result=res, status=dict(st), closed=sum(1 for r in okr if r['closed']),
            eq=sum(1 for r in okr if r['eq']), by_dim_how=dict(collections.Counter('%s/%s' % (r['dim'], r['how']) for r in okr)),
            reduce12_per_input=dict(collections.Counter(r['reduce12'] for r in okr if r['dim'] == 5)),
            calls=dict(sorted(CALLS.items())), exc=dict(EX), dom_checks=dict(sorted(DOM.CNT.items())), R12CALLS_drop=dict(collections.Counter(d for _, d in T.R12CALLS)))
summ.update(plane7_sha=P7SHA, families=len(PREPT), prep_s_total=round(sum(v[0] for v in PREPT.values()), 3), prep_s_max=round(max((v[0] for v in PREPT.values()), default=0), 3), r7_rows=len(R7ROWS))
with open(pre + '.fam.tsv', 'w') as f:
    f.write('A\tS\tN6\tprep_s_v3\n')
    for k, v in PREPT.items(): f.write('%s\t%d\t%d\t%.4f\n' % (list(k), v[2], v[1], v[0]))
with open(pre + '.r7.tsv', 'w') as f:
    f.write('u\tA\tx\ta\tD\n')
    for r in R7ROWS: f.write('\t'.join(map(str, r)) + '\n')
open(pre + '.stats', 'w').write(json.dumps(summ, indent=1, default=str) + '\n')
sys.stderr.write('done %s wall %.0fs %s\n' % (kind, wall, json.dumps(dict(res=res, status=dict(st), eq=summ['eq']), default=str)))
