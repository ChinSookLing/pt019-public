"""PT019-Q092 TEST contrast (Hesper, A03): for every F5-INT centre call recorded by chain6_v3.py (logs/*.f5.tsv),
recompute the OLD Q049/Q089 stand-in umn.lrc_time(v, 5) (frozen Q049 umn.py, imported unchanged; contrast only, not part
of the chain) and compare with the F5-INT time. Both re-checked with 5*min(q, d-q) >= d on |v| (exact integers).
Also: k_C2 records (logs/*.kc2.tsv) against the IDEA bound k*."""
import sys, os, hashlib, collections
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'q049'))
import umn
def c5(v, a, d): return 0 < a < d and all(5 * min(a * abs(x) % d, d - a * abs(x) % d) >= d for x in v)
seen = {}; tot = collections.Counter(); bysite = collections.defaultdict(collections.Counter); maxold = maxnew = 0
for run in ('chain6', 'chain6b', 'chain6s', 'edge', 'zr7', 'zr8'):
    for ln in open(os.path.join(HERE, 'logs', run + '.f5.tsv')):
        site, vs, a, d, br, st = ln.rstrip('\n').split('\t'); v = list(map(int, vs.split(','))); a, d = int(a), int(d)
        key = tuple(sorted(set(map(abs, v))))
        if key not in seen: seen[key] = umn.lrc_time(v, 5)
        oc, oD = seen[key]
        tot['rows'] += 1; tot['new_ok'] += c5(v, a, d); tot['old_ok'] += c5(v, oc, oD)
        tot['sameD'] += (oD == d); tot['sameT'] += ((oc, oD) == (a, d)); tot['new_le_old'] += (d <= oD)
        s = site if not site.startswith('umn_r') else site
        bysite[run + ':' + s]['n'] += 1; bysite[run + ':' + s]['sameT'] += ((oc, oD) == (a, d))
        maxold = max(maxold, oD); maxnew = max(maxnew, d)
for k in sorted(bysite): print('RUN', k, dict(bysite[k]))
tot['distinct'] = len(seen)
print('ALL', dict(tot), 'max old D', maxold, 'max F5-INT d', maxnew)
kc = []
for run in ('chain6', 'chain6b', 'chain6s'):
    p = os.path.join(HERE, 'logs', run + '.kc2.tsv')
    kc += [tuple(map(int, l.split())) for l in open(p) if l.strip()]
if kc:
    print('KC2 calls %d; k range %d..%d; k* range %d..%d; k <= k* in %d/%d; distinct (r, rho) %d'
          % (len(kc), min(t[2] for t in kc), max(t[2] for t in kc), min(t[3] for t in kc), max(t[3] for t in kc),
             sum(t[2] <= t[3] for t in kc), len(kc), len({(t[0], t[1]) for t in kc})))
