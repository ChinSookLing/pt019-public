import sys, random, time, math
sys.path.insert(0, 'run/ext/a49v2'); import selector as S
rng = random.Random(int(sys.argv[1])); t0 = time.time(); br = {}; hits = []
while time.time() - t0 < float(sys.argv[2]):
    p = [rng.randint(-3, 3) for _ in range(5)]; q = [rng.randint(-3, 3) for _ in range(5)]
    a = rng.randint(10**18, 10**19); b = rng.randint(10**18, 10**19)
    if math.gcd(a, b) != 1: continue
    U = [a * x + b * y for x, y in zip(p, q)]
    if any(v == 0 for v in U) or len(set(map(abs, U))) < 5: continue
    try: r = S.select(U)
    except Exception as e: br['EXC'] = br.get('EXC', 0) + 1; continue
    br[r.branch] = br.get(r.branch, 0) + 1
    if r.branch == 'plane-low': hits.append((p, q, r.shortest_relation_squared, r.plane_determinant))
print(br); [print('HIT', h) for h in hits[:30]]
