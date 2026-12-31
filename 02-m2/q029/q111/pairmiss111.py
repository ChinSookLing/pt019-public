"""PT019-Q111: search for six-speed inputs u on which the d4 pair phase (15 pair denominators D = u_i + u_j, a = 1..D-1,
closed 7 min >= D) finds no witness, so that d4cl7.witness must take the real CL7.c45_read fallback (TEST, directed).
usage: python3 -I pairmiss111.py SEED COUNT MAXV OUT"""
import sys, random, math
seed, count, maxv, out = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
def ok(u, a, D): return 0 < a < D and all(7 * min(a * v % D, D - a * v % D) >= D for v in u)
def pair_hit(u):
    for i in range(6):
        for j in range(i + 1, 6):
            D = u[i] + u[j]
            for a in range(1, D):
                if ok(u, a, D): return True
    return False
rng = random.Random(seed); miss = []; seen = set(); tried = 0
while tried < count:
    u = tuple(sorted(rng.sample(range(1, maxv + 1), 6)))
    if math.gcd(*u) != 1 or u in seen: continue
    seen.add(u); tried += 1
    if not pair_hit(u): miss.append(u)
open(out, 'w').write(''.join(','.join(map(str, u)) + '\n' for u in miss))
print('tried', tried, 'pair-phase misses', len(miss))
