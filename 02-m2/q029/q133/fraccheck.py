"""PT019-Q133 (Opus, A02): instrumented copies of the frozen Lagrange (zrd4 L61), Gram-Schmidt / LLL (zrd4 L25 / L41) and
ZR coset readout (chain6 L162), with the Fraction size checks of PT019-Q133-A02 sec. 2-4.  Each copy is the frozen body plus
recording; every call also runs the frozen function and the caller asserts equal output."""
from fractions import Fraction as F
from math import floor, log, gcd, lcm
import itertools


def bl(v):
    return abs(v).bit_length()


def fbits(st, key, v):
    """record numerator / denominator bit lengths of a Fraction (or int) under key"""
    if isinstance(v, int):
        n, d = bl(v), 1
    else:
        n, d = bl(v.numerator), bl(v.denominator)
    cur = st.setdefault(key, [0, 0])
    cur[0] = max(cur[0], n); cur[1] = max(cur[1], d)


def dot(a, b):
    return sum(p * q for p, q in zip(a, b))


def n2(v):
    return sum(c * c for c in v)


# ------------------------------------------------------------------ Lagrange (sec 2)
def lagrange_inst(b1, b2, st):
    b1, b2 = list(b1), list(b2)
    if n2(b1) > n2(b2): b1, b2 = b2, b1
    N0 = max(n2(b1), n2(b2)); S0 = min(n2(b1), n2(b2)); rounds = 0; ops = 0
    while True:
        rounds += 1
        mu = F(dot(b1, b2), n2(b1)); fbits(st, 'lag_mu', mu)
        assert abs(mu.numerator) <= N0 and mu.denominator <= N0, 'LAG-mu'              # current pair: n2 <= N0 (Lemma LN)
        h = mu + F(1, 2); fbits(st, 'lag_mu_half', h)
        assert abs(h.numerator) <= 3 * N0 and h.denominator <= 2 * N0, 'LAG-h'
        q = floor(h); fbits(st, 'lag_q', q)
        b2 = [a - q * c for a, c in zip(b2, b1)]; ops += 3 * len(b1) + 2
        assert 4 * n2(b2) <= 5 * N0, 'LAG-norm'                                          # all vectors: n2 <= (5/4) N0
        st['lag_vec_bits'] = max(st.get('lag_vec_bits', 0), max(bl(c) for c in b1 + b2))
        if n2(b2) < n2(b1): b1, b2 = b2, b1; continue
        break
    assert 2 * abs(dot(b1, b2)) <= n2(b1) <= n2(b2)
    # LG1 (Q124, signed TEST in Q128-A00 sec 2): T <= 2 log_3 S0 + 2
    assert rounds <= 2 * log(S0, 3) + 2 + 1e-9, ('LG1', rounds, S0)
    st['lag_rounds'] = max(st.get('lag_rounds', 0), rounds); st['lag_ops'] = st.get('lag_ops', 0) + ops
    st['lag_N0_bits'] = max(st.get('lag_N0_bits', 0), bl(N0))
    return [b1, b2]


# ------------------------------------------------------------------ Gram-Schmidt / LLL (sec 3)
def gram_int(B):
    """integer Gram determinants d_1..d_n of the current basis (fraction-free, independent of gso): d_i = det(G_i)"""
    n = len(B); G = [[dot(B[i], B[j]) for j in range(n)] for i in range(n)]
    out = []
    for i in range(1, n + 1):
        M = [[F(G[a][b]) for b in range(i)] for a in range(i)]; d = F(1)
        for c in range(i):
            p = next(r for r in range(c, i) if M[r][c] != 0)
            if p != c: M[c], M[p] = M[p], M[c]; d = -d
            d *= M[c][c]
            for r in range(c + 1, i):
                f = M[r][c] / M[c][c]; M[r] = [x - f * y for x, y in zip(M[r], M[c])]
        assert d.denominator == 1 and d > 0
        out.append(int(d))
    return out


def gso_inst(B, st, chk):
    """verbatim zrd4.gso with checks: d_{j} * mu_ij in Z, d_{i-1} * b_i^* in Z^m, d_{j+1} * (partial v after j+1 subtractions) in Z^m
    (d indexed 1-based: d[0] = 1, d[i] = det Gram of b_1..b_i), plus the size bounds of sec 3.3"""
    d = [1] + gram_int(B); Xc, Zc = chk['X'], chk['Z']; m = len(B[0])
    Bs, D = [], []; mu = [[F(0)] * len(B) for _ in B]; ops = 0
    for i, b in enumerate(B):
        v = [F(c) for c in b]
        for j in range(i):
            mu[i][j] = dot(b, Bs[j]) / D[j]; ops += 2 * m + 1
            assert (mu[i][j] * d[j + 1]).denominator == 1, 'GSO-mu-den'
            # |mu_ij| <= ||b_i|| / ||b_j^*||,  ||b_j^*||^2 = d_{j+1}/d_j >= 1/d_j
            assert mu[i][j] ** 2 * d[j + 1] <= n2(b) * d[j], 'GSO-mu-size'
            fbits(st, 'lll_mu', mu[i][j])
            v = [a - mu[i][j] * c for a, c in zip(v, Bs[j])]; ops += 2 * m
            for c in v: assert (c * d[j + 1]).denominator == 1, 'GSO-v-den'
            assert n2(v) <= n2(b), 'GSO-v-size'
            for c in v: fbits(st, 'lll_v', c)
        Bs.append(v); D.append(sum(c * c for c in v)); ops += 2 * m
        assert D[i] == F(d[i + 1], d[i]), 'GSO-D'
        for c in v: assert (c * d[i]).denominator == 1, 'GSO-bstar-den'
        fbits(st, 'lll_D', D[i])
    st['gso_calls'] = st.get('gso_calls', 0) + 1; st['gso_ops'] = st.get('gso_ops', 0) + ops
    # sec 3.2 invariants on every call: d_i <= X^i, max ||b_i^*||^2 <= X
    for i in range(1, len(B) + 1): assert d[i] <= Xc ** i, 'LLL-d'
    assert all(x <= Xc for x in D), 'LLL-bstar'
    for x in d: st['lll_d_bits'] = max(st.get('lll_d_bits', 0), bl(x))
    return mu, D, d


def lll_inst(B, st, DELTA=F(3, 4)):
    """verbatim zrd4.lll (textbook, delta = 3/4, q = floor(mu + 1/2)) through gso_inst, with the sec 3.2-3.3 checks"""
    B = [list(b) for b in B]; n = len(B); m = len(B[0])
    X = max(n2(b) for b in B)                                  # X = max initial ||b_i||^2
    Y = F(X * (n + 3), 4)                                      # ||b_i||^2 <= Y outside the size reduction of b_k
    # Z: ||b_k|| <= Z during size reduction (sec 3.3); checked squared: ||b_k||^2 <= Z2
    nu0 = (Y * X ** max(n - 2, 0))                             # nu_0^2 <= Y * X^(k-2) <= Y * X^(n-2)
    chk = dict(X=X, Z=None)
    k = 1; swaps = 0
    mu, D, d0 = gso_inst(B, st, chk)
    phi0 = 1
    for v in d0[1:-1]: phi0 *= v
    rounds = 0
    while k < len(B):
        rounds += 1
        for i in range(n):
            if i != k: assert n2(B[i]) <= Y, 'LLL-Y'
        assert n2(B[k]) <= Y, 'LLL-Y-k'
        nu_entry2 = None; qs = []
        for j in range(k - 1, -1, -1):
            mu, D, d = gso_inst(B, st, chk)
            # |q_s| <= (3/2)^s (nu_0 + 1/2), nu_0 = max_l |mu_kl| at entry of the size reduction
            if j == k - 1:
                nu0k = max(abs(mu[k][l]) for l in range(k))
                assert nu0k ** 2 <= Y * X ** (k - 1), 'LLL-nu0'   # 0-based k: l <= k-1, ||b_l^*||^-2 <= d_l <= X^(k-1)
            q = floor(mu[k][j] + F(1, 2)); qs.append(q)
            s = len(qs) - 1
            assert abs(q) <= F(3, 2) ** s * (nu0k + F(1, 2)), 'LLL-q'
            fbits(st, 'lll_q', q)
            if q: B[k] = [a - q * c for a, c in zip(B[k], B[j])]
            # ||b_k|| <= sqrt(Y) (1 + sum |q|)  ->  squared form
            S = 1 + sum(abs(x) for x in qs)
            assert n2(B[k]) <= Y * S * S, 'LLL-Z'
            st['lll_bk_bits'] = max(st.get('lll_bk_bits', 0), max(bl(c) for c in B[k]))
        mu, D, d = gso_inst(B, st, chk)
        lhs = D[k]; rhs = (DELTA - mu[k][k - 1] ** 2) * D[k - 1]; fbits(st, 'lll_lovasz', rhs)
        assert abs(rhs.numerator) <= 3 * X ** (2 * (n - 1)) and rhs.denominator <= 4 * X ** (2 * n - 3), 'LLL-lovasz'
        if lhs >= rhs: k += 1
        else: B[k], B[k - 1] = B[k - 1], B[k]; swaps += 1; k = max(k - 1, 1)
    st['lll_rounds'] = max(st.get('lll_rounds', 0), rounds); st['lll_swaps'] = max(st.get('lll_swaps', 0), swaps)
    # L1 (Q124 / Q054-A00): swaps <= log_{4/3} phi0 ; rounds <= 2 swaps + n - 1
    assert swaps <= (log(phi0) / log(4 / 3) if phi0 > 1 else 0) + 1e-9, 'L1-swaps'
    assert rounds <= 2 * swaps + n - 1, 'L1-rounds'
    st['lll_X_bits'] = max(st.get('lll_X_bits', 0), bl(X))
    return B, swaps, phi0


# ------------------------------------------------------------------ ZR coset readout (sec 4)
def zr_inst(x, th0, rho, Mrel, st, rank_exact, ext_unit):
    """verbatim chain6.zr_readout with the sec 4 checks"""
    r = len(x); target = [dot(m, th0) for m in Mrel]
    D0 = 1
    for c in th0: D0 = lcm(D0, F(c).denominator)
    for z in target: assert (z * D0).denominator == 1, 'ZR-target'; fbits(st, 'zr_target', z)
    J = next(J for J in itertools.combinations(range(r), r - 1) if rank_exact([[m[c] for c in J] for m in Mrel]) == r - 1)
    cstar = next(c for c in range(r) if c not in J)
    xs = abs(x[cstar]); assert xs != 0
    best = None; cosets = 0; maxcand = 0
    for k in itertools.product(*[(floor(z), floor(z) + 1) for z in target]):
        cosets += 1
        aug = [[F(m[c]) for c in J] + [F(kk)] for m, kk in zip(Mrel, k)]
        h2 = max(sum(int(v) ** 2 for v in row) for row in aug); H2 = h2 ** (r - 1)   # minors^2 <= H2 (Hadamard)
        lim2 = H2 ** 2                                                               # stored entries: num, den <= H^2
        for c in range(r - 1):
            p = next(i for i in range(c, r - 1) if aug[i][c] != 0); aug[c], aug[p] = aug[p], aug[c]
            for i in range(r - 1):
                if i != c and aug[i][c] != 0:
                    f = aug[i][c] / aug[c][c]
                    assert f.numerator ** 2 <= H2 ** 3 and f.denominator ** 2 <= H2 ** 3, 'ZR-GJ-f'
                    fbits(st, 'zr_gj_f', f)
                    aug[i] = [a - f * b for a, b in zip(aug[i], aug[c])]
                    for v in aug[i]:
                        assert v.numerator ** 2 <= lim2 and v.denominator ** 2 <= lim2, 'ZR-GJ-entry'
                        fbits(st, 'zr_gj', v)
        thk = [F(0)] * r
        for c, col in enumerate(J): thk[col] = aug[c][r - 1] / aug[c][c]
        for v in thk:
            assert (v * xs).denominator == 1, 'ZR-thk-den'          # det M_J = +- x_{c*} (Pluecker, saturated basis)
            assert v.numerator ** 2 <= H2, 'ZR-thk-num'
            fbits(st, 'zr_thk', v)
        a0 = [thk[c] - th0[c] for c in range(r)]
        for v in a0: assert (v * xs * D0).denominator == 1, 'ZR-a0-den'; fbits(st, 'zr_a0', v)
        cand = {F(0)}
        for i, j in itertools.combinations(range(r), 2):
            for sg in (1, -1):
                den = x[i] - sg * x[j]
                if den:
                    sv = F(sg * a0[j] - a0[i], den); cand.add(sv)
                    assert (sv * xs * D0 * abs(den)).denominator == 1, 'ZR-s-den'
        for i in range(r):
            if x[i]:
                sv = F(-a0[i], x[i]); cand.add(sv); assert (sv * xs * D0 * abs(x[i])).denominator == 1, 'ZR-s-den'
        maxcand = max(maxcand, len(cand)); assert len(cand) <= r * r + 1, 'Z1-cand'
        for s in cand:
            fbits(st, 'zr_s', s)
            dlt = max(abs(a0[c] + s * x[c]) for c in range(r)); fbits(st, 'zr_dlt', dlt)
            if best is None or dlt < best[0]: best = (dlt, [thk[c] + s * x[c] for c in range(r)])
    assert cosets == 2 ** (r - 1), 'Z1-cosets'
    st['zr_cosets'] = st.get('zr_cosets', 0) + cosets; st['zr_maxcand'] = max(st.get('zr_maxcand', 0), maxcand)
    st['zr_x_bits'] = max(st.get('zr_x_bits', 0), max(bl(v) for v in x)); st['zr_D0_bits'] = max(st.get('zr_D0_bits', 0), bl(D0))
    if best[0] < rho:
        th = best[1]; y = ext_unit(x); t = dot(y, th); t -= floor(t)
        for v in th: fbits(st, 'zr_th', v)
        st['zr_y_bits'] = max(st.get('zr_y_bits', 0), max(bl(v) for v in y)); fbits(st, 'zr_t', t)
        assert all((t * x[c] - th[c]).denominator == 1 for c in range(r))
        return t, best[0]
    return None, best[0]
