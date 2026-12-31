import sys, random, time, math
sys.path.insert(0, 'run/ext/a49v2'); import selector as S
rng = random.Random(int(sys.argv[1])); t0 = time.time(); n = 0; none = []
while time.time() - t0 < float(sys.argv[2]):
    p = [rng.randint(-int(sys.argv[3]), int(sys.argv[3])) for _ in range(5)]; q = [rng.randint(-int(sys.argv[3]), int(sys.argv[3])) for _ in range(5)]
    if all(x*q[0]==y*p[0] for x,y in zip(q,p)) : continue
    try: p2, q2, D = S.reduced_plane([p, q])
    except Exception: continue
    n += 1
    m, c = S.centre_grid([p2, q2], (2,6,4,12,11,10,9,8,7,5,3))
    if c is None: m, c = S.centre_grid([p2, q2], range(13, 25))
    if c is None: none.append((tuple(p2), tuple(q2), D))
print('planes', n, 'no centre', len(none))
for h in sorted(set(none))[:20]: print('NONE', h)
