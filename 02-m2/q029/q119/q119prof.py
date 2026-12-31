"""PT019-Q119 (Hesper, A03) q119prof.py -- dynamic call graph of CL7.c45_read / t7.read (C45 zip 39e22f4e..., t7 da69f104...).
TEST harness, sandbox only. Frozen files are read, never edited. The profiler is installed BEFORE the binding is imported, so the
C45 load-time code (module bodies, small_table, determinant_bounds, FIXED_TIMES) is also recorded.
  (i)  sys.setprofile: every Python 'call' event, keyed by code object (file, first line, name), counted -- all runs.
  (ii) sys.monitoring (tool COVERAGE_ID) LINE events, enabled LOCALLY on C45 code objects only: hits of every loop-header line
       (ast For/While, statically listed) per function invocation; max per invocation, per c45 read and global.
       This is used only in mode force (the natural runs never enter c45_read, see the dynamic counts).
usage: python3 -I q119prof.py naturalmon chain SEED N OUTPREFIX  (sys.monitoring PY_START variant, see above)
       python3 -I q119prof.py file DIRSEARCH.tsv OUTPREFIX     (iii) directed inputs
       python3 -I q119prof.py natural chain|stress|edge SEED N OUTPREFIX
       python3 -I q119prof.py force SEED COUNT MAXV OUTPREFIX         (same input set as Q111 c45force111.py)
writes OUTPREFIX.calls.json (dynamic call counts), OUTPREFIX.loops.tsv (force: per read u, sizes, loop maxima), OUTPREFIX.out"""
import sys, os, ast, json, time, collections, math, io, contextlib
sys.dont_write_bytecode = True
Q111 = '/workspace/work/pt019/q111'
C45ROOT = os.path.realpath('/workspace/work/pt019/q109/run/ext/c45/reader')
CALLS = collections.Counter()
def prof(frame, event, arg):
    if event == 'call':
        CALLS[frame.f_code] += 1
if sys.argv[1] == 'naturalmon':
    # chain runs (wall cap): sys.monitoring PY_START, exact counts for C45 code objects; every other code object is counted
    # once and then DISABLEd (so the chain runs at near-native speed). Same output format as natural.
    _M = sys.monitoring; _M.use_tool_id(_M.PROFILER_ID, 'q119mon')
    def _ps(code, off):
        CALLS[code] += 1
        if not os.path.realpath(code.co_filename).startswith(C45ROOT + os.sep): return _M.DISABLE
    _M.register_callback(_M.PROFILER_ID, _M.events.PY_START, _ps); _M.set_events(_M.PROFILER_ID, _M.events.PY_START)
else:
    sys.setprofile(prof)
sys.path.insert(0, os.path.join(Q111, 'cl7chain'))
import cl7bind as CLB, d4cl7 as D4, g2cl7 as G, threefcl7 as T
C45MODS = CLB.CL.p['c45'].mods

# loop headers of every C45 function (static)
HDR = {}           # (file, funcline, funcname) -> set of header lines
for name in C45MODS:
    path = os.path.join(C45ROOT, name + '.py'); tree = ast.parse(open(path).read())
    for fn in ast.walk(tree):
        if isinstance(fn, (ast.FunctionDef, ast.AsyncFunctionDef)):
            hs = set()
            for nd in ast.walk(fn):
                if isinstance(nd, (ast.For, ast.While)): hs.add(nd.lineno)
            HDR[(path, fn.lineno, fn.name)] = hs

def key(code): return (code.co_filename, code.co_firstlineno, code.co_name)

def dump_calls(pre):
    rows = []
    for code, c in CALLS.items():
        rows.append(dict(file=code.co_filename, line=code.co_firstlineno, name=code.co_qualname, calls=c,
                         c45=os.path.realpath(code.co_filename).startswith(C45ROOT + os.sep)))
    rows.sort(key=lambda r: (not r['c45'], r['file'], r['line']))
    json.dump(rows, open(pre + '.calls.json', 'w'), indent=0)

mode = sys.argv[1]
if mode in ('natural', 'naturalmon'):
    sub, seed, n, pre = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
    buf = io.StringIO(); t0 = time.time()
    with contextlib.redirect_stdout(buf):
        {'chain': G.mode_chain, 'stress': G.mode_stress, 'edge': G.mode_edge}[sub](seed, n)
    sys.setprofile(None)
    if mode == 'naturalmon': sys.monitoring.set_events(sys.monitoring.PROFILER_ID, 0)
    open(pre + '.out', 'w').write(buf.getvalue() + '\n# c45.calls=%d d4.witness pair hits only; wall %.0fs\n# %s\n' % (
        CLB.CNT['c45.calls'], time.time() - t0, CLB.BIND))
    dump_calls(pre); sys.exit(0)

# ---------------- force mode ----------------
if mode == 'file': pre = sys.argv[3]
else: seed, count, maxv, pre = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
import random
mon = sys.monitoring; TOOL = mon.COVERAGE_ID; mon.use_tool_id(TOOL, 'q119')
E = mon.events
TARGET = {}        # code -> header set
def collect_codes():
    seen = set()
    def walk(co):
        if co in seen: return
        seen.add(co)
        k = key(co)
        if k in HDR: TARGET[co] = HDR[k]
        for c in co.co_consts:
            if isinstance(c, type(co)): walk(c)
    for name, mod in C45MODS.items():
        for v in list(mod.__dict__.values()):
            f = getattr(v, '__wrapped__', v)
            for obj in ([f] + [getattr(f, a) for a in dir(f) if not a.startswith('__')] if isinstance(f, type) else [f]):
                co = getattr(obj, '__code__', None)
                if co is not None and os.path.realpath(co.co_filename).startswith(C45ROOT + os.sep): walk(co)
collect_codes()
STACK = []         # per invocation counters
READMAX = collections.defaultdict(int); GMAX = collections.defaultdict(int); INV = collections.Counter()
def on_start(code, off):
    if code in TARGET: STACK.append((code, collections.Counter()))
def on_ret(code, off, val=None):
    if code in TARGET and STACK and STACK[-1][0] is code:
        _, c = STACK.pop(); k = key(code); INV[k] += 1
        for ln, h in c.items():
            kk = (k[2], os.path.basename(k[0]), ln); READMAX[kk] = max(READMAX[kk], h); GMAX[kk] = max(GMAX[kk], h)
def on_line(code, line):
    if code in TARGET and line in TARGET[code]:
        if STACK and STACK[-1][0] is code: STACK[-1][1][line] += 1
        return None
    return mon.DISABLE
mon.register_callback(TOOL, E.PY_START, on_start); mon.register_callback(TOOL, E.PY_RETURN, on_ret)
mon.register_callback(TOOL, E.PY_UNWIND, lambda code, off, exc: on_ret(code, off))
mon.register_callback(TOOL, E.LINE, on_line)
for co in TARGET: mon.set_local_events(TOOL, co, E.PY_START | E.PY_RETURN | E.LINE)
mon.set_events(TOOL, E.PY_UNWIND)

U = []
if mode == 'file':     # (iii) directed inputs found by dirsearch119.py (+ the equal-spacing tuple)
    U = [('dir', (1, 2, 3, 4, 5, 6))] + [('dir', tuple(map(int, l.split('\t')[1].split(','))))
                                         for l in open(sys.argv[2]) if not l.startswith('#')]
for f in ([] if mode == 'file' else ('logs/chain45.out', 'logs/chain46.out')):
    for l in open(os.path.join(Q111, f)):
        if l.startswith('u='): U.append(('chain', tuple(map(int, l[2:].split(' ')[0].split(',')))))
rng = random.Random(0 if mode == 'file' else seed)
while mode != 'file' and len(U) < 48 + count:
    u = tuple(sorted(rng.sample(range(1, maxv + 1), 6)))
    if math.gcd(*u) == 1: U.append(('random', u))

T7 = C45MODS['t7']; QL = C45MODS['q41_layers']; S7 = C45MODS['selector7']; Q4 = C45MODS['q4']
LOOPS = sorted(set((k[2], os.path.basename(k[0]), ln) for k, hs in HDR.items() for ln in hs))
t0 = time.time(); C = collections.Counter()
with open(pre + '.loops.tsv', 'w') as fo:
    fo.write('# %s\n# per read: header-line hits per invocation, max over invocations in that read (while: iterations+1)\n' % CLB.BIND)
    fo.write('src\tu\troute\tsum_v\tmaxbits\tv1\tc5_bound\tlayer_formula\tsmall_runner_bound\t' +
             '\t'.join('%s:%s:L%d' % x for x in LOOPS) + '\n')
    for src, u in U:
        READMAX.clear(); STACK.clear()
        try:
            a, D = CLB.c45_fallback(list(u)); route = CLB.REC[-1][2]; ok = D4.ok(list(u), a, D); C['ok' if ok else 'BAD'] += 1
        except Exception as e:
            route = 'EXC ' + type(e).__name__; C['EXC'] += 1
        rm = dict(READMAX)
        # input sizes and the code-derived bounds (computed with monitoring paused: no events for this part)
        sys.setprofile(None)
        for co in TARGET: mon.set_local_events(TOOL, co, 0)
        g = math.gcd(*u); v = tuple(sorted(x // g for x in u)); sv = sum(v); mb = max(x.bit_length() for x in v)
        c5b = 2 * v[0].bit_length() + 1          # Lemma C5-E: header hits <= iterations + 1 <= 2*bitlen(v1) + 1
        lf = '-'
        if route == 'rank-3':
            _, R = QL.to_rank3(v)
            lf = 1
            for a_ in R['relations']:
                lo, hi = QL.box_range(a_); lf *= len(QL.ints_open(lo, hi))
        for co in TARGET: mon.set_local_events(TOOL, co, E.PY_START | E.PY_RETURN | E.LINE)
        sys.setprofile(prof)
        srb = '-'
        fo.write('%s\t%s\t%s\t%d\t%d\t%d\t%d\t%s\t%s\t' % (src, ','.join(map(str, u)), route, sv, mb, v[0], c5b, lf, srb) +
                 '\t'.join(str(rm.get(x, 0)) for x in LOOPS) + '\n')
        C['route.' + route] += 1
mon.free_tool_id(TOOL)
sys.setprofile(None)
dump_calls(pre)
json.dump(dict(gmax={'%s:%s:L%d' % k: v for k, v in sorted(GMAX.items())}, invocations={'%s:%s:L%d' % (k[2], os.path.basename(k[0]), k[1]): v
          for k, v in sorted(INV.items())}), open(pre + '.loopmax.json', 'w'), indent=1)
open(pre + '.out', 'w').write('c45 forced %d %s wall %.0fs\n# %s\n' % (len(U), dict(sorted(C.items())), time.time() - t0, CLB.BIND))
