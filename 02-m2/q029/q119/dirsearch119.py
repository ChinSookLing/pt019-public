"""PT019-Q119 (Hesper) dirsearch119.py -- supplementary directed search (iii): six-speed inputs whose t7.read route is NOT
'read at rank 0' (to exercise to_rank3 r>=1, layered, anchors). Reads route only through the real binding CL7.c45_read.
usage: python3 -I dirsearch119.py SEED SECONDS MAXV OUT"""
import sys, os, random, math, time, collections
sys.dont_write_bytecode = True
sys.path.insert(0, '/workspace/work/pt019/q111/cl7chain')
import cl7bind as CLB
seed, secs, maxv, out = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
rng = random.Random(seed); C = collections.Counter(); keep = collections.defaultdict(list); t0 = time.time(); n = 0
fams = ['small', 'mult13', 'ap']
while time.time() - t0 < secs:
    f = fams[n % 3]; n += 1
    if f == 'small': u = tuple(sorted(rng.sample(range(1, maxv + 1), 6)))
    elif f == 'mult13':
        base = rng.choice([13013, 1001 * rng.randint(1, 20), 169 * rng.randint(1, 40)])
        u = tuple(sorted(set([13013, base] + rng.sample(range(1, 3000), 4))))
        if len(u) != 6: continue
    else:
        a, d = rng.randint(1, 30), rng.randint(1, 30); u = tuple(sorted(a + d * k + rng.choice([0, 0, 1]) * k for k in range(6)))
        if len(set(u)) != 6: continue
    if math.gcd(*u) != 1: continue
    try: r = CLB.CL.c45_read(u).route
    except Exception as e: r = 'EXC ' + type(e).__name__
    C[(f, r)] += 1
    if r != 'read at rank 0' and len(keep[r]) < 40: keep[r].append(u)
with open(out, 'w') as fo:
    fo.write('# %s\n# tried %d in %.0fs: %s\n' % (CLB.BIND, n, time.time() - t0, dict(sorted(C.items()))))
    for r, us in sorted(keep.items()):
        for u in us: fo.write('%s\t%s\n' % (r, ','.join(map(str, u))))
print(dict(sorted(C.items())))
