"""A03 (Hesper) KEY-14 check (e): cross-check with PT-008 TF-7 reader C45 (frozen reader/t7.py from
PT008-TF67-Replay-v1.1.zip, wrapped exactly as its replay.py select7: distinct |speeds|, pad with least
unused positives, sort).  Both readers are black boxes; both outputs D3-checked by A03 (1/7, equality legal).
Answers may differ."""
import sys, random, math, collections, time, itertools
from fractions import Fraction
sys.path.insert(0, '/workspace/work/sweep/key14/a00/PT019-KEY-14-A00')
sys.path.insert(0, '/workspace/work/sweep/key14/tf7/c45/reader')
import seven as K14
from t7 import read as c45read
def select7(u):
    s = set(map(abs, u)); c = 1
    while len(s) < 6:
        s.add(c); c += 1
    r = c45read(tuple(sorted(s))); return r.time, r.route
def d3(W, t):
    a, d = t.numerator, t.denominator
    if not (0 < a < d): return False
    return all(7 * min((a*v) % d, d - (a*v) % d) >= d for v in W)
N, seed, H = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed)
def gen(i):
    kind = i % 4
    W = [rng.randrange(1, H) for _ in range(6)]
    if kind == 1:
        W = [w + (1 if w % 7 == 0 else 0) for w in W]
        for j in rng.sample(range(6), rng.randrange(1, 6)): W[j] = 7 * rng.randrange(1, H // 7 + 2)
    elif kind == 2:
        W[rng.randrange(6)] = W[rng.randrange(6)]
    elif kind == 3:
        W = [rng.randrange(1, 31) for _ in range(6)]
    return tuple(w * rng.choice([1, -1]) for w in W)
stat = collections.Counter(); bad = []; same = 0; n = 0; t0 = time.time()
for i in range(N):
    W = gen(i)
    if math.gcd(*W) == 0: continue
    n += 1
    try: t1, r1 = K14.seven(W)
    except Exception as e: bad.append((W, 'K14 EXC', repr(e)[:60])); t1 = None
    try: t2, r2 = select7(W)
    except Exception as e: bad.append((W, 'C45 EXC', repr(e)[:60])); t2 = None
    if t1 is not None and not d3(W, t1): bad.append((W, 'K14 D3FAIL', str(t1)))
    if t2 is not None and not d3(W, t2): bad.append((W, 'C45 D3FAIL', str(t2)))
    if t1 is not None and t2 is not None:
        stat[(r1.split('-')[0], r2.split('/')[-1].split('-')[0])] += 1
        same += (t1 == t2)
print('tables', n, 'H', H, 'failures', len(bad), 'identical times', same, '%.0fs' % (time.time()-t0))
print('route pairs (KEY-14, C45):', sorted(stat.items()))
for b in bad[:20]: print('  BAD', b)
