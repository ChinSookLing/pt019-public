"""PT019-Q224 bench224.py: python3.12 -I -B bench224.py -> FP1 per-call wall cost (TEST fact, NOT deterministic, not hashed).
Inputs: the 1,852 table-exit rows (u, A, x) of Q221 h1 run132 edge (q221/runs/h1/r/v6/edge.r7.tsv).  For each row the FP1 gate alone
(MISS rows) or gate + lr7bind6 L21-28 domain checks + C_ok(1,7) (HIT rows) is timed with perf_counter_ns over REP repetitions, in the
same process as fp224 (v6-lr7 loaded by swap218.setup, SHA-checked); the frozen adapter / solver are NOT called."""
import sys, os, ast, time, statistics
sys.path.insert(0, '/tmp/pt019a/02-m2/q029/q224'); import fp224
fp224.setup(); import plane7 as P7
from math import gcd
REP = 200
rows = [l.split('\t') for l in open('/tmp/pt019a/02-m2/q029/q221/runs/h1/r/v6/edge.r7.tsv').read().split('\n')[1:] if l]
rows = [(ast.literal_eval(a), ast.literal_eval(b), ast.literal_eval(c)) for a, b, c, d, e in rows]
def hitpath(A, x, u):
    P7.check_family(A)
    assert len(x) == 2 and all(isinstance(v, int) for v in x) and gcd(x[0], x[1]) == 1
    uu = [a * x[0] + b * x[1] for a, b in A]; assert all(uu) and list(u) == uu
    return fp224.cok17(uu)
miss, hit, dom = [], [], []
for u, A, x in rows:
    ok, k = fp224.gate(u)
    t0 = time.perf_counter_ns()
    for _ in range(REP): fp224.gate(u)
    tg = (time.perf_counter_ns() - t0) / REP
    if not ok: miss.append(tg); continue
    t0 = time.perf_counter_ns()
    for _ in range(REP): fp224.gate(u); hitpath(A, x, u)
    hit.append((time.perf_counter_ns() - t0) / REP)
    t0 = time.perf_counter_ns()
    for _ in range(REP):
        P7.check_family(A); uu = [a * x[0] + b * x[1] for a, b in A]
    dom.append((time.perf_counter_ns() - t0) / REP)
print('MISS rows %d: FP1 gate wall per call mean %.0f ns median %.0f ns max %.0f ns | total over all misses %.3f ms' % (
    len(miss), statistics.mean(miss), statistics.median(miss), max(miss), sum(miss) / 1e6))
print('HIT rows %d: gate + domain checks + C_ok(1,7) per call mean %.0f ns median %.0f ns max %.0f ns (of which check_family + u=Ax mean %.0f ns, also paid by the frozen adapter)' % (
    len(hit), statistics.mean(hit), statistics.median(hit), max(hit), statistics.mean(dom)))
