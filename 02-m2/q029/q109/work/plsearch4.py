import sys, random, time, math
sys.path.insert(0, 'run/ext/a49v2'); import selector as S
rng = random.Random(int(sys.argv[1])); t0 = time.time(); br = {}; keep = []
while time.time() - t0 < float(sys.argv[2]):
    p = [rng.randint(-2, 2) for _ in range(5)]; q = [rng.randint(-2, 2) for _ in range(5)]
    if any(x == 0 and y == 0 for x, y in zip(p, q)): continue
    try: p2, q2, D = S.reduced_plane([p, q])
    except Exception: continue
    m, c = S.centre_grid([p2, q2], (2,6,4,12,11,10,9,8,7,5,3))
    if c is None: m, c = S.centre_grid([p2, q2], range(13, 25))
    if c is not None: continue
    a = rng.randint(10**18, 10**19); b = rng.randint(10**18, 10**19)
    if math.gcd(a, b) != 1: continue
    U = [a * x + b * y for x, y in zip(p, q)]
    if len(set(map(abs, U))) < 5: continue
    try: r = S.select(U); k = r.branch
    except Exception as e: k = 'EXC ' + type(e).__name__
    br[k] = br.get(k, 0) + 1
    if k == 'plane-low': keep.append((tuple(p), tuple(q), r.shortest_relation_squared, r.plane_determinant))
print(br); [print('PL', h) for h in sorted(set(keep))[:12]]
