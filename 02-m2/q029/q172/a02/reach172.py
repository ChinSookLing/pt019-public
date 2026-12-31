"""PT019-Q172-A02 task B TEST: heights of rank-2 row matrices on (supersets of) the real CL6 entry paths, with the frozen
m2_first.int_kernel (ef21a943...).  Not a proof.  Lift shape (L1 / Q049 sec 1.1, V_i): pair i in {1..4}, |h_l| <= 4 for
l != i, 5;  |h_i - h_5| <= 4;  |h_5| <= 15  (so |h|_inf <= 19).  Rows are sorted by the basis_rows key (max|h|, h).
  P3  dim 3 / dim 4 top:  A = int_kernel(three independent lifts, 5)^T                 (5 x 2)
  P2  dim 2 top:          A3 = int_kernel(two independent lifts, 5)^T                 (5 x 3), then one C3 step
      A2 = A3 . int_kernel([c], 3)^T with c a random primitive vector, |c|_2 <= 30 L(A3)     (superset of ZR-D(3) failures)
  P1  dim 1 top:          A4 = int_kernel(one lift, 5)^T, C3 with |c|_2^2 <= 16875 L(A4)^2, then C3 with |c|_2 <= 30 L(A3)
For each: max |entry| of the rank-2 matrix, and the minimal sine gap between consecutive distinct row directions.
Family S check: does any sampled rank-2 matrix contain three rows (x,1),(x+1,1),(2x+1,2) up to sign/column swap with x >= 2^52?
usage: python3 -I reach172.py FROZDIR SEED COUNT_PER_PATH"""
import sys, os, random, math, hashlib, itertools
FROZ = sys.argv[1]
assert hashlib.sha256(open(os.path.join(FROZ, 'm2_first.py'), 'rb').read()).hexdigest().startswith('ef21a943')
sys.path.insert(0, FROZ)
import m2_first as M
rng = random.Random(int(sys.argv[2])); COUNT = int(sys.argv[3])


def lift():
    while True:
        i = rng.randrange(4); h = [rng.randint(-4, 4) for _ in range(5)]; h[4] = rng.randint(-15, 15); h[i] = h[4] + rng.randint(-4, 4)
        if any(h): return tuple(h)


def lifts(k):
    while True:
        L = sorted({lift() for _ in range(k)}, key=lambda h: (max(map(abs, h)), h))
        if len(L) == k and M.rank_exact([list(h) for h in L]) == k: return L


def kerT(rows, m):
    K = M.int_kernel([list(r) for r in rows], m); return [[K[q][i] for q in range(len(K))] for i in range(m)]


def mul(A, B): return [[sum(A[i][t] * B[t][j] for t in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def rand_c(r, bound2):
    while True:
        R = max(1, int(math.isqrt(bound2) // max(1, int(math.sqrt(r)))))
        s = rng.choice([1, 2, 3, 10, 100, R]); c = [rng.randint(-min(s, R), min(s, R)) for _ in range(r)]
        g = 0
        for z in c: g = math.gcd(g, z)
        if g == 1 and sum(z * z for z in c) <= bound2: return c


def descend(A, bound2):
    r = len(A[0]); c = rand_c(r, bound2); B = kerT([c], r); return mul(A, B)


def stats(A):
    H = max(abs(z) for rw in A for z in rw)
    reps = sorted({(l[0], l[1]) if (l[1] > 0 or (l[1] == 0 and l[0] > 0)) else (-l[0], -l[1]) for l in map(tuple, A) if any(l)},
                  key=lambda a: math.atan2(a[1], a[0]))
    lines = []
    for a in reps:
        if not lines or lines[-1][0] * a[1] - lines[-1][1] * a[0] != 0: lines.append(a)
    gap = min((abs(p[0] * q[1] - p[1] * q[0]) / (math.hypot(*p) * math.hypot(*q)) for p, q in zip(lines, lines[1:])), default=9.0)
    return H, gap


def has_S(A):
    rows = [tuple(r) for r in A]
    for perm in ((0, 1), (1, 0)):
        R = [(r[perm[0]], r[perm[1]]) for r in rows]
        R = R + [(-a, -b) for a, b in R]
        for a in R:
            x, y = a
            if y == 1 and x >= 2 ** 52 and (x + 1, 1) in R and (2 * x + 1, 2) in R: return True
    return False


out = {}
for path in ('P3', 'P2', 'P1'):
    Hmax = 0; gmin = 9.0; hitS = 0; done = 0; L2max = 0
    while done < COUNT:
        if path == 'P3':
            A = kerT(lifts(3), 5)
        elif path == 'P2':
            A3 = kerT(lifts(2), 5); L3 = max(sum(map(abs, rw)) for rw in A3); A = descend(A3, 900 * L3 * L3)
        else:
            A4 = kerT(lifts(1), 5); L4 = max(sum(map(abs, rw)) for rw in A4); A3 = descend(A4, 16875 * L4 * L4)
            L3 = max(sum(map(abs, rw)) for rw in A3); A = descend(A3, 900 * L3 * L3)
        if not all(any(rw) for rw in A) or M.rank_exact(A) != 2: continue
        H, gap = stats(A); Hmax = max(Hmax, H); gmin = min(gmin, gap); hitS += has_S(A); done += 1
    out[path] = (done, Hmax, gmin, hitS)
    print('REACH172 seed=%s %s: %d rank-2 matrices; max |entry| %d (%.1f bits); min sine gap %.3g; family S (x >= 2^52) found %d'
          % (sys.argv[2], path, done, Hmax, math.log2(Hmax), gmin, hitS), flush=True)
