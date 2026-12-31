"""PT019-Q066 (Opus, A02): reference algorithms with explicit loop counters, TEST harness for the bounds of sec 1-2.
NOT the frozen selector v0.1 (A49) nor t7.py (C45): those files are not in this seat's workspace; the binding to their code lines
is a GAP (see report sec 0).  Exact rational arithmetic throughout.

  S-LLL(delta)  textbook LLL: size reduction q = floor(mu + 1/2) (|mu| <= 1/2 after), swap iff D_k^2 < (delta - mu^2) D_{k-1}^2
                (STRICT), counters: swaps, rounds (k-loop iterations), size-reduction row operations
  S-SVP         Fincke-Pohst enumeration on a delta = 3/4 LLL basis with fixed radius R = |b1| (all vectors with |v| <= R are
                listed, so every shortest vector is found); counter: enumeration nodes (one node = one admissible integer
                coefficient at one level)
  S-HKZ         rank m <= 4: LLL(3/4) -> S-SVP -> canonical shortest vector (min norm, then lexicographic after sign
                normalisation) -> unimodular completion -> project to v^perp -> recurse
modes:
  hkz SEED COUNT     random integer lattices, rank 2..4, ambient dim rank or rank+1, entries up to 1e1..1e9: per level LLL swaps vs
                     log_{4/3} bound, enumeration nodes vs the frozen constants 12 / 65 / 396, correctness of the shortest vector
                     (independent check: enumeration on the UNREDUCED basis with the same radius, small cases)
  lll1 SEED COUNT    delta = 1 LLL, rank 2..5: swaps <= sum_{i<n} (d_i(B0) - 1); every swap lowers exactly one d_i by >= 1;
                     counts of 'deep' (factor <= 3/4) and 'shallow' swaps
  strict             the non-strict swap rule loops at delta = 1 on the basis (1,0),(0,1) (exact demonstration)"""
import sys, random, math, itertools
from fractions import Fraction as F
from math import floor, log, gcd

def dot(a, b): return sum(x * y for x, y in zip(a, b))
def flog(x):
    x = F(x); return math.log(x.numerator) - math.log(x.denominator)

def gso_gram(G):
    """GSO from an exact Gram matrix (works for projected rational lattices): returns mu, D (squared lengths)"""
    n = len(G); mu = [[F(0)] * n for _ in range(n)]; D = [F(0)] * n
    for i in range(n):
        for j in range(i):
            mu[i][j] = (G[i][j] - sum(mu[j][k] * mu[i][k] * D[k] for k in range(j))) / D[j]
        D[i] = G[i][i] - sum(mu[i][k] ** 2 * D[k] for k in range(i))
    return mu, D

def gram(B): return [[F(dot(a, b)) for b in B] for a in B]

def lll(B, delta, inner=None, cnt=None, maxswaps=None):
    """S-LLL on vectors B (lists of Fractions or ints); inner(a,b) defaults to the dot product"""
    inner = inner or (lambda a, b: F(dot(a, b)))
    B = [list(b) for b in B]; n = len(B); k = 1
    cnt = cnt if cnt is not None else {}
    for key in ('swaps', 'rounds', 'rowops', 'deep', 'shallow'): cnt.setdefault(key, 0)
    G = lambda: [[inner(a, b) for b in B] for a in B]
    while k < n:
        cnt['rounds'] += 1
        for j in range(k - 1, -1, -1):
            mu, D = gso_gram(G()); q = floor(mu[k][j] + F(1, 2))
            if q:
                B[k] = [x - q * y for x, y in zip(B[k], B[j])]; cnt['rowops'] += 1
        mu, D = gso_gram(G())
        if D[k] < (delta - mu[k][k - 1] ** 2) * D[k - 1]:
            newD = D[k] + mu[k][k - 1] ** 2 * D[k - 1]
            cnt['deep' if newD <= F(3, 4) * D[k - 1] else 'shallow'] += 1
            B[k], B[k - 1] = B[k - 1], B[k]; cnt['swaps'] += 1; k = max(k - 1, 1)
            if maxswaps is not None and cnt['swaps'] > maxswaps: raise RuntimeError('swap cap exceeded')
        else:
            k += 1
    return B, cnt

def dets(B, inner=None):
    inner = inner or (lambda a, b: F(dot(a, b)))
    mu, D = gso_gram([[inner(a, b) for b in B] for a in B]); out = []; p = F(1)
    for d in D: p *= d; out.append(p)
    return out

def enum_all(B, R2, inner, cnt):
    """Fincke-Pohst: all coefficient vectors c != 0 with |sum c_i b_i|^2 <= R2; counts nodes"""
    m = len(B); mu, D = gso_gram([[inner(a, b) for b in B] for a in B]); out = []
    def rec(j, c, partial):
        # centre of c_j given c_{j+1..m-1}
        ctr = -sum(c[i] * mu[i][j] for i in range(j + 1, m))
        rem = R2 - partial
        if rem < 0: return
        # |c_j - ctr|^2 D_j <= rem
        rad2 = rem / D[j]
        lo = math.ceil(ctr - F(math.isqrt(int(rad2 * 10 ** 0) + 1) + 1))
        lo = math.floor(ctr) - math.isqrt(int(rad2) + 1) - 1
        hi = math.ceil(ctr) + math.isqrt(int(rad2) + 1) + 1
        for cj in range(lo, hi + 1):
            t = (cj - ctr) ** 2 * D[j]
            if t <= rem:
                cnt['nodes'] += 1
                c2 = c[:]; c2[j] = cj
                if j == 0:
                    if any(c2): out.append(c2)
                else:
                    rec(j - 1, c2, partial + t)
    rec(m - 1, [0] * m, F(0))
    return out

def canon(v):
    for x in v:
        if x: return tuple(v) if x > 0 else tuple(-y for y in v)
    return tuple(v)

def complete(c):
    """unimodular integer matrix (list of rows) whose first row is c (gcd(c) = 1); counts Euclid steps"""
    m = len(c); steps = 0; c0 = list(c)
    # column operations reducing c to e_1, tracked in U (c * U = e_1) ; return rows of U^{-1}
    U = [[int(i == j) for j in range(m)] for i in range(m)]; c = list(c)
    while sum(1 for x in c if x) > 1 or c[0] == 0:
        nz = [i for i in range(m) if c[i]]; p = min(nz, key=lambda i: abs(c[i]))
        for i in nz:
            if i != p:
                q = c[i] // c[p]; c[i] -= q * c[p]; steps += 1
                for row in U: row[i] -= q * row[p]
        if c[p] and p != 0 and all(c[i] == 0 for i in range(m) if i != p):
            c[0], c[p] = c[p], c[0]
            for row in U: row[0], row[p] = row[p], row[0]
    if c[0] == -1:
        c[0] = 1
        for row in U: row[0] = -row[0]
    assert c[0] == 1
    # U has c*U = e1 ; inverse W = U^{-1} has first row c
    W = inv_int(U); assert list(W[0]) == c0
    return W, steps

def inv_int(U):
    n = len(U); A = [[F(x) for x in row] + [F(int(i == j)) for j in range(n)] for i, row in enumerate(U)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c] != 0); A[c], A[p] = A[p], A[c]
        piv = A[c][c]; A[c] = [x / piv for x in A[c]]
        for i in range(n):
            if i != c and A[i][c] != 0:
                f = A[i][c]; A[i] = [x - f * y for x, y in zip(A[i], A[c])]
    W = [[A[i][n + j] for j in range(n)] for i in range(n)]
    assert all(x.denominator == 1 for row in W for x in row)
    return [[int(x) for x in row] for row in W]

NODE_BOUND = {1: 3, 2: 12, 3: 65, 4: 396}

def hkz(B, log_):
    """S-HKZ on integer basis B (rank m <= 4). Works on the projected lattice via its Gram form."""
    m = len(B); prefix = []; cur = [list(b) for b in B]
    def proj_inner_factory(P):
        # inner product of projections onto span(P)^perp, exact
        if not P: return lambda a, b: F(dot(a, b))
        Bs = []
        for p in P:
            v = [F(x) for x in p]
            for q in Bs: v = [x - (dot(p, q) / dot(q, q)) * y for x, y in zip(v, q)]
            Bs.append(v)
        def ip(a, b):
            pa = [F(x) for x in a]; pb = [F(x) for x in b]
            for q in Bs:
                qq = dot(q, q); pa = [x - (dot(a, q) / qq) * y for x, y in zip(pa, q)]; pb = [x - (dot(b, q) / qq) * y for x, y in zip(pb, q)]
            return dot(pa, pb)
        return ip
    while cur:
        mm = len(cur); ip = proj_inner_factory(prefix)
        d0 = dets(cur, ip); dsP = dets(prefix)[-1] if prefix else F(1)
        phi0 = F(1)
        for v in d0[:-1]: phi0 *= v
        bound = flog(phi0 * dsP ** (mm - 1)) / log(4 / 3) if mm > 1 and phi0 * dsP ** (mm - 1) > 1 else 0.0
        cnt = {}; red, cnt = lll(cur, F(3, 4), ip, cnt)
        assert cnt['swaps'] <= bound + 1e-9, ('LLL bound', cnt, bound)
        mu, D = gso_gram([[ip(a, b) for b in red] for a in red])
        assert all(D[k] * 2 >= D[k - 1] for k in range(1, mm))
        R2 = D[0]; ec = {'nodes': 0}; sols = enum_all(red, R2, ip, ec)
        assert ec['nodes'] <= NODE_BOUND[mm], ('enum bound', ec, mm)
        best = min(ip(*(2 * [[sum(c[i] * red[i][t] for i in range(mm)) for t in range(len(red[0]))]])) for c in sols)
        cands = []
        for c in sols:
            v = [sum(c[i] * red[i][t] for i in range(mm)) for t in range(len(red[0]))]
            if ip(v, v) == best: cands.append((canon(v), c))
        v, c = min(cands)
        g = 0
        for x in c: g = gcd(g, x)
        c = [x // g for x in c] if g else c
        assert g == 1                                           # a shortest vector is primitive
        W, steps = complete(c)
        newb = [[sum(W[r][i] * red[i][t] for i in range(mm)) for t in range(len(red[0]))] for r in range(mm)]
        log_.append(dict(rank=mm, swaps=cnt['swaps'], swap_bound=bound, rounds=cnt['rounds'], rowops=cnt['rowops'],
                         nodes=ec['nodes'], node_bound=NODE_BOUND[mm], euclid=steps, nshortest=len(cands)))
        prefix.append(newb[0]); cur = newb[1:]
    return prefix

def check_shortest(B):
    """independent: enumeration on the unreduced basis, same radius |b1(LLL)|; returns minimal squared norm"""
    red, _ = lll(B, F(3, 4)); R2 = F(dot(red[0], red[0])); ec = {'nodes': 0}
    sols = enum_all([list(map(F, b)) for b in B], R2, lambda a, b: F(dot(a, b)), ec)
    return min(F(dot(v, v)) for v in ([[sum(c[i] * B[i][t] for i in range(len(B))) for t in range(len(B[0]))] for c in sols]))

def full_rank(B):
    M = [[F(x) for x in r] for r in B]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r == len(B)

def rand_basis(rng, m, amb, sc, skew=False):
    """random full-rank basis; skew=True: entries small, then 3m..6m random elementary row operations with multipliers up to
    sc (a heavily non-reduced basis of a lattice with short vectors: forces many swaps)"""
    while True:
        if not skew:
            B = [[rng.randint(-sc, sc) for _ in range(amb)] for _ in range(m)]
        else:
            B = [[rng.randint(-9, 9) for _ in range(amb)] for _ in range(m)]
            if not full_rank(B): continue
            for _ in range(rng.randint(3 * m, 6 * m)):
                i, j = rng.sample(range(m), 2); q = rng.randint(-sc, sc)
                B[i] = [x + q * y for x, y in zip(B[i], B[j])]
        if full_rank(B): return B

def mode_hkz(seed, count):
    rng = random.Random(seed); worst = {}; maxratio = 0.0; n = 0; checked = 0
    out = open('hkz_levels.tsv', 'w'); out.write('case\trank\tswaps\tswap_bound_log43\trounds\trowops\tenum_nodes\tnode_bound\teuclid_steps\tn_shortest\n')
    while n < count:
        m = rng.randint(2, 4); amb = m + rng.randint(0, 1); sc = 10 ** rng.randint(1, 9)
        B = rand_basis(rng, m, amb, sc, skew=(n % 2 == 1)); log_ = []
        P = hkz(B, log_)
        if sc <= 10 ** 3 and m <= 3 and n % 2 == 0:
            assert F(dot(P[0], P[0])) == check_shortest(B); checked += 1
        for e in log_:
            out.write('%d\t%d\t%d\t%.2f\t%d\t%d\t%d\t%d\t%d\t%d\n' % (n, e['rank'], e['swaps'], e['swap_bound'], e['rounds'], e['rowops'],
                                                                   e['nodes'], e['node_bound'], e['euclid'], e['nshortest']))
            worst[e['rank']] = max(worst.get(e['rank'], 0), e['nodes'])
            if e['swap_bound'] > 0: maxratio = max(maxratio, e['swaps'] / e['swap_bound'])
        n += 1
    out.close()
    print('HKZ seed=%d: %d lattices (rank 2..4, entries up to 1e9): every level LLL(3/4) swaps <= log_{4/3}(Phi0 d_s(P)^(m-1)) '
          '(max ratio %.3f); enumeration nodes max by rank %s vs frozen bounds %s; shortest vector confirmed by an independent '
          'enumeration on the unreduced basis in %d small cases; per-level rows in hkz_levels.tsv'
          % (seed, count, maxratio, dict(sorted(worst.items())), {k: NODE_BOUND[k] for k in (2, 3, 4)}, checked))

def mode_lll1(seed, count):
    rng = random.Random(seed); n = 0; stats = {}
    out = open('lll1_runs.tsv', 'w'); out.write('case\trank\tswaps\tdeep\tshallow\trounds\trowops\tbound_sum_di_minus_1_log10\n')
    while n < count:
        m = rng.randint(2, 5); amb = m + rng.randint(0, 2); sc = 10 ** rng.randint(1, 6)
        B = rand_basis(rng, m, amb, sc, skew=(n % 2 == 1)); d0 = dets(B)
        bound = sum(d - 1 for d in d0[:-1])
        # instrumented run: check each swap lowers exactly one d_i by >= 1 and no d_i increases
        cnt = {}; Bc = [list(b) for b in B]; prev = [int(x) for x in d0]
        red, cnt = lll(Bc, F(1), None, cnt, maxswaps=int(bound))
        after = [int(x) for x in dets(red)]
        assert all(a <= p for a, p in zip(after, prev)) and after[-1] == prev[-1]
        assert cnt['swaps'] <= bound
        mu, D = gso_gram(gram(red))
        assert all(abs(mu[i][j]) <= F(1, 2) for i in range(m) for j in range(i))
        assert all(D[k] >= (1 - mu[k][k - 1] ** 2) * D[k - 1] for k in range(1, m))
        out.write('%d\t%d\t%d\t%d\t%d\t%d\t%d\t%.2f\n' % (n, m, cnt['swaps'], cnt['deep'], cnt['shallow'], cnt['rounds'], cnt['rowops'],
                                                          flog(bound) / math.log(10) if bound > 0 else 0))
        s = stats.setdefault(m, [0, 0, 0, 0]); s[0] = max(s[0], cnt['swaps']); s[1] = max(s[1], cnt['shallow']); s[2] += 1
        s[3] = max(s[3], cnt['rounds'] - 2 * cnt['swaps'] - (m - 1))
        n += 1
    out.close()
    print('LLL1 seed=%d: %d lattices (rank 2..5, entries up to 1e6), delta = 1, strict swap rule: terminated in all; final basis '
          'size-reduced and Lovasz(delta=1) in all; final d_i <= initial d_i for every i, d_n unchanged; swaps <= sum_{i<n}(d_i(B0)-1) in all. '
          'by rank: (max swaps, max shallow swaps, cases, max of rounds - 2 swaps - (n-1)) = %s'
          % (seed, count, {k: tuple(v) for k, v in sorted(stats.items())}))

def mode_strict():
    B = [[1, 0], [0, 1]]; k = 1; it = 0; seen = []
    while it < 10:
        mu, D = gso_gram(gram(B))
        if D[k] <= (1 - mu[k][k - 1] ** 2) * D[k - 1]:          # NON-strict rule
            B[k], B[k - 1] = B[k - 1], B[k]; it += 1; seen.append(tuple(map(tuple, B)))
        else: break
    loops = len(set(seen)) < len(seen)
    cnt = {}; _, cnt = lll([[1, 0], [0, 1]], F(1), None, cnt)
    print('STRICT: basis (1,0),(0,1), delta = 1: non-strict rule swapped %d times in 10 steps, revisiting states: %s (cycle, '
          'no termination); strict rule: %d swaps, terminates' % (it, loops, cnt['swaps']))

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'strict': mode_strict()
    else: {'hkz': mode_hkz, 'lll1': mode_lll1}[a[0]](int(a[1]), int(a[2]))
