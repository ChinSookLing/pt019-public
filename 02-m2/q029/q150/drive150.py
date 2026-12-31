"""PT019-Q150 (Hesper, A03) drive150.py -- run a CURRENT chain unchanged, stdlib only, with two observers:
 (1) C45 reachability (Q148-A00 sec b): sys.monitoring PY_START on every code object compiled from the C45 reader tree
     (ext/c45/reader/*.py), split load phase (inside cl7load.CL7.__init__) / run phase; per-qualname counts + caller
     (file, qualname) counts; module objects '*.pairs' present in sys.modules are listed.  Non-C45 code objects are
     DISABLEd at first start (no further cost).
 (2) centre denominators (Q149-A00 sec 2): class-level wrappers on cl7load.CL7.f5_centre (CL6: F5-INT centre, caller
     frame f5_time -> v, site) and cl7load.CL7.a49_select (CL7: caller frame w6 / w6_time -> vals, g, S2 = A49-T01 centre;
     any other caller = non-centre A49 call, counted only).  Per centre call: V = max|v|, D0 = denominator of the centre
     time t, bound 2V (CL6) / 10V and 2max(V,5g) (CL7), and the lrc_time first hit (exact copy of frozen umn.lrc_time
     L28-35, capped) on v (n=5) / S2 (n=6): D0 | D (CL6), D0 | D*g (CL7), t == lrc first hit.  Wrappers return the
     original result object unchanged; nothing is written into frozen trees.
usage: python3 -I -B drive150.py cl6 LABEL ARGS..  -> q137 chain6_v7.py ARGS (cwd q137/run tree, frozen/q052)
       python3 -I -B drive150.py cl7 LABEL ARGS..  -> q132 run132.py ARGS (cl7chain_v4, frozen/q058)"""
import sys, os, hashlib, runpy, json, time, gzip, collections
from fractions import Fraction as F
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); LOG = os.path.join(HERE, 'logs'); os.makedirs(LOG, exist_ok=True)
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
which, label = sys.argv[1], sys.argv[2]; args = sys.argv[3:]
CL7LOAD = '7272416bc0803fcafe5806f757817b9d84b4513d3858443b2739d9b4261ef4b0'
PAIRS = '671d332661497030f8763228031a60d10f094924ecc3acee3e9d5b7c99122174'
PIN = {}
if which == 'cl6':
    RUN = '/workspace/work/pt019/q137/run'; CH = os.path.join(RUN, 'chain6_v7.py')
    PIN['chain6_v7.py'] = sha(CH); assert PIN['chain6_v7.py'] == '2a784d77a7cf390da4b2301120e4a5dd609e16beca05f5b81f6119aaac418828'
    CL7DIR = os.path.join(RUN, 'cl7'); C45DIR = os.path.join(RUN, 'ext', 'c45', 'reader'); target = CH; cwd = RUN
else:
    Q132 = '/tmp/pt019a/02-m2/q029/q132'; RUN = '/workspace/work/pt019/q109/run'
    for f in sorted(os.listdir(os.path.join(Q132, 'cl7chain_v4'))):
        if f.endswith('.py'): PIN['cl7chain_v4/' + f] = sha(os.path.join(Q132, 'cl7chain_v4', f))
    PIN['run132.py'] = sha(os.path.join(Q132, 'run132.py'))
    CL7DIR = os.path.join(RUN, 'cl7'); C45DIR = os.path.join(RUN, 'ext', 'c45', 'reader')
    target = os.path.join(Q132, 'run132.py'); cwd = LOG
PIN['cl7load.py'] = sha(os.path.join(CL7DIR, 'cl7load.py')); assert PIN['cl7load.py'] == CL7LOAD
PIN['c45/pairs.py'] = sha(os.path.join(C45DIR, 'pairs.py')); assert PIN['c45/pairs.py'] == PAIRS
for f in sorted(os.listdir(C45DIR)):
    if f.endswith('.py'): PIN['c45/' + f] = sha(os.path.join(C45DIR, f))
C45ROOT = os.path.realpath(C45DIR) + os.sep

# ---------- (1) C45 monitor ----------
MON = sys.monitoring; TID = 4
MON.use_tool_id(TID, 'pt019-q150')
PHASE = ['pre']
CNT = collections.Counter(); CALLER = collections.Counter(); FIRST = {}
def on_start(code, off):
    fn = code.co_filename
    if not os.path.realpath(fn).startswith(C45ROOT): return MON.DISABLE
    k = (os.path.basename(fn), code.co_qualname, code.co_firstlineno)
    CNT[(PHASE[0],) + k] += 1
    fr = sys._getframe(1); cf = fr.f_code
    ck = (PHASE[0], os.path.basename(fn) + ':' + code.co_qualname,
          os.path.basename(cf.co_filename) + ':' + cf.co_qualname + ':L' + str(fr.f_lineno))
    CALLER[ck] += 1
    FIRST.setdefault(k, (PHASE[0], time.time()))
MON.register_callback(TID, MON.events.PY_START, on_start)
MON.set_events(TID, MON.events.PY_START)

sys.path.insert(0, CL7DIR); import cl7load
assert os.path.realpath(cl7load.__file__) == os.path.realpath(os.path.join(CL7DIR, 'cl7load.py'))
_init = cl7load.CL7.__init__
def init(self, *a, **k):
    PHASE[0] = 'load'
    try: return _init(self, *a, **k)
    finally: PHASE[0] = 'run'
cl7load.CL7.__init__ = init

# ---------- (2) centre denominators ----------
def lrc_first(vals, n, cap=4_000_000):
    """exact copy of frozen umn.lrc_time (q052/q058 umn.py L28-35) with a trial cap; returns (c, D, trials) or None"""
    vals = sorted(set(abs(x) for x in vals)); D = 1; tr = 0
    while True:
        D += 1
        for c in range(1, D):
            tr += 1
            if all(n * min(c * x % D, D - c * x % D) >= D for x in vals): return c, D, tr
            if tr > cap: return None
ROWS = []; A49OTHER = collections.Counter(); LRC = {}
def lrc_c(vals, n):
    k = (tuple(sorted(set(abs(x) for x in vals))), n)
    if k not in LRC: LRC[k] = lrc_first(vals, n)
    return LRC[k]
def find(names):
    fr = sys._getframe(2)
    while fr is not None:
        if fr.f_code.co_name in names: return fr
        fr = fr.f_back
    return None
_f5 = cl7load.CL7.f5_centre
def f5_centre(self, v):
    r = _f5(self, v); br, d, a = r[0], r[1], r[2]
    fr = find(('f5_time',)); site = fr.f_locals.get('site') if fr else '?'; vo = list(fr.f_locals['v']) if fr else list(v)
    t = F(a, d); D0 = t.denominator; V = max(abs(x) for x in vo)
    l = lrc_c(vo, 5)
    row = dict(chain='CL6', site=site, src='F5-INT', branch=br, v=vo, V=V, a=a, d=d, D0=D0, B2V=2 * V,
               r2V=D0 / (2 * V), le2V=D0 <= 2 * V)
    if l:
        c, Dl, tr = l
        row.update(lrc_c=c, lrc_D=Dl, lrc_trials=tr, div=(Dl % D0 == 0), firsthit=(t == F(c, Dl)), same_pair=((a, d) == (c, Dl)),
                   lrcD_le_2V=Dl <= 2 * V)
    else: row.update(lrc_D=None)
    ROWS.append(row); return r
cl7load.CL7.f5_centre = f5_centre
_a49 = cl7load.CL7.a49_select
def a49_select(self, u):
    r = _a49(self, u)
    fr = find(('w6', 'w6_time'))
    if fr is None:
        cf = sys._getframe(1).f_code; A49OTHER[os.path.basename(cf.co_filename) + ':' + cf.co_qualname + ':' + r.branch] += 1; return r
    L = fr.f_locals; vals, g, S2 = list(L['vals']), L['g'], list(L['S2'])
    a, D = r.time.numerator, r.time.denominator; t = F(a, D * g); D0 = t.denominator; V = max(abs(x) for x in vals)
    site = fr.f_code.co_name + ('' if fr.f_code.co_name == 'w6' else ':' + str(L.get('site')))
    row = dict(chain='CL7' if which == 'cl7' else 'CL6?', site=site, src='A49-T01', branch=r.branch, v=vals, V=V, g=g, S2=S2,
               a=a, d=D, D0=D0, B10V=10 * V, B2max=2 * max(V, 5 * g), r10V=D0 / (10 * V), r2max=D0 / (2 * max(V, 5 * g)),
               le10V=D0 <= 10 * V, le2max=D0 <= 2 * max(V, 5 * g), dS2=D, dS2_le_2maxS2=D <= 2 * max(S2))
    l = lrc_c(S2, 6)
    if l:
        c, Dl, tr = l
        row.update(lrc_c=c, lrc_D=Dl, lrc_trials=tr, div=((Dl * g) % D0 == 0), firsthit=(t == F(c, Dl * g)), same_pair=((a, D) == (c, Dl)))
    else: row.update(lrc_D=None)
    ROWS.append(row); return r
cl7load.CL7.a49_select = a49_select

json.dump(dict(label=label, which=which, args=args, pins=PIN), open(os.path.join(LOG, label + '.pins.json'), 'w'), indent=1)
sys.argv = [target] + args; os.chdir(cwd); t0 = time.time(); rc = 0
try:
    runpy.run_path(target, run_name='__main__')
except SystemExit as e:
    rc = e.code or 0
finally:
    MON.set_events(TID, 0); MON.free_tool_id(TID)
    pm = sorted(k for k in sys.modules if k.endswith('.pairs'))
    pmods = {k: dict(file=getattr(sys.modules[k], '__file__', None), has_int_kernel=hasattr(sys.modules[k], 'int_kernel')) for k in pm}
    c45 = dict(label=label, rc=rc, wall=round(time.time() - t0, 1), pairs_modules=pmods,
               counts=[list(k) + [v] for k, v in sorted(CNT.items())],
               callers=[list(k) + [v] for k, v in sorted(CALLER.items())])
    json.dump(c45, open(os.path.join(LOG, label + '.c45.json'), 'w'), indent=0)
    with gzip.open(os.path.join(LOG, label + '.d0.jsonl.gz'), 'wt') as fh:
        for row in ROWS: fh.write(json.dumps(row, sort_keys=True) + '\n')
    json.dump(dict(a49_other=dict(A49OTHER), lrc_keys=len(LRC), lrc_capped=sum(1 for v in LRC.values() if v is None)),
              open(os.path.join(LOG, label + '.misc.json'), 'w'), indent=1)
    run_ik = sum(v for k, v in CNT.items() if k[0] == 'run' and k[1] == 'pairs.py' and k[2].startswith('int_kernel'))
    print('Q150 %s: rc %s wall %.0fs | C45 code starts load %d run %d | pairs.int_kernel run-phase starts %d | centres %d' % (
        label, rc, time.time() - t0, sum(v for k, v in CNT.items() if k[0] == 'load'), sum(v for k, v in CNT.items() if k[0] == 'run'),
        run_ik, len(ROWS)), file=sys.stderr)
sys.exit(rc)
