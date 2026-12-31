"""PT019-Q161 torusreach161.py -- abstract L144-failure search restricted to planes that low_relation can build:
P = kernel([z, z2, l]) (rank-3 normals), |z|^2 <= 5, |z2|^2 <= 37, l random with entries in [-L, L]; basis of P from the frozen
m2_first.int_kernel (q052 tree, read-only).  DS11 failure tested exactly by residue masks (basis independent).
usage: SEED SECONDS L"""
import sys, random, json, itertools, time
sys.dont_write_bytecode = True
sys.path.insert(0, '/workspace/work/pt019/q161/run/frozen/q052'); import m2_first as M
DS11 = (2, 6, 4, 12, 11, 10, 9, 8, 7, 5, 3)
MASK = {}
for d in DS11:
    for a in range(d):
        for b in range(d):
            m = 0; i = 0
            for x in range(d):
                for y in range(d):
                    s = (x * a + y * b) % d
                    if 6 * min(s, d - s) > d: m |= 1 << i
                    i += 1
            MASK[(d, a, b)] = m
def fails(cols):
    for d in DS11:
        m = -1
        for a, b in cols:
            m &= MASK[(d, a % d, b % d)]
            if not m: break
        if m: return False
    return True
seed, secs, L = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
V5 = [v for v in itertools.product(range(-2, 3), repeat=5) if 0 < sum(t * t for t in v) <= 5]
V37 = [v for v in itertools.product(range(-6, 7), repeat=5) if 0 < sum(t * t for t in v) <= 37]
t0 = time.time(); n = 0; hits = []; zero_col = 0
while time.time() - t0 < secs:
    N3 = [list(rng.choice(V5)), list(rng.choice(V37)), [rng.randint(-L, L) for _ in range(5)]]
    if M.rank_exact(N3) != 3: continue
    K = M.int_kernel(N3, 5)
    cols = list(zip(K[0], K[1]))
    if any(c == (0, 0) for c in cols): zero_col += 1; continue     # a coordinate vanishing on P: U in P would have a zero entry
    n += 1
    if fails(cols): hits.append(dict(normals=N3, cols=cols))
print(json.dumps(dict(seed=seed, L=L, seconds=secs, planes=n, zero_column_planes_skipped=zero_col, ds11_fail=len(hits), first=hits[:200])))
