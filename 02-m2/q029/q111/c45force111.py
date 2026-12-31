"""PT019-Q111: forced C45 fallback TEST. The pair phase of d4cl7.witness hit on every natural call (and on every random u
searched by pairmiss111.py), so the line it falls through to -- `return CLB.c45_fallback(u)` = CL7.c45_read -- is driven
directly here on (a) the 48 chain inputs u of seeds 45/46 and (b) COUNT random primitive six-speed inputs up to MAXV.
Each result is checked with the chain's own acceptance d4cl7.ok (7 min >= D) and independently.
usage: python3 -I c45force111.py SEED COUNT MAXV OUT"""
import sys, os, random, math, time, collections
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'cl7chain'))
import cl7bind as CLB, d4cl7 as D4
seed, count, maxv, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
U = []
for f in ('logs/chain45.out', 'logs/chain46.out'):
    for l in open(os.path.join(HERE, f)):
        if l.startswith('u='): U.append(('chain', tuple(map(int, l[2:].split(' ')[0].split(',')))))
rng = random.Random(seed)
while len(U) < 48 + count:
    u = tuple(sorted(rng.sample(range(1, maxv + 1), 6)))
    if math.gcd(*u) == 1: U.append(('random', u))
C = collections.Counter(); t0 = time.time()
with open(out, 'w') as f:
    f.write('# %s\nsrc\tu\troute\ta/D\tok\n' % CLB.BIND)
    for src, u in U:
        try:
            a, D = CLB.c45_fallback(list(u)); good = D4.ok(list(u), a, D) and math.gcd(a, D) == 1
            indep = 0 < a < D and all(7 * min(a * v % D, D - a * v % D) >= D for v in u)
            C[src + '.ok' if good and indep else src + '.BAD'] += 1; C['route.' + CLB.REC[-1][2]] += 1
            f.write('%s\t%s\t%s\t%d/%d\t%d\n' % (src, ','.join(map(str, u)), CLB.REC[-1][2], a, D, int(good and indep)))
        except Exception as e:
            C[src + '.EXC.' + type(e).__name__] += 1; f.write('%s\t%s\tEXC %r\t-\t0\n' % (src, ','.join(map(str, u)), e))
print('c45 forced', len(U), dict(sorted(C.items())), 'wall %.0fs' % (time.time() - t0))
