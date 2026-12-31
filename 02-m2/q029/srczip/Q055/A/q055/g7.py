"""PT019-Q040 (Opus, A02): Lemma G(7) -- dispatch of the N = 7 rank-2 residual (dim L = 4).  Exact integer arithmetic.
Frozen: tfn_sr.py v1.1 (548ef333...) for E_7 (fold / has_relation, H = k_sharp(7) = 4) and r_7 = r_bound(7).
  V_i (i = 1..5) = { h in Z^6 \\ 0 : |h_l| <= 4 (l != i, 6), |h_i - h_6| <= 4, |h_6| <= 19 }
  L(u)  = span of the L1 lifts of y in Box(4)^5 \\ 0 with sum_{l<6} y_l u_l = 0 mod (u_i + u_6), i = 1..5
  (d)   = mu_ij > r_7^4, mu_ij over y in Box(4)^5 on the N-2 = 5 original coordinates l != j (B1-7 v1.1 sec 4.2)
  key   = primitive Pluecker vector of L cap Z^6 (15 4x4 minors / gcd, first nonzero > 0)
  basis = row HNF of the saturated rank-2 lattice Lambda = L^perp cap Z^6; A = its transpose (6 x 2)
modes:  dispatch u1,...,u6 | lcheck u... (lifts == V cap u^perp) | sample SEED COUNT (reachable inputs, dispatch + checks)
"""
import sys, os, hashlib, itertools, random
from fractions import Fraction as F
from math import comb, gcd
HERE = os.path.dirname(os.path.abspath(__file__))
assert hashlib.sha256(open(os.path.join(HERE, 'src', 'tfn_sr.py'), 'rb').read()).hexdigest() == \
    '548ef3334b0fe64b7155723203fa24c74f096ae9375a5e82f10b8471af2997e2'
sys.path.insert(0, os.path.join(HERE, 'src'))
import tfn_sr as SR

N, n = 7, 6
K = SR.k_sharp(N); H = K
assert K == 4
R7 = SR.r_bound(N)
HN, HI = H * (n - 1) - 1, n * H - 1        # 19, 23
CI = {s: (-1) ** (s % 2) * comb(2 * K, K + s) for s in range(-K, K + 1)}   # c_s * 4^K (integers)
THR = R7 ** K * (4 ** K) ** (n - 1)          # r^k scaled by (4^K)^(N-2)
BOX = [y for y in itertools.product(range(-H, H + 1), repeat=n - 1)]
BOXNZ = [y for y in BOX if any(y)]

def in_V(h):
    if not any(h) or abs(h[5]) > HN: return False
    return any(abs(h[i] - h[5]) <= H and all(abs(h[l]) <= H for l in range(5) if l != i) for i in range(5))

def entry(u):
    for i in range(n):
        for j in range(i + 1, n):
            d, rows = SR.fold(u, i, j)
            if not SR.has_relation(rows, d, H): return False
    return True

def d_fails_all(u):
    for i in range(n):
        for j in range(i + 1, n):
            d = u[i] + u[j]; rows = [u[l] for l in range(n) if l != j]
            mu = 0
            for y in BOX:
                if sum(a * b for a, b in zip(y, rows)) % d == 0:
                    p = 1
                    for s in y: p *= CI[s]
                    mu += p
            if mu > THR: return False
    return True

def lifts(u):
    out = set()
    for i in range(n - 1):
        d = u[i] + u[n - 1]
        for y in BOXNZ:
            S = sum(a * b for a, b in zip(y, u[:-1]))
            if S % d == 0:
                q = S // d; h = list(y) + [-q]; h[i] -= q
                assert sum(a * b for a, b in zip(h, u)) == 0 and in_V(h)
                out.add(tuple(h))
    return out

def rank(vecs):
    M = [[F(x) for x in v] for v in vecs]; r = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r

def basis_rows(vecs):
    B = []
    for v in sorted(vecs, key=lambda h: (max(map(abs, h)), h)):
        if rank(B + [v]) > len(B): B.append(v)
    return B

def int_kernel(rows, m):
    A = [list(r) for r in rows]; U = [[int(i == j) for j in range(m)] for i in range(m)]; pc = 0
    for r in range(len(A)):
        if pc >= m: break
        while True:
            nz = [c for c in range(pc, m) if A[r][c] != 0]
            if not nz: break
            c0 = min(nz, key=lambda c: abs(A[r][c]))
            for M_ in (A, U):
                for row in M_: row[pc], row[c0] = row[c0], row[pc]
            done = True
            for c in range(pc + 1, m):
                if A[r][c]:
                    q = A[r][c] // A[r][pc]
                    for M_ in (A, U):
                        for row in M_: row[c] -= q * row[pc]
                    if A[r][c]: done = False
            if done: break
        if any(A[r][c] for c in range(pc, m)): pc += 1
    ker = [[U[i][c] for i in range(m)] for c in range(pc, m)]
    for z in ker:
        for r_ in rows: assert sum(a * b for a, b in zip(r_, z)) == 0
    return ker

def hnf2(rows):
    A = [list(r) for r in rows]; m = len(A[0]); r = 0
    for c in range(m):
        if r == 2: break
        while True:
            nz = [i for i in range(r, 2) if A[i][c] != 0]
            if not nz: break
            p = min(nz, key=lambda i: abs(A[i][c])); A[r], A[p] = A[p], A[r]; done = True
            for i in range(r + 1, 2):
                q = A[i][c] // A[r][c]; A[i] = [a - q * b for a, b in zip(A[i], A[r])]
                if A[i][c]: done = False
            if done: break
        if any(A[i][c] for i in range(r, 2)):
            if A[r][c] < 0: A[r] = [-a for a in A[r]]
            for i in range(r):
                q = A[i][c] // A[r][c]; A[i] = [a - q * b for a, b in zip(A[i], A[r])]
            r += 1
    return tuple(tuple(x) for x in A)

def det(M):
    M = [[F(x) for x in r] for r in M]; k = len(M); d = F(1)
    for c in range(k):
        p = next((i for i in range(c, k) if M[i][c] != 0), None)
        if p is None: return 0
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, k):
            f = M[i][c] / M[c][c]; M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return int(d)

def signnorm(v):
    for x in v:
        if x: return tuple(v) if x > 0 else tuple(-y for y in v)

def key_L(gens):
    P = [det([[g[c] for c in cols] for g in gens]) for cols in itertools.combinations(range(6), 4)]
    g = 0
    for x in P: g = gcd(g, x)
    return signnorm([x // g for x in P])

def key_Lambda(Hb):
    P = [Hb[0][a] * Hb[1][b] - Hb[0][b] * Hb[1][a] for a, b in itertools.combinations(range(6), 2)]
    g = 0
    for x in P: g = gcd(g, x)
    return signnorm([x // g for x in P])

def perm_sign(seq):
    s = 1; seq = list(seq)
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]: s = -s
    return s

def hodge_ok(kL, kLam):
    """L = Lambda^perp (both saturated): p_L(I) = c * sgn(I, I^c) * p_Lambda(I^c) with one global c in {+1, -1}"""
    I4 = list(itertools.combinations(range(6), 4)); I2 = list(itertools.combinations(range(6), 2))
    dual = []
    for I in I4:
        J = tuple(c for c in range(6) if c not in I)
        dual.append(perm_sign(list(I) + list(J)) * kLam[I2.index(J)])
    return tuple(dual) == kL or tuple(-x for x in dual) == kL

def dispatch(u):
    u = sorted(u); lv = lifts(u)
    if not lv or rank(list(lv)) != 4: return None
    B = basis_rows(list(lv)); ker = int_kernel(B, 6); assert len(ker) == 2
    Hb = hnf2(ker); A = [(Hb[0][l], Hb[1][l]) for l in range(6)]
    g = 0
    for i, j in itertools.combinations(range(6), 2): g = gcd(g, A[i][0] * A[j][1] - A[i][1] * A[j][0])
    assert g == 1                                   # saturated
    for i, j in itertools.combinations(range(6), 2):
        D = A[i][0] * A[j][1] - A[i][1] * A[j][0]
        if D:
            s = F(u[i] * A[j][1] - u[j] * A[i][1], D); p = F(A[i][0] * u[j] - A[j][0] * u[i], D); break
    assert s.denominator == 1 and p.denominator == 1; x = (int(s), int(p))
    assert [a * x[0] + b * x[1] for a, b in A] == u
    k1, k2 = key_L(B), key_Lambda(Hb)
    lam = next(m for m in range(1, 24) if rank([h for h in lv if max(map(abs, h)) <= m] or [[0] * 6]) == 4)
    return dict(key=k1, keyLambda=k2, Hb=Hb, A=A, x=x, gens=B, lam=lam, nlifts=len(lv))

def V_perp(u):
    out = set()
    for i in range(5):
        oth = [l for l in range(5) if l != i]
        for h6 in range(-HN, HN + 1):
            for e in range(-H, H + 1):
                for t in itertools.product(range(-H, H + 1), repeat=4):
                    h = [0] * 6; h[5] = h6; h[i] = h6 + e
                    for l, v in zip(oth, t): h[l] = v
                    if any(h) and sum(a * b for a, b in zip(h, u)) == 0: out.add(tuple(h))
    return out

def sample(seed, count):
    rng = random.Random(seed); got = 0; tried = 0; lamh = {}; keys = set()
    while got < count:
        P = [rng.randint(-3, 3) for _ in range(6)]; Q = [rng.randint(-3, 3) for _ in range(6)]
        x, y = rng.randint(30, 300), rng.randint(30, 300)
        if gcd(x, y) != 1: continue
        u = sorted(p * x + q * y for p, q in zip(P, Q))
        if u[0] <= 0 or len(set(u)) < 6 or u[-1] <= 32: continue
        g = 0
        for v in u: g = gcd(g, v)
        if g != 1: continue
        tried += 1
        if not entry(u): continue
        lv = lifts(u)
        if rank(list(lv)) != 4: continue
        if not d_fails_all(u): continue
        d = dispatch(u); got += 1
        # invariance: a different independent quadruple gives the same key and lattice
        alt = basis_rows(sorted(lv, key=lambda h: (-max(map(abs, h)), h)))
        assert key_L(alt) == d['key']
        assert hnf2(int_kernel(alt, 6)) == d['Hb']
        assert hodge_ok(d['key'], d['keyLambda'])
        lamh[d['lam']] = lamh.get(d['lam'], 0) + 1; keys.add(d['key'])
        print('u=%s lambda=%d x=%s HNF=%s key=%s' % (','.join(map(str, u)), d['lam'], d['x'], d['Hb'], d['key']), flush=True)
    print('SAMPLE seed=%d tried=%d reachable(E7, all 15 (d) fail, dim L = 4, u6 > 32)=%d distinct keys=%d lambda=%s; '
          'key(L) and key(Lambda) Hodge-dual: all; alternative quadruple gives identical key and HNF: all' % (
              seed, tried, got, len(keys), dict(sorted(lamh.items()))))

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'dispatch':
        print(dispatch(list(map(int, a[1].split(',')))))
    elif a[0] == 'lcheck':
        for s in a[1:]:
            u = sorted(map(int, s.split(','))); lv = lifts(u); vp = V_perp(u)
            print('u=%s lifts=%d |V cap u^perp|=%d equal=%s rank=%d' % (s, len(lv), len(vp), lv == vp, rank(list(vp)) if vp else 0), flush=True)
    elif a[0] == 'sample':
        sample(int(a[1]), int(a[2]))
