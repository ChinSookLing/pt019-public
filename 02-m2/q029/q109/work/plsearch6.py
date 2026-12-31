import sys, random, time, math, itertools
sys.path.insert(0, 'run/ext/a49v2'); import selector as S, lattice as Lt
rng = random.Random(int(sys.argv[1])); t0 = time.time(); br = {}; hits = set(); C = int(sys.argv[3])
smallz = [z for z in itertools.product(range(-2, 3), repeat=5) if 3 <= sum(x*x for x in z) <= 6]
while time.time() - t0 < float(sys.argv[2]):
    z1, z2 = rng.choice(smallz), rng.choice(smallz)
    K = Lt.kernel([list(z1), list(z2)])
    if len(K) != 3: continue
    co = [rng.randint(-C, C) for _ in range(3)]
    U = [sum(co[k] * K[k][i] for k in range(3)) for i in range(5)]
    if any(v == 0 for v in U): continue
    g = math.gcd(*U); V = sorted({abs(v) // g for v in U})
    if len(V) < 5 or sum(v*v for v in V) < S.TAIL: continue
    try: r = S.select(V); k = r.branch
    except Exception as e: k = 'EXC'
    br[k] = br.get(k, 0) + 1
    if k == 'plane-low': hits.add((tuple(V), r.shortest_relation_squared, r.plane_determinant))
print("#", br, "distinct plane-low", len(hits))
for h in sorted(hits): print("%s\t%d\t%d" % (",".join(map(str, h[0])), h[1], h[2]))
