"""PT019-Q221 (Hesper, A03) rt221.py -- Q220-A00 sec. 5 runtime reconciliation wrapper (no cache is implemented; nothing in the chain
is changed).  python3.12 -I -B rt221.py CFG OUTPRE SCRIPT [ARGS...]
  CFG v6 = cl7chain_v6-lr7 (q218/swap218.setup), v5 = cl7chain_v5-test (q211/swap211.setup, the Q211 configuration).
  SCRIPT is run as __main__ in this process (q132/run132.py jobs, or q218/test218.py D xs0chain E), exactly as RUN218.sh does via
  swap218.py / swap211.py SCRIPT ARGS.  Counters (wrappers only, results unchanged): lr7ip.solve calls by status (v6),
  plane7.r7_read calls and plane7.family_prep calls (both configs).
  OUTPRE.cnt.json  deterministic counts (hashed)            OUTPRE.rt.json  wall clock and peak memory (TEST facts, NOT hashed)
  peak memory = resource.getrusage(RUSAGE_SELF).ru_maxrss (KiB on Linux) of this process at exit."""
import sys, os, time, json, resource, runpy, collections
t_start = time.perf_counter()
R = '/tmp/pt019a/02-m2/q029'
assert sys.flags.optimize == 0 and sys.flags.isolated == 1, 'run with python3.12 -I (assertions on, no -O)'
try:
    assert False; ASSERTS = False
except AssertionError: ASSERTS = True
assert ASSERTS
cfg, outpre, script = sys.argv[1], os.path.abspath(sys.argv[2]), os.path.abspath(sys.argv[3])
if cfg == 'v6':
    sys.path.insert(0, R + '/q218'); import swap218 as SW
elif cfg == 'v5':
    sys.path.insert(0, R + '/q211'); import swap211 as SW
else: raise SystemExit('CFG must be v6 or v5')
G, U2 = SW.setup()
import plane7 as P7
CNT = collections.Counter()
_fp = P7.family_prep
def family_prep(A):
    CNT['plane7.family_prep'] += 1; return _fp(A)
P7.family_prep = family_prep
_r7 = P7.r7_read
def r7_read(A, x, u=None):
    CNT['plane7.r7_read'] += 1; return _r7(A, x, u)
P7.r7_read = r7_read
if cfg == 'v6':
    import lr7bind6 as LB
    _solve = LB.lr7ip.solve
    def solve(u, *a, **k):
        r = _solve(u, *a, **k); CNT['lr7ip.solve'] += 1
        CNT['lr7ip.solve status %s' % (r.get('status') if isinstance(r, dict) else None)] += 1; return r
    LB.lr7ip.solve = solve
    _lr = LB.lr7_read
    def lr7_read(A, x, u=None):
        CNT['lr7bind6.lr7_read'] += 1; return _lr(A, x, u)
    LB.lr7_read = lr7_read
sys.argv = [script] + sys.argv[4:]
t0 = time.perf_counter(); exc = None
try: runpy.run_path(script, run_name='__main__')
except SystemExit as e: exc = 'SystemExit %r' % (e.code,)
t1 = time.perf_counter()
ru = resource.getrusage(resource.RUSAGE_SELF)
json.dump(dict(cfg=cfg, script=os.path.relpath(script, R), args=sys.argv[1:], counts=dict(sorted(CNT.items())), exit=exc),
          open(outpre + '.cnt.json', 'w'), indent=1, sort_keys=True)
json.dump(dict(cfg=cfg, script=os.path.relpath(script, R), args=sys.argv[1:], wall_s_script=round(t1 - t0, 3),
               wall_s_total=round(t1 - t_start, 3), ru_maxrss_kib=ru.ru_maxrss, ru_utime_s=round(ru.ru_utime, 3),
               ru_stime_s=round(ru.ru_stime, 3), python=sys.version.split()[0], cpus=os.cpu_count()),
          open(outpre + '.rt.json', 'w'), indent=1, sort_keys=True)
