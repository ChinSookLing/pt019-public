"""PT019-Q089 TEST contrast (Hesper, A03): for every sub-threshold call recorded by chain6_v2.py (logs/*.a49.tsv),
recompute the OLD Q049 stand-in m2_first.witness(u) (frozen ef21a943..., imported unchanged) and compare with the A49-T01
time. Re-check both with the closed integer test 6*min(r, D-r) >= D. Also confirm the stand-in reproduces the
'table witness a/D' values printed in the Q049 logs. Exact integers only."""
import sys, os, re, itertools, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'q049'))
assert hashlib.sha256(open(os.path.join(HERE, 'q049', 'm2_first.py'), 'rb').read()).hexdigest() == 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39'
import m2_first as M
def check6(u, a, D): return 0 < a < D and all(6 * min(a * v % D, D - a * v % D) >= D for v in u)
tot = dict(rows=0, distinct=0, a49_ok=0, old_ok=0, sameD=0, sameT=0, old_scan=0, a49D_pairsum=0)
seen = {}
for run in ('chain6', 'chain6b', 'chain6s', 'edge'):
    rows = [l.rstrip('\n').split('\t') for l in open(os.path.join(HERE, 'logs', run + '.a49.tsv'))]
    sub = dict(rows=len(rows), sameD=0, old_scan=0)
    for us, a, D, br in rows:
        u = list(map(int, us.split(','))); a, D = int(a), int(D)
        if us not in seen: seen[us] = M.witness(u)
        oa, oD, tag = seen[us]
        tot['rows'] += 1; tot['a49_ok'] += check6(u, a, D); tot['old_ok'] += check6(u, oa, oD)
        tot['sameD'] += (oD == D); tot['sameT'] += (oa, oD) == (a, D); sub['sameD'] += (oD == D)
        sc = tag == 'scan'; tot['old_scan'] += sc; sub['old_scan'] += sc
        tot['a49D_pairsum'] += D in {u[i] + u[j] for i, j in itertools.combinations(range(5), 2)}
    print('RUN %-7s %s' % (run, sub))
tot['distinct'] = len(seen)
print('ALL', tot)
# Q049 printed witnesses (dim L <= 3 lines) vs recomputed stand-in
lk = mm = 0
for run in ('chain6', 'chain6b', 'chain6s'):
    for ln in open(os.path.join(HERE, 'q049', run + '.out')):
        m = re.search(r'table witness (\d+)/(\d+)', ln)
        if m:
            u = list(map(int, re.match(r'u=([\d,]+)', ln).group(1).split(',')))
            lk += 1; mm += (int(m.group(1)), int(m.group(2))) == M.witness(u)[:2]
print('Q049 log table-witness lines %d, reproduced by stand-in %d' % (lk, mm))
