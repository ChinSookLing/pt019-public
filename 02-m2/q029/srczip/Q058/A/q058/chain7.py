"""PT019-Q045 (Opus): N = 7 closure chain for dim L in {1, 2, 3} (rank r = 6 - dim L in {5, 4, 3}). TEST harness.
 step 0  dispatch (G(7) carried over to dim L = d): d independent lifts -> integer kernel (rank r, saturated) -> u = A x
 step 1  UMN-r centre theta0 = t*w (t: closed 1/6 time for the <= 5 distinct |l.w|; exhaustive search stands in for A49-T01),
         rho = min_k (||l_k.theta0|| - 1/7)/|l_k|_1  (>= 1/(42 L))
 step 2  k from B1-15 C2 (smallest k with q^{2k} > r(2k+1)(q^2-4p^2)^k; computed with logarithms here: TEST only)
 step 3  if no nonzero m in Box(k)^r with m.x = 0: LRr-CUBE witness (search t = a/d with t x mod 1 in the open cube)
 step 4  else descend along one such m (here: a shortest one found by box search) to the saturated kernel, rank r-1; repeat;
         at rank 2: UMN centre + LR2-SQ (|x|_1 > 21 L) or 4d table witness (pair denominators / scan stands in for C45)
 Integer acceptance 7*min(a u mod D, D - a u mod D) >= D at the end.     usage: chain7.py SEED COUNT_PER_RANK
"""
import sys, os, random, itertools, math
from fractions import Fraction as F
from math import gcd, floor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g7, umn, d4

def solve(A, u):
    r = len(A[0]); M = [[F(A[i][j]) for j in range(r)] + [F(u[i])] for i in range(6)]
    piv = []; row = 0
    for c in range(r):
        p = next((i for i in range(row, 6) if M[i][c] != 0), None)
        if p is None: continue
        M[row], M[p] = M[p], M[row]
        for i in range(6):
            if i != row and M[i][c] != 0:
                f = M[i][c] / M[row][c]; M[i] = [a - f * b for a, b in zip(M[i], M[row])]
        piv.append(c); row += 1
    x = [M[k][r] / M[k][c] for k, c in enumerate(piv)]
    assert all(v.denominator == 1 for v in x); x = [int(v) for v in x]
    assert [sum(A[i][j] * x[j] for j in range(r)) for i in range(6)] == list(u)
    return x

def rank_rows(R): return g7.rank([list(r) for r in R])

def umn_r(A):
    """UMN-r: integer w with all l.w != 0 and two |l.w| equal; then closed-1/6 time t; theta0 = t w"""
    r = len(A[0])
    i, j = next((i, j) for i, j in itertools.combinations(range(6), 2) if rank_rows([A[i], A[j]]) == 2)
    inP = [k for k in range(6) if rank_rows([A[i], A[j], A[k]]) == 2]
    def coords(l):   # l = a*A[i] + b*A[j]
        for c1, c2 in itertools.combinations(range(r), 2):
            D = A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1]
            if D: return (F(l[c1] * A[j][c2] - l[c2] * A[j][c1], D), F(A[i][c1] * l[c2] - A[i][c2] * l[c1], D))
    reps = []
    for k in inP:
        a, b = coords(A[k]); s = 1 if (b > 0 or (b == 0 and a > 0)) else -1
        reps.append((math.atan2(float(s * b), float(s * a)), k, s, (s * a, s * b)))
    reps.sort()
    lines = []
    for ang, k, s, ab in reps:
        if not lines or lines[-1][3][0] * ab[1] - lines[-1][3][1] * ab[0] != 0: lines.append((ang, k, s, ab))
    (_, k1, s1, _), (_, k2, s2, _) = lines[0], lines[1]
    m = [s1 * A[k1][c] + s2 * A[k2][c] for c in range(r)]
    assert all(rank_rows([m, A[k]]) == 2 for k in range(6))           # m parallel to no row
    E = g7.int_kernel([m], r)
    for coeff in itertools.product(range(-3, 4), repeat=len(E)):
        w = [sum(cq * e[c] for cq, e in zip(coeff, E)) for c in range(r)]
        if any(w) and all(sum(a * b for a, b in zip(A[k], w)) != 0 for k in range(6)): break
    v = [sum(a * b for a, b in zip(A[k], w)) for k in range(6)]
    assert abs(v[k1]) == abs(v[k2])
    c, D = umn.lrc_time(v, 6); t = F(c, D); th = [t * x for x in w]
    rho = min((d4.nrm(sum(a * b for a, b in zip(A[k], th))) - F(1, 7)) / sum(abs(a) for a in A[k]) for k in range(6))
    L = max(sum(abs(a) for a in A[k]) for k in range(6))
    assert rho >= F(1, 42 * L) and rho > 0
    return th, rho

def k_C2(r, rho):
    p, q = rho.numerator, rho.denominator; lq, lb = 2 * math.log(q), math.log(q * q - 4 * p * p)
    k = 1
    while not (k * lq > math.log(r * (2 * k + 1)) + k * lb + 1e-9): k = max(k + 1, int(k * 1.5))
    return k

def short_rel(x, k, M=None):
    """a nonzero integer m with m.x = 0 of small height: saturated kernel basis of x, then pairwise size reduction
    (Euclidean Gauss steps).  Any kernel vector of height <= k is a legitimate C3 choice."""
    E = [list(e) for e in g7.int_kernel([list(x)], len(x))]
    n2 = lambda v: sum(a * a for a in v)
    changed = True
    while changed:
        changed = False
        for i in range(len(E)):
            for j in range(len(E)):
                if i == j or not any(E[j]): continue
                q = round(F(sum(a * b for a, b in zip(E[i], E[j])), n2(E[j])))
                if q:
                    c = [a - q * b for a, b in zip(E[i], E[j])]
                    if n2(c) < n2(E[i]): E[i] = c; changed = True
    for m in E: assert any(m) and sum(a * b for a, b in zip(m, x)) == 0
    m = min(E, key=lambda v: max(map(abs, v)))
    return (max(map(abs, m)), tuple(m))

def chain(u, A, x, log):
    r = len(x)
    while r >= 3:
        th, rho = umn_r(A); k = k_C2(r, rho)
        sr = short_rel(x, k)
        log.append('rank %d: UMN-r rho=%s k(C2)~%d shortest relation found h=%s' % (r, rho, k, sr[0] if sr else None))
        if sr is None or sr[0] > k:
            raise SystemExit('LRr-CUBE branch (no short relation in the searched box) - not reached in this TEST')
        c = list(sr[1]); g = 0
        for z in c: g = gcd(g, z)
        c = [z // g for z in c]
        B = g7.int_kernel([c], r)                     # r-1 kernel vectors (saturated)
        Bm = [[B[q][i] for q in range(r - 1)] for i in range(r)]
        A = [[sum(A[row][i] * Bm[i][q] for i in range(r)) for q in range(r - 1)] for row in range(6)]
        x = solve(A, u); r -= 1
        assert all(any(rw) for rw in A)                 # rows stay nonzero (u has positive entries)
    A2 = [tuple(rw) for rw in A]
    how, a_, D_, L = __import__('threef').certify(u, A2, tuple(x))
    log.append('rank 2: %s, witness %d/%d (L=%d, |x|_1=%d, 21L=%d)' % (how, a_, D_, L, abs(x[0]) + abs(x[1]), 21 * L))
    return a_, D_

def sample(seed, per):
    rng = random.Random(seed); out = {3: 0, 4: 0, 5: 0}
    for target_dim in (3, 2, 1):
        r = 6 - target_dim; got = 0; tries = 0
        while got < per and tries < 4000:
            tries += 1
            A0 = [[rng.randint(0, 3) for _ in range(r)] for _ in range(6)]
            x0 = [rng.randint(100, 2000) for _ in range(r)]
            u = sorted(sum(a * b for a, b in zip(rw, x0)) for rw in A0)
            if u[0] <= 0 or len(set(u)) < 6 or u[-1] <= 32: continue
            g = 0
            for v in u: g = gcd(g, v)
            if g != 1 or not g7.entry(u): continue
            lv = g7.lifts(u)
            if (g7.rank(list(lv)) if lv else 0) != target_dim: continue
            if not g7.d_fails_all(u): continue
            Bl = g7.basis_rows(list(lv)); K = g7.int_kernel(Bl, 6)          # rank r saturated lattice containing u
            A = [[K[q][i] for q in range(r)] for i in range(6)]; x = solve(A, u)
            log = []
            a_, D_ = chain(u, A, x, log)
            assert d4.ok(u, a_, D_)
            got += 1; out[r] += 1
            print('u=%s dimL=%d (rank %d) | %s' % (','.join(map(str, u)), target_dim, r, ' ; '.join(log)), flush=True)
    print('CHAIN7 seed=%d: R7 inputs certified through the chain, by starting rank: %s' % (seed, out))

if __name__ == '__main__':
    sample(int(sys.argv[1]), int(sys.argv[2]))
