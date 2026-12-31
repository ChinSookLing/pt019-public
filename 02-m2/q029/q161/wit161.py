"""PT019-Q161 wit161.py -- try candidate witnesses for selector L146 through the REAL entry selector.select (read-only import,
centre_grid wrapped in memory to log caller lines).  Candidates: U = {alpha} + four speeds W from the torusreach hits.
usage: python3 -I -B wit161.py W1,W2,W3,W4 ALPHA_MAX"""
import sys, hashlib, json, collections
sys.dont_write_bytecode = True
SD = '/workspace/work/pt019/q161/run/ext/a49v2'
assert hashlib.sha256(open(SD + '/selector.py', 'rb').read()).hexdigest() == '43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad'
sys.path.insert(0, SD); import selector as S
orig = S.centre_grid; LOG = []
def wrapped(base, dens, start=None):
    res = orig(base, dens, start); LOG.append((sys._getframe(1).f_lineno, res[1] is None, [list(b) for b in base])); return res
S.centre_grid = wrapped
W = [int(v) for v in sys.argv[1].split(',')]; AM = int(sys.argv[2]); C = collections.Counter(); hits = []
for a in range(1, AM + 1):
    U = W + [a]
    if len({abs(v) for v in U}) < 5: continue
    LOG.clear()
    try: r = S.select(U); br = r.branch; t = r.time
    except Exception as e: br = 'exc:' + type(e).__name__; t = None
    C[br] += 1; lines = [l for l, _, _ in LOG]
    for l in lines: C['L%d' % l] += 1
    if 146 in lines:
        hits.append(dict(speeds=U, branch=br, time=str(t), calls=[(l, n) for l, n, _ in LOG], base144=[b for l, _, b in LOG if l == 144]))
print(json.dumps(dict(W=W, alpha_max=AM, counts=dict(C), L146_hits=len(hits), first=hits[:3])))
