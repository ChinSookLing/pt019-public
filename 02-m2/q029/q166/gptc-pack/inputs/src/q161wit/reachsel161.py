"""PT019-Q161 reachsel161.py -- for each abstract L144-failure plane P (torusreach161 hits, basis cols), send U = a p + b q through
the REAL selector.select (read-only import; centre_grid wrapped in memory) and log whether L144 / L146 run.
usage: python3 -I -B reachsel161.py HITS.json TRIES SEED"""
import sys, hashlib, json, collections, random
from math import gcd
sys.dont_write_bytecode = True
SD = '/workspace/work/pt019/q161/run/ext/a49v2'
assert hashlib.sha256(open(SD + '/selector.py', 'rb').read()).hexdigest() == '43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad'
sys.path.insert(0, SD); import selector as S
orig = S.centre_grid; LOG = []
def wrapped(base, dens, start=None):
    res = orig(base, dens, start); LOG.append((sys._getframe(1).f_lineno, res[1] is not None, [list(b) for b in base])); return res
S.centre_grid = wrapped
H = json.load(open(sys.argv[1]))['first']; T = int(sys.argv[2]); rng = random.Random(int(sys.argv[3]))
C = collections.Counter(); wit = []
for h in H:
    p = [c[0] for c in h['cols']]; q = [c[1] for c in h['cols']]
    for _ in range(T):
        a, b = rng.randint(-10 ** 4, 10 ** 4), rng.randint(-10 ** 4, 10 ** 4)
        if gcd(a, b) != 1: continue
        U = [a * x + b * y for x, y in zip(p, q)]
        if 0 in U or len({abs(v) for v in U}) < 5: continue
        LOG.clear(); C['inputs'] += 1
        try: r = S.select(U); br = r.branch; t = str(r.time)
        except Exception as e: br = 'exc:' + type(e).__name__; t = None
        C[br] += 1
        for l, _, _ in LOG: C['L%d' % l] += 1
        if any(l == 146 for l, _, _ in LOG):
            wit.append(dict(speeds=U, branch=br, time=t, calls=[(l, f) for l, f, _ in LOG], plane=h['cols']))
print(json.dumps(dict(planes=len(H), counts=dict(C), L146_hits=len(wit), first=wit[:200])))
