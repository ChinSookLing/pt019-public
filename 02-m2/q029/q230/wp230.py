"""PT019-Q230 (Hesper A03) wp230.py -- the Q224 runtime wrapper (q224/rt224.py: cl7chain_v6-lr7 via swap218 SHA-checked loader + FP1
via fp224) with the Q230 read-only probes: gsoprobe230 on the relation-basis GSO / LLL / Lagrange (slot R2: zrd4 gso/lll/lagrange/
is_lll/gram_dets, g1.relation_basis5) and lr7probe230 on LR7-IP (lll / gso / inP / L295 sort / L302).  No frozen file is changed;
wrappers return the wrapped results unchanged.
usage: python3.12 -I -B wp230.py OUTPRE SCRIPT [ARGS...]   (run in the output directory, as RUN224.sh q/)
  OUTPRE.w230.json  deterministic probe tables (hashed)      OUTPRE.cnt.json  rt224-style counts (hashed)
  OUTPRE.rt.json    wall clock / RSS / load (NOT hashed)
env Q230_GSO_TRACE=1: count every fractions.py call inside each LR7-IP gso() (slow; used on replay45 only)."""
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
G, U2 = fp224.setup()
sys.path.insert(0, R + '/q230'); import gsoprobe230 as GP, lr7probe230 as LP
import plane7 as P7, lr7bind6 as LB, zrd4 as Z, g1 as G1
assert getattr(LB.lr7_read, 'fp224', False)
assert G.Z is Z and G.G1 is G1 and G1.Z is Z
for m, lab in ((Z, 'zrd4'), (G1, 'g1'), (G, 'g2cl7_v4')): GP.FILES[os.path.realpath(m.__file__)] = lab
GP.wrap_gso(Z, 'gso', 'zrd4.gso')
GP.wrap_reduce(Z, 'lll', 'zrd4.lll'); GP.wrap_reduce(Z, 'lagrange', 'zrd4.lagrange', lagr_code=Z.lagrange.__code__)
GP.wrap_reduce(G1, 'relation_basis5', 'g1.relation_basis5')
LP.install(LB.lr7ip, trace=os.environ.get('Q230_GSO_TRACE') == '1')
CNT = collections.Counter()
_solve = LB.lr7ip.solve
def solve(u, *a, **k):
    r = _solve(u, *a, **k); CNT['lr7ip.solve'] += 1
    CNT['lr7ip.solve status %s' % (r.get('status') if isinstance(r, dict) else None)] += 1; return r
LB.lr7ip.solve = solve
_rb = G.rel_basis
def rel_basis(x):
    CNT['g2cl7_v4.rel_basis r=%d' % len(x)] += 1; return _rb(x)
G.rel_basis = rel_basis
sys.argv = [script] + sys.argv[3:]
t0 = time.perf_counter(); exc = None
try: runpy.run_path(script, run_name='__main__')
except SystemExit as e: exc = 'SystemExit %r' % (e.code,)
t1 = time.perf_counter()
ru = resource.getrusage(resource.RUSAGE_SELF)
sys.monitoring.set_events(4, 0)
json.dump(dict(cfg='v6+fp1+q230probe', script=os.path.relpath(script, R), args=sys.argv[1:], counts=dict(sorted(CNT.items())),
               fp1=dict(sorted(fp224.CNT.items())), exit=exc), open(outpre + '.cnt.json', 'w'), indent=1, sort_keys=True)
json.dump(dict(gso=GP.dump(), lr7=dict(sorted((k, dict(sorted(v.items()))) for k, v in LP.R.items()))),
          open(outpre + '.w230.json', 'w'), indent=0, sort_keys=True)
json.dump(dict(script=os.path.relpath(script, R), args=sys.argv[1:], wall_s_script=round(t1 - t0, 3), wall_s_total=round(t1 - t_start, 3),
               ru_maxrss_kib=ru.ru_maxrss, ru_utime_s=round(ru.ru_utime, 3), loadavg_before=la0, loadavg_after=os.getloadavg(),
               python=sys.version.split()[0], cpus=os.cpu_count()), open(outpre + '.rt.json', 'w'), indent=1, sort_keys=True)
