"""PT019-Q122 (Hesper, A03) q122loops.py -- per-invocation loop counts inside the A49 selector (poly45 v2 package) on a given input
set, through the real CL7 binding (Q111 cl7bind: cl7load v3.1, zip a67b381d..., poly45 a9ce1a4c...) and CL.a49_select. TEST.
sys.monitoring COVERAGE tool, LINE events enabled LOCALLY on A49 code objects only (loop-header lines from the AST), PY_START /
PY_RETURN for per-invocation stacks; at PY_START the callee frame's arguments are read (sys._getframe) to compute the code-derived
bounds of that invocation. Nothing in the package is patched.
usage: python3 -I q122loops.py SET OUTPREFIX     SET = natural | long | search SECONDS
  natural: distinct u from logs/nat*.a49in.tsv + Q109 run/out/*.a49.tsv (CL6 sample 49/50/signed, edge)
  long   : Q090 family U = F_n p - F_{n-1} q (q109_long.py NS, 56), the 35 plane-low inputs (q109/work/plane_low_inputs.tsv),
           and the 70 pllong inputs U' = F_n p + s F_{n-1} q on each plane-low plane (n = 1100, 2000; same rule as q109_long.py)
  search : random 5-tuples (seed 122) at several magnitudes until SECONDS, keep <= 25 per branch (directed coverage)
writes OUTPREFIX.calls.json, OUTPREFIX.inv.tsv (per audited invocation: function, args summary, counts, bounds, ok),
       OUTPREFIX.loopmax.json, OUTPREFIX.inputs.tsv (u, branch), OUTPREFIX.out"""
import sys, os, ast, json, time, math, random, collections, glob
from fractions import Fraction as F
sys.dont_write_bytecode = True
Q109 = '/workspace/work/pt019/q109'; Q111 = '/workspace/work/pt019/q111'; HERE = os.path.dirname(os.path.abspath(__file__))
A49ROOT = os.path.realpath(os.path.join(Q109, 'run', 'ext', 'a49v2'))
sys.path.insert(0, os.path.join(Q111, 'cl7chain'))
import cl7bind as CLB
CL = CLB.CL; MODS = CL.p['a49'].mods; P45 = MODS['poly45']; LAT = MODS['lattice']; SEL = MODS['selector']
HDR = {}
for name in ('selector', 'lattice', 'poly45'):
    path = os.path.join(A49ROOT, name + '.py')
    for fn in ast.walk(ast.parse(open(path).read())):
        if isinstance(fn, ast.FunctionDef):
            HDR[(path, fn.lineno, fn.name)] = {nd.lineno for nd in ast.walk(fn) if isinstance(nd, (ast.For, ast.While))}
def key(co): return (os.path.realpath(co.co_filename), co.co_firstlineno, co.co_name)
TARGET = {}
def walk(co, seen=set()):
    if co in seen: return
    seen.add(co)
    if key(co) in HDR: TARGET[co] = HDR[key(co)]
    for c in co.co_consts:
        if isinstance(c, type(co)): walk(c)
for mod in MODS.values():
    for v in list(mod.__dict__.values()):
        f = getattr(v, '__wrapped__', v); co = getattr(f, '__code__', None)
        if co is not None and os.path.realpath(co.co_filename).startswith(A49ROOT + os.sep): walk(co)
CALLS = collections.Counter(); STACK = []; GMAX = collections.defaultdict(int); INV = []; CHK = collections.Counter()
def bl(x): return abs(int(x)).bit_length()
def l1(v): return sum(abs(x) for x in v)
FIVE6 = F(5, 6); SIX = F(1, 6)
def on_start(code, off):
    CALLS[code] += 1
    if code not in TARGET: return
    fr = sys._getframe(1); a = fr.f_locals; nm = code.co_name; info = {}
    if nm == 'centre_grid':
        k = len(a['base']); ds = tuple(a['denominators']); site = fr.f_back.f_lineno
        info = dict(site=site, k=k, grid_bound=sum(d ** k for d in ds), nd=len(ds))
    elif nm == 'polygons':
        p, q = a['p'], a['q']; LASTPQ[0] = (tuple(p), tuple(q)); c = [abs(x) + abs(y) for x, y in zip(p, q)]; S = sum(c)
        lb = []
        for pi, qi in zip(p, q):
            vals = [F(pi * x + qi * y) for x, y in ((0, 0), (1, 0), (1, 1), (0, 1))]
            lb.append(math.floor(max(vals) - SIX) - math.ceil(min(vals) - FIVE6) + 1)
        D = sum(x * x for x in p) * sum(y * y for y in q) - sum(x * y for x, y in zip(p, q)) ** 2
        info = dict(c=c, S=S, LB=int(lb == c), Pi=math.prod(c), N5_bound=min(math.prod(c), 2 * S * S + 4 * S + 4),
                    T_bound=min(sum(math.prod(c[:i + 1]) for i in range(5)), (2 * S ** 3 + 6 * S * S + 12 * S) // 3), D=D,
                    S_env=math.isqrt(5 * math.isqrt(2 * D) + 5) + math.isqrt(5 * D + 2) + 2)
    elif nm == 'rule':
        info = dict(ab_bits=max(bl(a['a']), bl(a['b'])), eg_bound=2 * max(bl(a['a']), bl(a['b'])) + 3)
    elif nm == 'egcd':
        info = dict(ab_bits=max(bl(a['a']), bl(a['b'])), b_bits=bl(a['b']), eg_bound=2 * bl(a['b']) + 2)
    elif nm == 'lll':
        rows = a['rows']; info = dict(n=len(rows), bits=max((bl(x) for r in rows for x in r), default=0))
    STACK.append([code, collections.Counter(), info])
def on_ret(code, off, val=None):
    if code not in TARGET or not STACK or STACK[-1][0] is not code: return
    _, c, info = STACK.pop(); nm = code.co_name; k = key(code)
    for ln, h in c.items():
        kk = '%s:%s:%s' % (nm, os.path.basename(k[0])[:-3], ln if ln == 'jump' else 'L%d' % ln); GMAX[kk] = max(GMAX[kk], h)
    rec = None
    if nm == 'centre_grid':
        pts = c.get(92, 0) - c.get(88, 0) + 1           # L92 header hits = sum over entered d of (points + 1); L88 hits = nd + 1
        entered = None
        # points visited = L93 executions (one per grid point)
        pts = c.get(93, 0); ok = pts <= info['grid_bound']; CHK['centre_grid.site%d.%s' % (info['site'], ok)] += 1
        rec = ['centre_grid', 'site L%d k=%d' % (info['site'], info['k']), pts, info['grid_bound'], int(ok)]
    elif nm == 'polygons':
        T = c.get(37, 0); N5 = len(val) if isinstance(val, list) else -1
        ok = (info['LB'] == 1 and T <= info['T_bound'] and N5 <= info['N5_bound'] and info['S'] <= info['S_env'])
        CHK['polygons.%s' % ok] += 1
        rec = ['polygons', 'S=%d D=%d Pi=%d' % (info['S'], info['D'], info['Pi']), 'T=%d N5=%d' % (T, N5),
               'T<=%d N5<=%d S<=%d LB=%d' % (info['T_bound'], info['N5_bound'], info['S_env'], info['LB']), int(ok)]
    elif nm == 'clip':
        pass
    elif nm == 'rule':
        scanned = c.get(45, 0)
        rec = ['rule', 'ab_bits=%d' % info['ab_bits'], 'scanned_headers=%d' % scanned, '-', 1]
    elif nm == 'egcd':
        it = c.get('jump', 0) if 'poly45' in k[0] else max(c.get(24, 0) - 1, 0); ok = it <= info['eg_bound']
        CHK['%s.egcd.%s' % (os.path.basename(k[0])[:-3], ok)] += 1
        if 'poly45' in k[0]: rec = ['poly45.egcd', 'ab_bits=%d b_bits=%d' % (info['ab_bits'], info['b_bits']), it, info['eg_bound'], int(ok)]
        else:
            EGL.append((info['b_bits'], it))
    elif nm == 'lll':
        it = max(c.get(124, 0) - 1, 0); LLLR.append((info['n'], info['bits'], it))
    if rec: INV.append([CUR[0]] + rec)
    if STACK: pass
EGL = []; LLLR = []; CUR = ['-']; LASTPQ = [None]
def on_line(code, line):
    if code in TARGET and line in TARGET[code] or (code in TARGET and code.co_name in ('centre_grid', 'polygons') and line in (37, 93)):
        if STACK and STACK[-1][0] is code: STACK[-1][1][line] += 1
        return None
    return M.DISABLE
M = sys.monitoring; TOOL = M.COVERAGE_ID; M.use_tool_id(TOOL, 'q122'); E = M.events
M.register_callback(TOOL, E.PY_START, on_start); M.register_callback(TOOL, E.PY_RETURN, on_ret)
M.register_callback(TOOL, E.PY_UNWIND, lambda code, off, exc: on_ret(code, off)); M.register_callback(TOOL, E.LINE, on_line)
EGP = P45.egcd.__code__          # poly45 v2 egcd: one-line while (L8) -> count backward JUMP events = loop iterations
def on_jump(code, src, dst):
    if code is EGP and dst < src and STACK and STACK[-1][0] is code: STACK[-1][1]['jump'] += 1
M.register_callback(TOOL, E.JUMP, on_jump)
ALLA49 = []
def walkall(co, seen=set()):
    if co in seen: return
    seen.add(co); ALLA49.append(co)
    for c in co.co_consts:
        if isinstance(c, type(co)): walkall(c)
for mod in MODS.values():
    for v in list(mod.__dict__.values()):
        f = getattr(v, '__wrapped__', v); co = getattr(f, '__code__', None)
        if co is not None and os.path.realpath(co.co_filename).startswith(A49ROOT + os.sep): walkall(co)
        if isinstance(f, type):
            for nm2, o in vars(f).items():
                co = getattr(o, '__code__', None)
                if co is not None: walkall(co)
for co in ALLA49: M.set_local_events(TOOL, co, E.PY_START | E.PY_RETURN | (E.LINE if co in TARGET else 0) | (E.JUMP if co is EGP else 0))
M.set_events(TOOL, E.PY_UNWIND)

def fib(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a
def norm(U):
    g = math.gcd(*U); return tuple(sorted({abs(v) // g for v in U}))
SET, pre = sys.argv[1], sys.argv[-1]; U = []
if SET == 'natural':
    seen = set()
    for fn in sorted(glob.glob(os.path.join(HERE, 'logs', 'nat*.a49in.tsv'))) + sorted(glob.glob(os.path.join(Q109, 'run', 'out', '*.a49.tsv'))):
        tag = os.path.basename(fn).split('.')[0]
        for l in open(fn):
            if l.startswith('#'): continue
            f = l.rstrip('\n').split('\t'); s = f[1] if 'a49in' in fn else f[0]
            u = tuple(map(int, s.split(',')))
            if u not in seen: seen.add(u); U.append((tag, u))
elif SET == 'long':
    p, q = (0, -1, 0, 1, 0), (-1, -5, -5, -6, -8)
    NS = list(range(900, 980, 10)) + list(range(980, 1011)) + list(range(1100, 1500, 50)) + list(range(1500, 5001, 500)) + [10000]
    for n in NS: U.append(('fib n=%d' % n, norm([fib(n) * x - fib(n - 1) * y for x, y in zip(p, q)])))
    for ln in open(os.path.join(Q109, 'work', 'plane_low_inputs.tsv')):
        U.append(('pl', norm(list(map(int, ln.split('\t')[0].split(','))))))
U = [(t, u) for t, u in U]
rng = random.Random(122); t0 = time.time(); BR = collections.Counter(); out_in = []; PL_PLANES = []
def one(tag, u):
    CUR[0] = tag; STACK.clear()
    try:
        r = CL.a49_select(tuple(u)); br = r.branch
        a_, D_ = r.time.numerator, r.time.denominator
        okc = all(6 * min(a_ * v % D_, D_ - a_ * v % D_) >= D_ for v in u)
        CHK['closed_cert.%s' % okc] += 1
    except Exception as e:
        br = 'EXC ' + type(e).__name__
    return br
if SET == 'search':
    lim = float(sys.argv[2]); keep = collections.Counter()
    MAGS = [30, 200, 2000, 10 ** 5, 10 ** 9, 10 ** 30]
    while time.time() - t0 < lim:
        mx = rng.choice(MAGS); u = norm([rng.randint(1, mx) for _ in range(5)])
        if len(u) < 5: continue
        br = one('search', u); BR[br] += 1
        if keep[br] < 25: keep[br] += 1; out_in.append(('search', u, br))
        if len(INV) > 400000: INV[:] = INV[-200000:]
else:
    PLQ = []
    for tag, u in U:
        LASTPQ[0] = None; br = one(tag, u); BR[br] += 1; out_in.append((tag, u, br))
        if SET == 'long' and tag == 'pl': assert br == 'plane-low', (u, br); PLQ.append((u, LASTPQ[0]))
    for u0, (p, q) in PLQ:          # pllong, same construction as q109_long.py
        for n in (1100, 2000):
            for s_ in (1, -1):
                U2 = [fib(n) * x + s_ * fib(n - 1) * y for x, y in zip(p, q)]
                if all(U2) and len(set(map(abs, U2))) == 5: break
            tag = 'pllong n=%d' % n; u = norm(U2); br = one(tag, u); BR[br] += 1; out_in.append((tag, u, br))
M.set_events(TOOL, 0)
for co in ALLA49: M.set_local_events(TOOL, co, 0)
with open(pre + '.inv.tsv', 'w') as f:
    f.write('# input_tag\tfunction\targs\tcount\tbound\tok\n')
    for r in INV: f.write('\t'.join(map(str, r)) + '\n')
with open(pre + '.inputs.tsv', 'w') as f:
    for t, u, b in out_in: f.write('%s\t%s\t%s\n' % (t, ','.join(map(str, u)), b))
rows = [dict(file=c.co_filename, line=c.co_firstlineno, name=c.co_qualname, calls=n) for c, n in CALLS.items()]
json.dump(rows, open(pre + '.calls.json', 'w'), indent=0)
eg = collections.defaultdict(int)
for b, it in EGL: eg[b] = max(eg[b], it)
ll = collections.defaultdict(int)
for n, b, it in LLLR: ll['n=%d bits<=%d' % (n, (b + 9) // 10 * 10)] = max(ll['n=%d bits<=%d' % (n, (b + 9) // 10 * 10)], it)
json.dump(dict(gmax=dict(sorted(GMAX.items())), lattice_egcd_max_iter_by_bbits=dict(sorted(eg.items())),
               lattice_egcd_viol=sum(1 for b, it in EGL if it > 2 * b + 2), lll_max_iter=dict(sorted(ll.items())),
               lll2_calls=sum(1 for n, b, it in LLLR if n == 2),
               lll2_viol=sum(1 for n, b, it in LLLR if n == 2 and it > (2 * b + math.log2(5)) / math.log2(4 / 3) + 1),
               lll2_max_ratio=max([it / ((2 * b + math.log2(5)) / math.log2(4 / 3) + 1) for n, b, it in LLLR if n == 2] or [0])),
          open(pre + '.loopmax.json', 'w'), indent=1)
open(pre + '.out', 'w').write('set %s inputs %d branches %s\nchecks %s\nwall %.0fs\n# %s\n' % (
    SET, sum(BR.values()), dict(sorted(BR.items())), dict(sorted(CHK.items())), time.time() - t0, CLB.BIND))
print(open(pre + '.out').read())
