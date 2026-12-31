"""PT019-Q224 (Hesper, A03) rt224.py -- the Q221 runtime wrapper (q221/rt221.py, cfg v6) with FP1 installed (fp224.py).  Nothing in the
chain is changed; counters are wrappers only.  python3.12 -I -B rt224.py OUTPRE SCRIPT [ARGS...]
  OUTPRE.cnt.json  deterministic counts (hashed): lr7ip.solve by status, plane7.r7_read, plane7.family_prep, plane7._CACHE size at
                   exit, and the FP1 counters (fp224.CNT: calls / hit / miss / gate ops / acceptance ops)
  OUTPRE.rt.json   wall clock (perf_counter around the runpy section), ru_maxrss (KiB), utime/stime, load average before/after (NOT hashed)"""
import sys, os, time, json, resource, runpy, collections
t_start = time.perf_counter(); la0 = os.getloadavg()
R = '/tmp/pt019a/02-m2/q029'
assert sys.flags.optimize == 0 and sys.flags.isolated == 1, 'run with python3.12 -I (assertions on, no -O)'
try:
    assert False; ASSERTS = False
except AssertionError: ASSERTS = True
assert ASSERTS
outpre, script = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
sys.path.insert(0, R + '/q224'); import fp224
G, U2 = fp224.setup()                    # swap218.setup() (SHA-checked v6-lr7) + FP1 on lr7bind6.lr7_read
import plane7 as P7, lr7bind6 as LB
assert getattr(LB.lr7_read, 'fp224', False)
CNT = collections.Counter()
_fp = P7.family_prep
def family_prep(A):
    CNT['plane7.family_prep'] += 1; return _fp(A)
P7.family_prep = family_prep
_r7 = P7.r7_read
def r7_read(A, x, u=None):
    CNT['plane7.r7_read'] += 1; return _r7(A, x, u)
P7.r7_read = r7_read
_solve = LB.lr7ip.solve
def solve(u, *a, **k):
    r = _solve(u, *a, **k); CNT['lr7ip.solve'] += 1
    CNT['lr7ip.solve status %s' % (r.get('status') if isinstance(r, dict) else None)] += 1; return r
LB.lr7ip.solve = solve
sys.argv = [script] + sys.argv[3:]
t0 = time.perf_counter(); exc = None
try: runpy.run_path(script, run_name='__main__')
except SystemExit as e: exc = 'SystemExit %r' % (e.code,)
t1 = time.perf_counter()
ru = resource.getrusage(resource.RUSAGE_SELF)
CNT['plane7._CACHE_at_exit'] = len(P7._CACHE)
json.dump(dict(cfg='v6+fp1', script=os.path.relpath(script, R), args=sys.argv[1:], counts=dict(sorted(CNT.items())),
               fp1=dict(sorted(fp224.CNT.items())), exit=exc), open(outpre + '.cnt.json', 'w'), indent=1, sort_keys=True)
json.dump(dict(cfg='v6+fp1', script=os.path.relpath(script, R), args=sys.argv[1:], wall_s_script=round(t1 - t0, 3),
               wall_s_total=round(t1 - t_start, 3), ru_maxrss_kib=ru.ru_maxrss, ru_utime_s=round(ru.ru_utime, 3),
               ru_stime_s=round(ru.ru_stime, 3), loadavg_before=la0, loadavg_after=os.getloadavg(), python=sys.version.split()[0],
               cpus=os.cpu_count()), open(outpre + '.rt.json', 'w'), indent=1, sort_keys=True)
