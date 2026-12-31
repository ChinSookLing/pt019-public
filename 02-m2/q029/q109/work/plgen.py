"""PT019-Q109 plane-low generator (TEST): U = a*p + b*q on the rank-2 kernel of three short relations (|z_i|^2 in 3..6),
|a|,|b| <= C, normalized as select does (gcd, abs, distinct, sorted); keeps the inputs whose v2 select branch is plane-low."""
import sys, random, time, math, itertools
sys.path.insert(0, sys.argv[4]); import selector as S, lattice as Lt
rng = random.Random(int(sys.argv[1])); t0 = time.time(); br = {}; hits = {}; C = int(sys.argv[3])
smallz = [z for z in itertools.product(range(-2, 3), repeat=5) if 3 <= sum(x*x for x in z) <= 6]
while time.time() - t0 < float(sys.argv[2]):
    zs = [list(rng.choice(smallz)) for _ in range(3)]
    K = Lt.kernel(zs)
    if len(K) != 2: continue
    a, b = rng.randint(-C, C), rng.randint(-C, C)
    U = [a * K[0][i] + b * K[1][i] for i in range(5)]
    if any(v == 0 for v in U): continue
    g = math.gcd(*U); V = sorted({abs(v) // g for v in U})
    if len(V) < 5 or sum(v*v for v in V) < S.TAIL: continue
    try: r = S.select(V); k = r.branch
    except Exception as e: k = 'EXC'
    br[k] = br.get(k, 0) + 1
    if k == 'plane-low': hits[tuple(V)] = (r.shortest_relation_squared, r.plane_determinant)
print('#', br, 'distinct plane-low', len(hits))
for V, (Z, D) in sorted(hits.items()): print('%s\t%d\t%d' % (','.join(map(str, V)), Z, D))
