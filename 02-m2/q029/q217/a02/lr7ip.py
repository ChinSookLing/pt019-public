"""PT019-Q214-A02 (Opus): LR7-IP -- input-driven exact solver for the closed 1/n-safe time (n = 7), replacing the family table.
Problem: given nonzero integer speeds u_1..u_6, find theta with ||u_i theta|| >= 1/n for all i (closed), i.e. integers k_i with
n k_i + 1 <= n u_i theta <= n k_i + n - 1.  Output: the canonical certificate a/D = max_i (n k_i + 1)/(n u_i) (largest left endpoint
of the component of the safe set that contains the found theta), checked by the closed integer acceptance
n * min(a u_i mod D, D - a u_i mod D) >= D.

METHOD (fixed-dimension integer programming, Lenstra type; pure int / Fraction; no float anywhere in a decision)
  0. |u|, g = gcd, w = |u| / g (primitive).  Left-endpoint lemma: a nonempty closed safe set has a left endpoint of the form
     (n k + 1)/(n w_m); so a safe phi exists iff for some m there is j in Z with  z := (j w_i mod n w_m)_i  in the box
     [w_m, (n-1) w_m]^6.  For each m (in increasing w_m): lattice  Lambda_m = { z = j w - N q } (N = n w_m), index N^5 in Z^6,
     with the homomorphism J: Lambda_m -> Z_N (w primitive), basis by a modular echelon form (entries < N).
  1. search(affine lattice v0 + Z-span(B), box): d = rank.  Polytope P = {c in R^d : lo <= v0 + B^T c <= hi} (12 half-spaces).
     a. exact vertex enumeration (d coordinates tight, 2^d sign patterns; Cramer);  empty -> None.
     b. if the vertices span an affine subspace of dimension e < d: integer points of that subspace (column Hermite form);
        recurse in dimension e (no branching).
     c. rounding: a simplex S of d+1 vertices with every vertex's barycentric coordinates in [-2, 2] (swap rule: replace s_i by
        v whenever |lambda_i(v)| > 2, |det| at least doubles each swap); so S <= P <= {|lambda_i| <= 2} (Lemma RD).
     d. exact LLL (delta = 3/4) of Z^d in the metric of the frame y = E^{-1}(c - s_0) (S becomes conv(0, e_1..e_d)).
     e. Babai nearest plane to the centroid; the lattice point is tested exactly (any hit is returned).  If
        sum |b_k*|^2 <= 4 r^2, r^2 = 1/((d+1)^2 d) (ball at the centroid inside S), the Babai point lies in S (Lemma BA).
     f. otherwise branch on phi = last coordinate in the reduced basis: every integer t in [min_P phi, max_P phi] (exact over
        the vertices), nearest to phi(centroid) first; each branch is an affine lattice of rank d - 1, LLL-normalised in the
        z metric (basis and offset) before the recursion.  Number of branches <= 2 d^1.5 (d+1) 2^((d-1)/2) + 1 (Lemma BR).
  Completeness: steps b and f partition the lattice points of P; e only short-cuts a success.  Depth <= 6.
usage (library): solve(u) -> dict(status='OK', a=, D=, m=, j=, theta=, stats=) | dict(status='NONE', stats=)"""
from fractions import Fraction as F
from math import gcd, floor, ceil
from itertools import combinations, product

class Stats:
    def __init__(s): s.nodes = [0] * 8; s.branches = [0] * 8; s.maxbr = [0] * 8; s.babai = 0; s.hull = 0; s.swaps = 0
    def __repr__(s): return 'nodes=%s maxbr=%s babai_hits=%d hull_steps=%d swaps=%d' % (s.nodes[1:7], s.maxbr[1:7], s.babai, s.hull, s.swaps)
WID = [0]
def W(v):
    if isinstance(v, F): b = max(abs(v.numerator).bit_length(), v.denominator.bit_length())
    else: b = abs(v).bit_length()
    if b > WID[0]: WID[0] = b
    return v

def egcd(a, b):
    x0, y0, x1, y1 = 1, 0, 0, 1
    while b:
        q, r = divmod(a, b); a, b = b, r; x0, x1 = x1, x0 - q * x1; y0, y1 = y1, y0 - q * y1
    return a, x0, y0                                       # a = gcd >= 0 when inputs >= 0

# ---------------- exact linear algebra (Fractions, d <= 6)
def solve_lin(Mx, rhs):
    n = len(Mx); A = [[F(v) for v in r] + [F(b)] for r, b in zip(Mx, rhs)]
    for c in range(n):
        p = next((i for i in range(c, n) if A[i][c] != 0), None)
        if p is None: return None
        A[c], A[p] = A[p], A[c]
        for i in range(n):
            if i != c and A[i][c] != 0:
                f = A[i][c] / A[c][c]; A[i] = [a - f * b for a, b in zip(A[i], A[c])]
    return [A[i][n] / A[i][i] for i in range(n)]

def inverse(Mx):
    n = len(Mx); A = [[F(v) for v in r] + [F(int(i == j)) for j in range(n)] for i, r in enumerate(Mx)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c] != 0); A[c], A[p] = A[p], A[c]
        pv = A[c][c]; A[c] = [a / pv for a in A[c]]
        for i in range(n):
            if i != c and A[i][c] != 0:
                f = A[i][c]; A[i] = [a - f * b for a, b in zip(A[i], A[c])]
    return [r[n:] for r in A]

def rank_of(rows):
    A = [[F(v) for v in r] for r in rows]; rk = 0; ncol = len(A[0]) if A else 0
    for c in range(ncol):
        p = next((i for i in range(rk, len(A)) if A[i][c] != 0), None)
        if p is None: continue
        A[rk], A[p] = A[p], A[rk]
        for i in range(len(A)):
            if i != rk and A[i][c] != 0:
                f = A[i][c] / A[rk][c]; A[i] = [a - f * b for a, b in zip(A[i], A[rk])]
        rk += 1
    return rk

def nullspace(rows, n):
    """rational basis of {x in Q^n : r.x = 0 for all r in rows}"""
    A = [[F(v) for v in r] for r in rows]; piv = []; rk = 0
    for c in range(n):
        p = next((i for i in range(rk, len(A)) if A[i][c] != 0), None)
        if p is None: continue
        A[rk], A[p] = A[p], A[rk]; pv = A[rk][c]; A[rk] = [a / pv for a in A[rk]]
        for i in range(len(A)):
            if i != rk and A[i][c] != 0:
                f = A[i][c]; A[i] = [a - f * b for a, b in zip(A[i], A[rk])]
        piv.append(c); rk += 1
    free = [c for c in range(n) if c not in piv]; out = []
    for fc in free:
        x = [F(0)] * n; x[fc] = F(1)
        for i, pc in enumerate(piv): x[pc] = -A[i][fc]
        out.append(x)
    return out

# ---------------- LLL (delta = 3/4) of the integer lattice Z^d (columns of U) in the metric G; exact
def lll(G):
    d = len(G); U = [[int(i == j) for j in range(d)] for i in range(d)]          # U[i] = i-th basis vector (row form)
    ip = lambda a, b: sum(a[i] * sum(G[i][j] * b[j] for j in range(d)) for i in range(d))
    def gso():
        Bs = []; mu = [[F(0)] * d for _ in range(d)]; nn = []
        for i in range(d):
            v = [F(x) for x in U[i]]
            for j in range(i):
                mu[i][j] = W(ip(U[i], Bs[j]) / nn[j]); v = [a - mu[i][j] * b for a, b in zip(v, Bs[j])]
            Bs.append(v); nn.append(W(ip(v, v)))
        return Bs, mu, nn
    k = 1; swaps = 0
    Bs, mu, nn = gso()
    while k < d:
        for j in range(k - 1, -1, -1):
            q = round(mu[k][j])
            if q:
                U[k] = [a - q * b for a, b in zip(U[k], U[j])]; Bs, mu, nn = gso()
        if nn[k] >= (F(3, 4) - mu[k][k - 1] ** 2) * nn[k - 1]: k += 1
        else:
            U[k], U[k - 1] = U[k - 1], U[k]; swaps += 1; Bs, mu, nn = gso(); k = max(k - 1, 1)
    for row in U:
        for v in row: W(v)
    return U, Bs, nn, swaps

def zlll(B, Jb, v0, j0, N, center):
    """normalise an affine lattice in the z metric: LLL-reduce the basis rows B (integer, Z^6), then move the offset by the
    nearest-plane rounding toward the box centre.  Same affine lattice; returns (B', Jb', v0', j0')."""
    d = len(B)
    if d == 0: return B, Jb, v0, j0
    G = [[sum(a * b for a, b in zip(B[i], B[k])) for k in range(d)] for i in range(d)]
    U, Bs, nn, _ = lll(G)
    B2 = [[sum(U[q][l] * B[l][i] for l in range(d)) for i in range(6)] for q in range(d)]
    J2 = [sum(U[q][l] * Jb[l] for l in range(d)) % N for q in range(d)]
    Bz = [[F(x) for x in b] for b in B2]                       # Gram-Schmidt in plain z coordinates
    Bsz = []
    for i in range(d):
        v = list(Bz[i])
        for j in range(i):
            m = sum(a * b for a, b in zip(Bz[i], Bsz[j])) / sum(b * b for b in Bsz[j]); v = [a - m * b for a, b in zip(v, Bsz[j])]
        Bsz.append(v)
    y = [F(c) - x for c, x in zip(center, v0)]; coeff = [0] * d
    for k in range(d - 1, -1, -1):
        t = round(sum(a * b for a, b in zip(y, Bsz[k])) / sum(b * b for b in Bsz[k])); coeff[k] = t
        y = [a - t * b for a, b in zip(y, B2[k])]
    v1 = [v0[i] + sum(coeff[k] * B2[k][i] for k in range(d)) for i in range(6)]
    j1 = (j0 + sum(coeff[k] * J2[k] for k in range(d))) % N
    for r in B2:
        for v in r: W(v)
    for v in v1: W(v)
    return B2, J2, v1, j1

# ---------------- the lattice Lambda_m with its J-values
def lambda_basis(w, m, n):
    N = n * w[m]; R = [x % N for x in w]; Rj = 1; B = []; Jb = []
    for c in range(6):
        g, s, t = egcd(R[c], N)                                     # g = s R[c] + t N
        P = [(s * R[k]) % N if k > c else 0 for k in range(6)]; P[c] = g; Pj = (s * Rj) % N
        R2 = [((N // g) * R[k]) % N if k > c else 0 for k in range(6)]; R2j = ((N // g) * Rj) % N
        B.append(P); Jb.append(Pj); R, Rj = R2, R2j
    assert all(x == 0 for x in R) and Rj % N == 0
    prod = 1
    for c in range(6): prod *= B[c][c]
    assert prod == N ** 5                                            # index of Lambda_m in Z^6 (w primitive)
    return B, Jb, N

# ---------------- integer points of an affine subspace {c : A c = b} (A integer rows), via column Hermite form
def int_affine(A, b, d):
    r = len(A); M = [list(row) for row in A]; V = [[int(i == j) for j in range(d)] for i in range(d)]
    def colop(j1, j2, a, bb, c, dd):                                 # (col j1, col j2) <- (a col j1 + bb col j2, c col j1 + dd col j2)
        for row in M:
            x, y = row[j1], row[j2]; row[j1], row[j2] = a * x + bb * y, c * x + dd * y
        for row in V:
            x, y = row[j1], row[j2]; row[j1], row[j2] = a * x + bb * y, c * x + dd * y
    for i in range(r):
        for j in range(i + 1, d):
            if M[i][j] == 0: continue
            x, y = M[i][i], M[i][j]; g, s, t = egcd(abs(x), abs(y)); s *= (1 if x >= 0 else -1); t *= (1 if y >= 0 else -1)
            colop(i, j, s, t, -y // g, x // g)                          # det = (s x + t y)/g = 1
        if M[i][i] == 0: return None                                    # rows dependent: never (rows independent)
    y1 = []
    for i in range(r):                                                  # lower-triangular solve H y1 = b
        rest = b[i] - sum(M[i][k] * y1[k] for k in range(i))
        if rest % M[i][i] != 0: return None
        y1.append(rest // M[i][i])
    c0 = [sum(V[k][q] * y1[q] for q in range(r)) for k in range(d)]
    basis = [[V[k][q] for k in range(d)] for q in range(r, d)]
    return c0, basis

# ---------------- the recursive search
def search(v0, j0, B, Jb, lo, hi, N, st, depth=1):
    d = len(B)
    st.nodes[depth] += 1
    if d == 0:
        return (j0, v0) if all(lo <= x <= hi for x in v0) else None
    rows = [[B[l][i] for l in range(d)] for i in range(6)]
    lov = [lo - v0[i] for i in range(6)]; hiv = [hi - v0[i] for i in range(6)]
    inP = lambda c: all(lov[i] <= sum(rows[i][l] * c[l] for l in range(d)) <= hiv[i] for i in range(6))
    if d == 1:
        L = []; R = []
        for i in range(6):
            a = rows[i][0]
            if a > 0: L.append(F(lov[i], a)); R.append(F(hiv[i], a))
            elif a < 0: L.append(F(hiv[i], a)); R.append(F(lov[i], a))
            elif not (lov[i] <= 0 <= hiv[i]): return None
        c = ceil(max(L)) if L else 0
        if R and c > floor(min(R)): return None
        z = [v0[i] + c * B[0][i] for i in range(6)]
        assert all(lo <= x <= hi for x in z)
        return ((j0 + c * Jb[0]) % N, z)
    # a. vertices
    verts = set()
    for S in combinations(range(6), d):
        Ms = [rows[i] for i in S]
        if rank_of(Ms) < d: continue
        Minv = inverse(Ms)
        for sg in product((0, 1), repeat=d):
            rhs = [hiv[i] if s else lov[i] for i, s in zip(S, sg)]
            c = tuple(W(sum(Minv[a][b] * rhs[b] for b in range(d))) for a in range(d))
            if inP(c): verts.add(c)
    if not verts: return None
    V = sorted(verts)
    # b. affine hull
    dirs = [[a - b for a, b in zip(v, V[0])] for v in V[1:]]
    e = rank_of(dirs) if dirs else 0
    if e < d:
        st.hull += 1
        ns = nullspace(dirs, d) if dirs else [[F(int(i == j)) for j in range(d)] for i in range(d)]
        A = []
        for vec in ns:
            den = 1
            for x in vec: den = den * x.denominator // gcd(den, x.denominator)
            row = [int(x * den) for x in vec]; gg = 0
            for x in row: gg = gcd(gg, x)
            A.append([x // gg for x in row])
        bvals = [sum(F(a) * x for a, x in zip(row, V[0])) for row in A]
        if any(bv.denominator != 1 for bv in bvals): return None
        res = int_affine(A, [int(bv) for bv in bvals], d)
        if res is None: return None
        c0, basis = res
        v1 = [v0[i] + sum(c0[l] * B[l][i] for l in range(d)) for i in range(6)]
        j1 = (j0 + sum(c0[l] * Jb[l] for l in range(d))) % N
        B1 = [[sum(bv[l] * B[l][i] for l in range(d)) for i in range(6)] for bv in basis]
        J1 = [sum(bv[l] * Jb[l] for l in range(d)) % N for bv in basis]
        B1, J1, v1, j1 = zlll(B1, J1, v1, j1, N, [F(lo + hi, 2)] * 6)
        return search(v1, j1, B1, J1, lo, hi, N, st, depth + 1)
    # c. rounding simplex
    Ssel = [V[0]]
    for _ in range(d):                                                  # greedy: farthest from the current affine hull
        base = [[a - b for a, b in zip(s, Ssel[0])] for s in Ssel[1:]]
        ortho = []
        for bv in base:
            v = list(bv)
            for o in ortho:
                m = sum(a * b for a, b in zip(v, o)) / sum(b * b for b in o); v = [a - m * b for a, b in zip(v, o)]
            ortho.append(v)
        best = None
        for cand in V:
            v = [a - b for a, b in zip(cand, Ssel[0])]
            for o in ortho:
                m = sum(a * b for a, b in zip(v, o)) / sum(b * b for b in o); v = [a - m * b for a, b in zip(v, o)]
            q = sum(a * a for a in v)
            if best is None or q > best[0]: best = (q, cand)
        Ssel.append(best[1])
    while True:
        Hm = [[F(1)] + list(s) for s in Ssel]; Hinv = inverse(Hm); swapped = False
        for v in V:
            hv = [F(1)] + list(v)
            lam = [sum(hv[a] * Hinv[a][i] for a in range(d + 1)) for i in range(d + 1)]
            i = max(range(d + 1), key=lambda q: abs(lam[q]))
            if abs(lam[i]) > 2:
                Ssel[i] = v; st.swaps += 1; swapped = True; break
        if not swapped: break
    # d. LLL in the simplex frame
    E = [[Ssel[k + 1][a] - Ssel[0][a] for k in range(d)] for a in range(d)]        # columns s_k - s_0
    Ei = inverse(E)
    G = [[W(sum(Ei[q][a] * Ei[q][b] for q in range(d))) for b in range(d)] for a in range(d)]
    U, Bs, nn, sw = lll(G)
    cen = [sum(s[a] for s in Ssel) / (d + 1) for a in range(d)]
    # e. Babai nearest plane to the centroid
    ipG = lambda x, y: sum(x[i] * sum(G[i][j] * y[j] for j in range(d)) for i in range(d))
    y = list(cen); coeff = [0] * d
    for k in range(d - 1, -1, -1):
        t = round(ipG(y, Bs[k]) / nn[k]); coeff[k] = t; y = [a - t * b for a, b in zip(y, U[k])]
    cb = [sum(coeff[k] * U[k][a] for k in range(d)) for a in range(d)]
    guaranteed = sum(nn) <= F(4, (d + 1) ** 2 * d)
    if inP(cb):
        st.babai += 1
        z = [v0[i] + sum(cb[l] * B[l][i] for l in range(d)) for i in range(6)]
        return ((j0 + sum(cb[l] * Jb[l] for l in range(d))) % N, z)
    assert not guaranteed, 'Lemma BA violated'
    # f. branch on the last reduced coordinate
    Ui = inverse([[F(U[k][a]) for k in range(d)] for a in range(d)])               # columns of U^T are the basis vectors
    phi = [int(x) for x in Ui[d - 1]]                                              # phi(c) = kappa_{d-1}
    vals = [sum(p * x for p, x in zip(phi, v)) for v in V]
    t0 = sum(p * x for p, x in zip(phi, cen)); tmin, tmax = ceil(min(vals)), floor(max(vals))
    ts = sorted(range(tmin, tmax + 1), key=lambda t: (abs(t - t0), t))
    st.maxbr[depth] = max(st.maxbr[depth], len(ts)); st.branches[depth] += len(ts)
    last = U[d - 1]                                                                 # c = sum kappa_k U[k]
    Bsub = [[sum(U[q][l] * B[l][i] for l in range(d)) for i in range(6)] for q in range(d - 1)]
    Jsub = [sum(U[q][l] * Jb[l] for l in range(d)) % N for q in range(d - 1)]
    for t in ts:
        v1 = [v0[i] + t * sum(last[l] * B[l][i] for l in range(d)) for i in range(6)]
        j1 = (j0 + t * sum(last[l] * Jb[l] for l in range(d))) % N
        B1, J1, v1, j1 = zlll([r[:] for r in Bsub], Jsub[:], v1, j1, N, [F(lo + hi, 2)] * 6)
        r = search(v1, j1, B1, J1, lo, hi, N, st, depth + 1)
        if r is not None: return r
    return None

def accept(u, a, D, n=7): return 0 < a < D and all(n * min(a * v % D, D - a * v % D) >= D for v in u)

def solve(u, n=7, order=None):
    us = [abs(v) for v in u]; assert len(us) == 6 and all(us), 'six nonzero speeds'
    g = 0
    for v in us: g = gcd(g, v)
    w = [v // g for v in us]; st = Stats(); WID[0] = 0
    ms = order if order is not None else sorted(range(6), key=lambda m: (w[m], m))
    tried = []
    for m in ms:
        B, Jb, N = lambda_basis(w, m, n)
        lo, hi = w[m], (n - 1) * w[m]
        B, Jb, v0, j0 = zlll(B, Jb, [0] * 6, 0, N, [F(lo + hi, 2)] * 6)
        r = search(v0, j0, B, Jb, lo, hi, N, st)
        tried.append(m)
        if r is None: continue
        j, z = r
        assert all(lo <= x <= hi for x in z) and all((j * w[i] - z[i]) % N == 0 for i in range(6))
        phi = F(j % N, N); theta = phi / g                                   # ||u_i theta|| = ||w_i phi|| >= 1/n
        ks = [floor(v * theta) for v in us]
        left = max(F(n * k + 1, n * v) for k, v in zip(ks, us))
        a, D = left.numerator, left.denominator
        assert accept(us, a, D, n), 'certificate rejected'
        return dict(status='OK', a=a, D=D, m=m, j=j % N, theta=theta, tried=tried, stats=st, width=WID[0])
    return dict(status='NONE', tried=tried, stats=st, width=WID[0])
