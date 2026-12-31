"""PT019-Q161 sel161.py -- L146 targeted search through the REAL A49-T01 entry selector.select (selector.py 43310791..., the
Q109 poly45-v2 package tree used by chain6_v7/v8; imported read-only, file not edited).  centre_grid is wrapped by module
attribute (in memory only) to log the caller line (L135 / L144 / L146) and, at L144, the 2x5 plane basis [p, q].
Families: 'plane' U = a p + b q, p, q random in [-K, K]^5 (3 short relations => low_relation rank-1 stage);
'plane5' same with one coordinate column forced = 0 mod 5 (necessary for L146 by the d = 5 lemma, see card sec 4);
'plane5x' column forced 0 mod 5 AND all 2x2 minors = 0 mod 11 (necessary at d = 11 unless a column is 0 mod 11).
usage: python3 -I -B sel161.py FAMILY SEED SECONDS K"""
import sys, os, time, random, hashlib, json, collections
from math import gcd
sys.dont_write_bytecode = True
SD = '/workspace/work/pt019/q161/run/ext/a49v2'
assert hashlib.sha256(open(SD + '/selector.py', 'rb').read()).hexdigest() == '43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad'
sys.path.insert(0, SD); import selector as S
fam, seed, secs, K = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
orig = S.centre_grid; CALL = collections.Counter(); HIT = []; COLS = collections.Counter(); CUR = [None]
def wrapped(base, dens, start=None):
    ln = sys._getframe(1).f_lineno; CALL[ln] += 1
    res = orig(base, dens, start)
    if ln == 144:
        cols = list(zip(*base)); COLS['L144'] += 1
        COLS['col0mod5'] += any(a % 5 == 0 and b % 5 == 0 for a, b in cols)
        COLS['c_none'] += res[1] is None
    if ln == 146: HIT.append(dict(U=CUR[0], base=[list(b) for b in base], found=res[1] is not None))
    return res
S.centre_grid = wrapped
rng = random.Random(seed); t0 = time.time(); C = collections.Counter()
def vec(): return [rng.randint(-K, K) for _ in range(5)]
while time.time() - t0 < secs:
    p, q = vec(), vec()
    if fam in ('plane5', 'plane5x'):
        j = rng.randrange(5); p[j] = 5 * rng.randint(-1, 1) or 5; q[j] = 5 * rng.randint(-1, 1)
    if fam == 'plane5x':
        w = (rng.randint(1, 4), rng.randint(-4, 4)); s = [rng.randint(1, 5) * rng.choice((1, -1)) for _ in range(5)]
        for i in range(5):
            if i != j: p[i], q[i] = (s[i] * w[0]) % 11 - 11 * rng.randint(0, 1), (s[i] * w[1]) % 11 - 11 * rng.randint(0, 1)
    a, b = rng.randint(1, 10 ** rng.randint(1, 4)), rng.randint(-10 ** 4, 10 ** 4)
    if gcd(a, b) != 1: continue
    U = [a * x + b * y for x, y in zip(p, q)]
    if 0 in U or len({abs(v) for v in U}) < 5: continue
    C['inputs'] += 1; CUR[0] = U
    try:
        r = S.select(U); C['branch:' + r.branch] += 1
    except Exception as e:
        C['exc:' + type(e).__name__] += 1
print(json.dumps(dict(family=fam, seed=seed, K=K, seconds=secs, counts=dict(C), centre_grid_calls={'L%d' % k: v for k, v in sorted(CALL.items())},
                      L144=dict(COLS), L146_hits=len(HIT)), sort_keys=True))
if HIT:
    with open('L146_witness_%s_%d.json' % (fam, seed), 'w') as f: json.dump(HIT[:20], f)
