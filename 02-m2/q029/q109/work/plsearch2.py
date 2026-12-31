import sys, random, time, math
sys.path.insert(0, 'run/ext/a49v2'); import selector as S
rng = random.Random(int(sys.argv[1])); t0 = time.time(); br = {}; hits = []
orig_pt = S.plane_time
def pt(U, p, q):
    m, c = S.centre_grid([p, q], (2,6,4,12,11,10,9,8,7,5,3))
    if c is None: m, c = S.centre_grid([p, q], range(13, 25))
    hits.append((tuple(U), tuple(p), tuple(q), c is None)); return orig_pt(U, p, q)
S.plane_time = pt
M = int(sys.argv[3])
while time.time() - t0 < float(sys.argv[2]):
    U = sorted(rng.sample(range(1, M), 5))
    if sum(v*v for v in U) < S.TAIL: continue
    r = S.select(U); br[r.branch] = br.get(r.branch, 0) + 1
print(br); n0 = sum(1 for h in hits if h[3]); print('plane_time calls', len(hits), 'with c None', n0)
for h in [h for h in hits if h[3]][:15]: print('HIT', h)
