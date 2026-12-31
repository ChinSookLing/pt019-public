"""PT019-Q245-A02 (Opus): next version of Q242 per Q244-A00: main account with the Q234 swap bound (m=2: sw<=19, 20 rounds,
lll34 GSO 40, G_B5<=44), Pell 22 as alternative, m=3 row at entry width s=13 (Q246 GAP), split costs incl. int_kernel,
s_x variants (conservative ceil(e_k/2), Hadamard-minor IDEA, Q246 measured).  Built on k242.py (72bb3168...): everything up to
main242_() is k242 verbatim except this docstring and that name (not called).  Pure integer, deterministic, no input:
    python3 -I k245.py > k245.out"""

# ---------------- exact helpers
def lam(j):                                   # ceil((j/2) log2 j) = least L with 4^L >= j^j ; lam(0) = lam(1) = 0
    if j <= 1: return 0
    L = 0
    while 4 ** L < j ** j: L += 1
    return L
def clog(x):                                  # ceil(log2 x) for an integer x >= 1
    return 0 if x <= 1 else (x - 1).bit_length()
def clogp(num, den):                          # ceil(log2(num/den)), num >= den >= 1
    L = 0
    while den << L < num: L += 1
    return L
def lg(n): return clog(n)
def jlogm(j, m):                              # ceil(j log2 m): least L with 2^L >= m^j
    return clog(m ** j)
def binom(n, k):
    r = 1
    for i in range(k): r = r * (n - i) // (i + 1)
    return r
def fact(n):
    r = 1
    for i in range(2, n + 1): r *= i
    return r
def ceil_div(a, b): return -((-a) // b)

class Lin:                                    # c*X + e, integers >= 0, X >= 0; coefficientwise max is an upper bound
    __slots__ = ('c', 'e')
    def __init__(s, c, e=0): s.c, s.e = c, e
    def __add__(s, o): o = o if isinstance(o, Lin) else Lin(0, o); return Lin(s.c + o.c, s.e + o.e)
    __radd__ = __add__
    def __mul__(s, k): return Lin(s.c * k, s.e * k)
    __rmul__ = __mul__
    def mx(s, *os):
        r = s
        for o in os:
            o = o if isinstance(o, Lin) else Lin(0, o); r = Lin(max(r.c, o.c), max(r.e, o.e))
        return r
    def __repr__(s): return '%d*X+%d' % (s.c, s.e)
def ceil_lin(L, q): return Lin(ceil_div(L.c, q), ceil_div(L.e, q))

# ---------------- listsort comparison envelope (Q207-A02 sec. 1.3, model ls312; 3.12.16 binding OPEN)
def minrun(n):
    r = 0
    while n >= 64: r |= n & 1; n >>= 1
    return n + r
def E_sort(n):
    if n < 2: return 0
    if n < 64: return 1 + sum(max(1, i.bit_length()) for i in range(1, n))
    mr = minrun(n); R = (n - 1) // mr + 1
    P = clogp(2 * n, mr + 1)
    return 6 * n + 4 * (2 * P * n) + 12 * (R - 1)

# ---------------- GA: R2/B5/B7 slots (zrd4.gso/lll/lagrange, g1.relation_basis5, chain6_v10 lll34)
def ck(k):                                    # least c with 2^c >= 2k (3/2)^(k-1)   <=>  2^(c+k-1) >= 2k 3^(k-1)
    c = 0
    while 2 ** (c + k - 1) < 2 * k * 3 ** (k - 1): c += 1
    return c
def GA(k, m, s):
    """G-A1..G-A5 for a from-scratch GSO / textbook LLL (delta 3/4) / Lagrange on a rank-k basis in Z^m, entries |c| < 2^s.
    R = bits of the squared row norms, e_j = env_j bounds bitlen(d_j) (d_j non-increasing in LLL)."""
    R0 = 2 * s + clog(m)                                                  # |b|^2 < m 4^s <= 2^R0
    e = [0] + [2 * j * s + jlogm(j, m) for j in range(1, k + 1)]          # env_j (Q230 A.2, PROOF)
    if k == 2 and m == 3:                                                 # Lagrange: norms never increase (G-A5)
        nbk = ceil_div(R0, 2)
    else:                                                                 # G-A1: |b_k| <= 2k (3/2)^(k-1) B^(k/2) in size reduction
        nbk = ck(k) + ceil_div(k * R0, 2)
    nbo = ceil_div(clog(k) + R0, 2)                                       # i != k: |b_i|^2 <= k B
    nb = max(nbk, nbo)
    sdur = nb                                                             # coordinates are bounded by the row norm
    ek, ek1, ek2 = e[k], e[k - 1], e[k - 2]                               # e_k, e_{k-1}, e_{k-2} (e_0 = 0)
    mu_num = nb + ceil_div(ek + ek1, 2)                                   # G-A2: |d_j mu_ij| <= |b_i| sqrt(d_j d_{j-1})
    mu_num_entry = ek                                                     # at entry: < (m 4^s)^(1/2 + k/2 + (k-1)/2) = (m 4^s)^k
    bst = ceil_div(ek + ek1, 2)                                           # G-A3: |d_{j-1} b*_j| <= sqrt(d_j d_{j-1})
    W_D = ek + ek1 + 1                                                    # G-A4: D partial sums, lcm | d_{j-1}^2
    W_v = nb + ek1 + ek2 + 1                                              # G-A4: v - mu*c and mu*c, lcm | d_j d_{j-1}, j <= k-1
    W_dot = nb + ceil_div(ek + ek1, 2) + 1                                # G-A4: dot partial sums, lcm | d_{j-1}
    W_lov = ek + 3 * ek1 + ek2 + 6                                        # L52 Lovasz test operands (crude)
    W_gso = max(W_D, W_v, W_dot, mu_num, W_lov)
    swaps = ceil_div(241 * sum(e[1:k]), 100)                              # log_{4/3} prod_{j<k} d_j
    lagr = (R0 + 2) if (k == 2 and m == 3) else None                      # L65 F(dot, n2) + 1/2, pre-reduction
    lagr_it = (ceil_div(100 * R0, 158) + 2) if (k == 2 and m == 3) else None   # IDEA (cited log_sqrt3 bound)
    return dict(env=e[1:], R0=R0, sdur=sdur, mu=mu_num, mu0=mu_num_entry, bst=bst, D=W_D, v=W_v, dot=W_dot, lov=W_lov,
                gso=W_gso, swaps=swaps, lagr=lagr, lagr_it=lagr_it)

# ---------------- E1/E2 (G2): widths
def Hj(s, j): return s * j + lam(j)                    # E1 (PROOF, j >= 1)
def Wgj(s, d): return Hj(s, d) * 3 + 1                 # E2 on an INTEGER matrix with entries of width s
def Brd(d):
    x = 1
    while x * x < 4 * d ** 3 * (d + 1) ** 2 * 2 ** (d - 1): x += 1
    return x + 1

def node_widths(d, b, eta):
    W = {}
    H = Hj(b, d); W['H'] = H
    W['gj_sub'] = Wgj(b, d)                             # rank_of/inverse on integer row subsets: no scaling
    W['vtx'] = H + 1
    W['vsolve'] = H * 2 + b + 2 + lg(d)
    W['inP'] = H + b + 2 + lg(d)
    # hull: rows v_k - v_0 cleared PER ROW by rho_k <= 2^(2H): integer matrix of width sigma = 2H+2 (G2: the j-minors of the
    # cleared matrix already carry j*bitlen(rho)); values of the actual rational run = integer-run values / rho_k: + 2H
    sig = H * 2 + 2; W['sig'] = sig
    W['hull_gj'] = Wgj(sig, d) + H * 2
    W['hull_A'] = Hj(sig, d)
    nops = d * (d - 1) // 2
    W['ia'] = (W['hull_A'] + 2) * (2 ** nops)
    # RD: rows [1, s_i] cleared per row by den(s_i) <= 2^H: integer width H+1; back-scaling + H
    W['rd_gj'] = Wgj(H + 1, d + 1) + H
    W['rd_lam'] = W['rd_gj'] + W['vtx'] + lg(d + 1)
    W['greedy'] = (W['vtx'] * 2 + 2) * (2 * d) + d * lg(d)
    # inverse(E): E cleared PER COLUMN by Q_k <= 2^(2H): integer width 2H+2; column scaling enters twice (multipliers are
    # scale-free, normalised pivot rows carry Q_c/Q_k): + 4H   (G2 correction of k225's + 2H)
    W['E'] = H * 2 + 2
    W['Einv_gj'] = Wgj(H * 2 + 2, d) + H * 4
    W['t'] = H * (2 * d)
    W['M'] = W['t'] + W['vtx'] + 1
    W['adjM'] = W['M'] * (d - 1) + lam(d - 1)
    W['detM'] = W['M'] * d + lam(d)
    W['Gt'] = W['t'] * 2 + W['adjM'] * 2 + lg(d)      # K2 (PROOF identity): Gt = t^2 adj(M)^T adj(M)
    W['Einv'] = W['detM'] + W['t']
    W['G'] = W['Einv'] * 2 + lg(d) + 1
    gam = W['Gt']
    W['U'] = gam * d + d + lg(d) + 1
    W['lll'] = W['G'] + (gam * d + d) * 3 + 4 * lg(d) + 8
    W['cen'] = W['vtx'] * (d + 1) + lg(d + 1)
    W['babai'] = W['lll'] + W['cen'] + W['U']
    W['Ui'] = W['U'] * (d - 1) + lg(max(1, fact(d - 1)))
    W['phi'] = W['Ui'] + W['vtx'] + lg(d) + W['H']
    W['t_br'] = W['Ui'] + W['vtx'] + lg(d)
    W['key'] = W['phi'].mx(W['t_br']) + 1              # L295 sort key |t - t0| (Fraction)
    W['Bsub'] = W['U'] + b + lg(d)
    W['v1'] = (b).mx(W['t_br'] + W['U'] + b + lg(d)) + 1
    return W, gam

def lll_swaps(gam, d):                                  # G1: ceil(2.41 (gamma d(d-1)/2 + sum_{j<d} lambda_j))
    return ceil_lin(gam * (d * (d - 1) // 2 * 241) + 241 * sum(lam(j) for j in range(1, d)), 100)

def zlll_widths(k, beta_in, nu_in, eta, m=6):
    """Lemma Z (G3): frozen LR7 has k <= 6 in ambient m = 6; row-length factor sqrt(m) -> ceil(log2(m)/2) (= 2 for m = 6)"""
    Z = {}
    gz = beta_in * 2 + clog(m)                          # integer Gram entries: |<b,c>| < m 4^beta_in
    Z['gamma'] = gz
    Z['U'] = gz * k + k + lg(max(k, 1)) + 1
    Z['beta_out'] = beta_in + (ceil_div(k - 1, 2) + ceil_div(clog(m), 2))
    Z['nu_out'] = (eta).mx(nu_in, Z['beta_out'] + lg(max(k, 1)) + 1) + 2
    Z['ops'] = (gz * k + k) * 3 + Z['beta_out'] * (2 * k) + (nu_in).mx(eta) + 12
    return Z

# ---------------- counts (Hesper Q230 B: per-pair gso 2d^2+4d+1; sum() start additions counted everywhere)
def gso_counts(d):
    n_ip = d * (d - 1) // 2 + d
    F_ = n_ip * (2 * d * d + 2 * d) + (d * (d - 1) // 2) * (2 * d + 1)      # = 1959 (d=6), 1010 (d=5): Q230 measured
    C_ = 2 * d * d + n_ip * (d + 1) ** 2 + 3 * n_ip                           # F(0), F(x) (L103-104), int->Fraction in ip incl. sum
                                                                             # start (<= (d+1)^2 per ip), W() instrumentation (3 A each)
    return F_, C_
def lll_counts(d, swaps):
    gF, gC = gso_counts(d)
    iters = swaps * 2 + d
    calls = iters * d + 1                                                    # Q230: gso <= (2 swaps + d) d + 1
    F_ = calls * gF + iters * (4 + (d - 1))                                  # + Lovasz test (4) + (d-1) rounds per iteration
    C_ = calls * gC + iters + 3 * d * d                                      # + round() small parts, final W(v) on U (L120-121)
    return F_, C_, iters
def inv_count(n): return n * (n + 2 * n + (n - 1) * (4 * n + 1)) + 2 * n * n
def rank_count(rows, cols): return cols * ((rows - 1) * (2 * cols + 1) + rows) + rows * cols

# ---------------- polynomials and prices
def P(*cs): return {i: c for i, c in enumerate(cs) if c}
def padd(a, b):
    r = dict(a)
    for k, v in b.items(): r[k] = r.get(k, 0) + v
    return r
def pmul(a, b):
    r = {}
    for i, x in a.items():
        for j, y in b.items(): r[i + j] = r.get(i + j, 0) + x * y
    return r
def pscale(a, k): return {i: v * k for i, v in a.items()}
def lin(L): return P(L.e, L.c) if isinstance(L, Lin) else P(L)
def cnt(c): return lin(c)
def A_(w): return lin(w + 1)
def M_(w1, w2=None): return pmul(lin(w1 + 1), lin((w2 if w2 is not None else w1) + 1))
def D_(w1, w2): return pmul(lin(w1 + 2), lin(w2 + 1))
def G_(w, model):
    if model == 'C2': return pmul(lin(w * 5 + 6), lin(w + 1))                      # G2 (PROOF, Q227)
    return pmul(lin(w * 2 + 1), pmul(lin(w + 1), lin(w + 1)))                       # G0
def EG_(w, model):                                                                  # egcd: quotients + 2 cofactor chains
    return padd(pscale(G_(w, model), 3), pscale(pmul(lin(w * 2 + 3), lin(w + 2)), 2))
def SLOT(w, model):
    """one Fraction slot, operands (num, den) of width <= w (G4).  C2: max over CPython 3.12 fractions kinds:
       _add/_sub worst branch 2 gcd (<= 2w+1) + 4 div + 3 mult + add/sign; _mul/_div 2 gcd + 4 div + 2 mult + sign;
       _richcmp 2 mult + 1 cmp; __eq__ 2 cmp; abs/neg 1; Fraction(n, d) 1 gcd + 2 div + sign; floor/ceil/round
       1 div + 1 small mult + 3 cmp; int operand: one Fraction(int) construction (priced separately as CONS)"""
    if model == 'V2':
        b = lin(w); return padd(padd(pscale(pmul(b, pmul(b, b)), 32), pscale(pmul(b, b), 116)), padd(pscale(b, 148), P(64)))
    return padd(padd(padd(pscale(G_(w * 2 + 1, 'C2'), 2), pscale(D_(w * 2 + 1, w), 4)), pscale(M_(w), 3)),
                padd(pscale(A_(w * 2 + 1), 2), A_(w)))
def HASH(w, model):                    # Fraction.__hash__ (3.12): pow(den,-1,P) (reduce + egcd on 61 bits), hash(|num|), mult, mod
    return padd(padd(pscale(D_(w, 62), 2), EG_(Lin(0, 62), model)), padd(M_(Lin(0, 62)), padd(D_(Lin(0, 124), 62), A_(w))))

class Ledger:
    COLS = ('search', 'interface', 'accept', 'box', 'congruence')
    def __init__(s, model): s.m = model; s.p = {c: {} for c in s.COLS}
    def add(s, col, count, price): s.p[col] = padd(s.p[col], pmul(cnt(count), price))
    def fop(s, col, count, w): s.add(col, count, SLOT(w, s.m))
    def cons(s, col, count, w): s.add(col, count, A_(w))
    def hsh(s, col, count, w): s.add(col, count, HASH(w, s.m))
    def merge(s, o, k=1):
        for c in s.COLS: s.p[c] = padd(s.p[c], pscale(o.p[c], k))
    def total(s):
        t = {}
        for c in s.COLS: t = padd(t, s.p[c])
        return t

def C_ok(led, wa, wu, col='accept'):              # 18 mult / 12 mod / 6 sub / 14 cmp (Q221, Q222 receipts)
    led.add(col, 18, M_(wa, wu)); led.add(col, 12, D_(wa + wu, wa)); led.add(col, 6, A_(wa)); led.add(col, 14, A_(wa + 3))

def lll_cost(led, d, swaps, wF, wU):
    F_, C_, iters = lll_counts(d, swaps)
    led.fop('search', F_, wF); led.cons('search', C_, wF)
    led.add('search', iters * (d - 1) * d, M_(wU)); led.add('search', iters * (d - 1) * d, A_(wU + 1))

def zlll_cost(led, k, beta_in, Z, N_w):
    if k == 0: return
    led.add('search', k * k * 6, M_(beta_in)); led.add('search', k * k * 6, A_(beta_in * 2 + 3))
    lll_cost(led, k, lll_swaps(Z['gamma'], k), Z['ops'], Z['U'])
    led.add('search', k * 6 * 2 * k, M_(Z['U'] + beta_in))                 # B2 = U.B (k mult + k add per entry)
    led.add('search', k * 2 * k, M_(Z['U'] + N_w)); led.add('search', k, D_(Z['U'] + N_w + lg(k) + 1, N_w))
    led.cons('search', 6 * k + 6, Z['ops'])                                   # Bz, y constructions
    led.fop('search', (k * (k - 1) // 2) * 37 + 6 + k * 32, Z['ops'])       # GS in z, y, Babai
    led.add('search', 6 * k * 2 + k * 2, M_(Z['ops'] + Z['beta_out']))

# ---------------- one search node
def node_cost(led, d, b, eta, N_w, hull=True):
    if d == 0:
        led.add('box', 12, A_(b)); return                                     # L193
    if d == 1:                                                                # L197-207
        led.fop('search', 12 + 14, b + 2); led.cons('search', 12, b + 1)     # 12 F(n,a) + max/min/ceil/floor
        led.add('box', 12, A_(b + 1))                                         # L203
        led.add('search', 6, M_(b + 2, b)); led.add('search', 6, A_(b * 2 + 3))
        led.add('box', 12, A_(b * 2 + 3))                                     # L207
        led.add('search', 1, M_(b + 2, N_w)); led.add('search', 1, A_(b + N_w + 3)); led.add('search', 1, D_(b + N_w + 3, N_w))
        return
    W, gam = node_widths(d, b, eta)
    nS = binom(6, d); nV = nS * 2 ** d; Br = Brd(d)
    # (a) vertices: rank_of + inverse per subset; solve 2d^2 per candidate (sum start); inP 6(2d+2) per candidate (L196)
    led.fop('search', nS * (rank_count(d, d) + inv_count(d)), W['gj_sub']); led.cons('search', nS * 3 * d * d, W['gj_sub'])
    led.fop('search', nV * 2 * d * d, W['vsolve']); led.cons('search', nV * d * d, W['vsolve'])
    led.fop('box', nV * 6 * (2 * d + 2), W['inP']); led.cons('box', nV * 6 * d, W['inP'])
    led.hsh('search', nV * d, W['vtx']); led.add('search', nV, M_(Lin(0, 64)))       # L218 verts.add: d Fraction hashes + tuple
    led.add('search', nV * nV * d * 2, A_(W['vtx']))                                  # L218 equality on hash collisions (crude)
    led.add('search', E_sort(nV), padd(pscale(A_(W['vtx']), 2 * d), padd(pscale(M_(W['vtx']), 2), A_(W['vtx'] * 2 + 1))))  # L220
    if hull: hull_cost(led, d, b, eta, N_w, W, nV)
    branch_cost(led, d, b, eta, N_w, W, gam, nV, Br)

def hull_cost(led, d, b, eta, N_w, W, nV):
    led.fop('search', d * ((nV - 1) * (2 * d + 1) + nV) + d * nV, W['hull_gj']); led.cons('search', nV * d, W['hull_gj'])
    led.fop('search', d * (nV + d + (nV - 1) * (2 * d + 1)), W['hull_gj'])
    led.add('search', d * d, G_(W['hull_gj'], led.m)); led.add('search', 2 * d * d, D_(W['hull_gj'], W['hull_gj']))
    led.fop('search', d * 2 * d, W['hull_A'] + W['vtx'] + lg(d))
    nops = d * (d - 1) // 2
    led.add('search', nops, EG_(W['ia'], led.m))
    led.add('search', nops * 2 * (2 * d) * 3, M_(W['ia']))
    led.add('search', d * (d + 3), M_(W['ia'] + W['hull_A'])); led.add('search', d, D_(W['ia'] + W['hull_A'], W['ia']))
    led.add('search', 6 * d * 2 + 6 * d * d * 2, M_(W['ia'] + b + lg(d)))
    zh = zlll_widths(d - 1, W['ia'] + b + lg(d), W['ia'] * 2 + b + lg(d) + 2, eta)
    zlll_cost(led, d - 1, W['ia'] + b + lg(d), zh, N_w)

def branch_cost(led, d, b, eta, N_w, W, gam, nV, Br):
    # (c) simplex: greedy + RD
    led.fop('search', d * (nV + 1) * (d + (d - 1) * (6 * d + 1)) + d, W['greedy'])
    rd_swaps = (W['vtx'] + W['H']) * (d + 1) + lam(d + 1)
    led.fop('search', (rd_swaps + 1) * (inv_count(d + 1) + (d + 1) ** 2), W['rd_gj'])
    led.cons('search', (rd_swaps + 1) * (2 * (d + 1) ** 2), W['rd_gj'])
    led.fop('search', (rd_swaps + 1) * nV * (2 * (d + 1) ** 2 + 2 * (d + 1)), W['rd_lam'])
    # (d) E, inverse(E), G, LLL (G1 swaps)
    led.fop('search', d * d + inv_count(d), W['Einv_gj']); led.cons('search', 2 * d * d, W['Einv_gj'])
    led.fop('search', d * d * 2 * d, W['G'])
    lll_cost(led, d, lll_swaps(gam, d), W['lll'], W['U'])
    # (e) centroid + Babai + inP(cb) (L285)
    led.fop('search', d * (d + 2) + d * (2 * d * d + 2 * d + 2 + d), W['babai']); led.cons('search', d * (d + 1) ** 2, W['babai'])
    led.add('search', d * d * 2, M_(W['babai'] + W['U']))
    led.fop('box', 6 * (2 * d + 2), W['inP'] + W['babai']); led.cons('box', 6 * d, W['inP'] + W['babai'])
    # (f) branch: inverse(U^T), phi on vertices (2d each, sum start), t0, min/max, ceil/floor
    led.fop('search', inv_count(d) + nV * 2 * d + 2 * d + 2 * nV + 2, W['phi']); led.cons('search', 2 * d * d + nV * d, W['phi'])
    # L295: key |t - t0| = Fraction(t) construction + _sub + abs per t; tuple comparisons: __eq__ (2A) + _richcmp (2M+A) + int A
    led.fop('search', Br, W['key']); led.cons('search', 2 * Br, W['key'])
    led.add('search', E_sort(Br), padd(padd(pscale(A_(W['key']), 3), pscale(M_(W['key']), 2)), A_(W['key'] * 2 + 1)))
    led.add('search', (d - 1) * 6 * 2 * d, M_(W['Bsub']))
    led.add('search', (d - 1) * 2 * d, M_(W['U'] + N_w)); led.add('search', d - 1, D_(W['U'] + N_w + lg(d) + 1, N_w))
    # per branch: L301 v1 6(2d+2), L302 (d+1) mult + (d+1) add + 1 mod, zlll(d-1)
    led.add('search', Br * 6 * (2 * d + 2), M_(W['t_br'] + W['U'] + b + lg(d)))
    led.add('search', Br * (d + 1), M_(W['t_br'] + W['U'] + N_w)); led.add('search', Br * (d + 1), A_(W['t_br'] + W['U'] + N_w + lg(d) + 1))
    led.add('search', Br, D_(W['t_br'] + W['U'] + N_w + lg(d) + 1, N_w))
    zb = zlll_widths(d - 1, W['Bsub'], W['v1'], eta)
    zl = Ledger(led.m); zlll_cost(zl, d - 1, W['Bsub'], zb, N_w); led.merge(zl, Br)

def child_width(d, b, eta, hull=True):
    W, gam = node_widths(d, b, eta)
    zb = zlll_widths(d - 1, W['Bsub'], W['v1'], eta)
    r = (zb['beta_out']).mx(zb['nu_out'], eta)
    if hull:
        zh = zlll_widths(d - 1, W['ia'] + b + lg(d), W['ia'] * 2 + b + lg(d) + 2, eta)
        r = r.mx(zh['beta_out'], zh['nu_out'])
    return r

def compose(model):
    X = Lin(1, 0); eta = X + 3; N_w = X + 3
    led = Ledger(model); rows = []
    led.add('search', 6, A_(X)); led.add('search', 6, G_(X, model)); led.add('search', 6, D_(X, X)); led.add('search', 15, A_(X + 3))
    for m in range(6):                                                     # six-coordinate worst case
        led.add('search', 6, EG_(N_w, model))
        led.add('search', 6 * 12, M_(N_w)); led.add('search', 6 * 12, D_(N_w * 2, N_w)); led.add('search', 6, D_(N_w, N_w))
        led.add('congruence', 7, A_(N_w)); led.add('congruence', 1, D_(N_w, N_w))           # L159
        led.add('search', 10, M_(N_w * 6)); led.add('search', 1, A_(N_w * 6))               # L162
        Z = zlll_widths(6, N_w, Lin(0, 0), eta); zlll_cost(led, 6, N_w, Z, N_w)           # root zlll
        b = (Z['beta_out']).mx(Z['nu_out'], eta)
        Nl = 1
        for lev in range(1, 7):
            d = 7 - lev
            if m == 0: rows.append((lev, d, Nl, b))
            sub = Ledger(model); node_cost(sub, d, b, eta, N_w, hull=(lev > 1)); led.merge(sub, Nl)
            if d >= 2:
                b2 = child_width(d, b, eta, hull=(lev > 1)); Nl *= Brd(d); b = b2
        leaf = Ledger(model); node_cost(leaf, 0, b, eta, N_w); led.merge(leaf, Nl)
    # success: certificate recovery, L325, L330
    led.add('search', 1, D_(N_w * 2, N_w)); led.add('search', 1, G_(N_w, model)); led.add('search', 2, D_(N_w, N_w))
    led.fop('search', 1, X * 2 + 3); led.fop('search', 12 + 6, X * 2 + 4); led.cons('search', 12, X * 2 + 4)
    led.add('search', 6, M_(X + 3, X)); led.add('search', 12, A_(X + 4))
    led.fop('search', 5, X + 4)
    led.add('box', 12, A_(X + 3)); led.add('congruence', 6, M_(N_w, X)); led.add('congruence', 6, A_(N_w * 2))
    led.add('congruence', 6, D_(N_w * 2, N_w)); led.add('congruence', 6, A_(N_w))
    C_ok(led, X + 3, X)                                                    # lr7ip:330
    return led, rows

def interface(model, hA, kx, Bw):
    led = Ledger(model)
    led.add('interface', 12 + 12, A_(hA))
    led.add('interface', 15 * 2, M_(hA)); led.add('interface', 15 * 2, A_(hA * 2 + 2))
    led.add('interface', 1, G_(kx, model))
    led.add('interface', 12, M_(hA, kx)); led.add('interface', 6, A_(Bw))
    led.add('interface', 6 + 6, A_(Bw))
    return led

# ---------------- output helpers
def fmt(p, v='X'):
    if not p: return '0'
    return ' + '.join(('%d*%s^%d' % (p[k], v, k)) if k else '%d' % p[k] for k in sorted(p))
def deg(p): return max(p) if p else 0
def psub(p, L):
    r = {}
    for k, v in p.items():
        term = {0: 1}
        for _ in range(k): term = pmul(term, P(L.e, L.c))
        r = padd(r, pscale(term, v))
    return r
def peval(p, v): return sum(c * v ** k for k, c in p.items())
def sci(n):
    s = str(n); return s if len(s) <= 6 else '%s.%se%d' % (s[0], s[1:4], len(s) - 1)

LD = {  # Q230-A03 sec. C (ld230.out 4bb055b9): CP04 L_d in b; V2 b^0..b^3, C2 (IDEA re-pricing) b^0..b^2; a_d, off_d
    1: (1391, 1392, (5819433681983502737, 2834956042310872, 460353003985, 24918146), (96096845564580, 31251570044, 2540982)),
    2: (1123, 1124, (3082463238126368381, 1855913734030688, 372474640777, 24918146), (62910344555568, 25285893932, 2540982)),
    3: (1062, 1063, (2609401284267512884, 1660809282015468, 352352777371, 24918146), (56296900262442, 23919909008, 2540982)),
    4: (20, 21, (66998078054672, 1445443032760, 10394853679, 24918146), (49026907962, 705887480, 2540982)),
    5: (20, 21, (66998078054672, 1445443032760, 10394853679, 24918146), (49026907962, 705887480, 2540982))}

def main231():
    print('== GA  R2/B5/B7 slots: station (k, m, s) -> env_j, s_during, mu numerator, b* numerator, GSO operand/pre-reduction,'
          ' LLL swaps (delta 3/4), Lagrange L65 width and iteration bound')
    for (k, m, s, tag) in ((3, 4, 14, 'R2 CL7 r=4'), (4, 5, 12, 'R2 CL7 r=5'), (2, 3, 14, 'R2 CL7 r=3 Lagrange'),
                           (3, 4, 12, 'R2/B5/B7 CL6 r=4'), (2, 3, 13, 'B5/B7 CL6 k=2 / R2 CL6 r=3')):
        g = GA(k, m, s)
        print('  %-28s k=%d m=%d s=%d R0=%d env=%s s_dur<=%d mu_num<=%d (entry %d) bstar_num<=%d D_pre<=%d v_pre<=%d '
              'dot_pre<=%d lovasz<=%d gso_max<=%d swaps<=%d%s'
              % (tag, k, m, s, g['R0'], g['env'], g['sdur'], g['mu'], g['mu0'], g['bst'], g['D'], g['v'], g['dot'], g['lov'],
                 g['gso'], g['swaps'], ('  L65<=%d  iters<=%d (IDEA)' % (g['lagr'], g['lagr_it'])) if g['lagr'] else ''))
    keys = ('H', 'vtx', 'gj_sub', 'vsolve', 'inP', 'sig', 'hull_gj', 'hull_A', 'ia', 'rd_gj', 'rd_lam', 'greedy', 'E',
            'Einv_gj', 't', 'M', 'Gt', 'Einv', 'G', 'U', 'lll', 'babai', 'Ui', 'phi', 't_br', 'key', 'Bsub', 'v1')
    print('== K1 per-node widths (c*b+e), d = 2..6; G2 rule: E2 on the cleared integer matrix + back-scaling')
    for d in range(2, 7):
        W, gam = node_widths(d, Lin(1, 0), Lin(1, 0))
        print('d=%d Br=%d nV<=%d E_sort(nV)=%d E_sort(Br)=%d  ' % (d, Brd(d), binom(6, d) * 2 ** d, E_sort(binom(6, d) * 2 ** d), E_sort(Brd(d)))
              + '  '.join('%s=%s' % (k, W[k]) for k in keys))
    print('== K2 G1-corrected LLL swaps, RD swaps, gso counts (Fraction ops / constructions per gso)')
    for d in range(2, 7):
        W, gam = node_widths(d, Lin(1, 0), Lin(1, 0))
        rd = (W['vtx'] + W['H']) * (d + 1) + lam(d + 1)
        gF, gC = gso_counts(d)
        print('d=%d  gamma(Gt)=%s  LLL swaps <= %s  RD swaps <= %s  gso: %d Fraction ops + %d constructions  sum lambda_j=%d'
              % (d, gam, lll_swaps(gam, d), rd, gF, gC, sum(lam(j) for j in range(1, d))))
    print('== K3 child widths (Lin in b)')
    for d in range(2, 7):
        print('d=%d  b_child <= %s   (branch child only: %s)' % (d, child_width(d, Lin(1, 0), Lin(1, 0)),
                                                                 child_width(d, Lin(1, 0), Lin(1, 0), hull=False)))
    Zr = zlll_widths(6, Lin(1, 3), Lin(0, 0), Lin(1, 3))
    print('== root zlll (k = 6, m = 6, entries < N < 2^(B+3), offset 0): Gram gamma = %s, LLL swaps <= %s, U <= %s, '
          'GSO/Babai operands <= %s, basis out <= %s, offset out <= %s  -> b_1 = %s'
          % (Zr['gamma'], lll_swaps(Zr['gamma'], 6), Zr['U'], Zr['ops'], Zr['beta_out'], Zr['nu_out'],
             (Zr['beta_out']).mx(Zr['nu_out'], Lin(1, 3))))
    for model in ('C2', 'V2'):
        led, rows = compose(model)
        if model == 'C2':
            print('== K4 levels (level, d, nodes, layer width in B)')
            for (lev, d, Nl, b) in rows: print('  level %d d=%d nodes<=%d  b_l <= %s' % (lev, d, Nl, b))
            print('  nodes per coordinate <= %d, six coordinates <= %d' % (sum(r[2] for r in rows), 6 * sum(r[2] for r in rows)))
        print('== K5 model %s: polynomials in X = B (ascending), per column; TOTAL' % model)
        for c in Ledger.COLS: print('  %-10s deg %d: %s' % (c, deg(led.p[c]), fmt(led.p[c])))
        tot = led.total(); print('  TOTAL(solve) deg %d: %s' % (deg(tot), fmt(tot)))
        sa = interface(model, Lin(1, 0), Lin(1, 0), Lin(1, 0))
        print('  standalone interface (A, x, u widths <= B): %s' % fmt(sa.p['interface']))
        print('== K6 model %s: C_d^LR7(b) with B <= b+1, interface A <= a_d, x <= b+1+off_d, u <= b+1; + C_ok lr7bind6:37, '
              'd4cl7:32 (a, D <= b+4); coeffmax with L_d (Q230 sec. C)' % model)
        Bb = Lin(1, 1)
        base = {c: psub(led.p[c], Bb) for c in Ledger.COLS}
        for dd in range(1, 6):
            a_d, off_d, ldv2, ldc2 = LD[dd]
            itf = interface(model, Lin(0, a_d), Lin(1, 1 + off_d), Bb)
            acc = Ledger(model); C_ok(acc, Lin(1, 4), Bb); C_ok(acc, Lin(1, 4), Bb)
            cd = dict(base); cd['interface'] = padd(cd['interface'], itf.p['interface']); cd['accept'] = padd(cd['accept'], acc.p['accept'])
            tot_b = {}
            for c in Ledger.COLS: tot_b = padd(tot_b, cd[c])
            Ld = dict(enumerate(ldv2 if model == 'V2' else ldc2))
            cm = {k: max(tot_b.get(k, 0), Ld.get(k, 0)) for k in set(tot_b) | set(Ld)}
            src = ''.join('L' if Ld.get(k, 0) > tot_b.get(k, 0) else 'C' for k in sorted(cm))
            print('  d=%d  C_d^LR7(b) deg %d: %s' % (dd, deg(tot_b), fmt(tot_b, 'b')))
            print('       interface part: %s' % fmt(itf.p['interface'], 'b'))
            print('       coeffmax(L_d, C_d^LR7): %s   [source per monomial b^0..: %s]' % (fmt(cm, 'b'), src))
        # K6h: table branch kept from Q225 (variable h: B <= 2h+7, A <= h, x <= h+6, D <= 2h+10)
        Bh = Lin(2, 7); itf = interface(model, Lin(1, 0), Lin(1, 6), Bh)
        cdh = {c: psub(led.p[c], Bh) for c in Ledger.COLS}
        cdh['interface'] = padd(cdh['interface'], itf.p['interface'])
        acc2 = Ledger(model); C_ok(acc2, Lin(2, 10), Bh); C_ok(acc2, Lin(2, 10), Bh)
        cdh['accept'] = padd(cdh['accept'], acc2.p['accept'])
        tot_h = {}
        for c in Ledger.COLS: tot_h = padd(tot_h, cdh[c])
        print('== K6h model %s: C_d^LR7 in h (table branch), identical for dim 1..5' % model)
        print('  C_d^LR7(h) deg %d: %s' % (deg(tot_h), fmt(tot_h, 'h')))
        for dim, hv in ((1, 1343), (2, 1113), (3, 1060), (4, 21), (5, 21)):
            v = peval(tot_h, hv); print('  dim %d  h=%d  C_d^LR7 <= %d  (~2^%d)' % (dim, hv, v, v.bit_length()))
        one = Ledger(model); C_ok(one, Lin(1, 4), Bb)
        print('  common segment, per site (threefcl7:57, dispatch7:55, dim 1-3 also g2cl7_v4:124): C_ok(b) = %s' % fmt(one.p['accept'], 'b'))


# =====================================================================================================================
# Q237 additions
# =====================================================================================================================
def tot(led):
    t = {}
    for c in Ledger.COLS: t = padd(t, led.p[c])
    return t
def cmax(*ps):
    r = {}
    for p in ps:
        for k, v in p.items(): r[k] = max(r.get(k, 0), v)
    return r
def peq(a, b): return {k: v for k, v in a.items() if v} == {k: v for k, v in b.items() if v}
def pge(a, b): return all(a.get(k, 0) >= v for k, v in b.items())
def src(L, C):                                     # per monomial: L if L_d strictly larger, else C
    ks = sorted(set(L) | set(C))
    return ''.join('L' if L.get(k, 0) > C.get(k, 0) else 'C' for k in ks)
def ok_poly(model, wa, wu):
    l = Ledger(model); C_ok(l, wa, wu); return l.p['accept']

def seg_compose(model):
    """k231 compose(), split by Q235 segment id (P03 normalisation, P04 lambda_basis, P06 root zlll, P07 search,
    P09 recovery, P10 inner C_ok); polynomials in X = B"""
    X = Lin(1, 0); eta = X + 3; N_w = X + 3
    S = {k: Ledger(model) for k in ('P03', 'P04', 'P06', 'P07', 'P09', 'P10')}
    l = S['P03']; l.add('search', 6, A_(X)); l.add('search', 6, G_(X, model)); l.add('search', 6, D_(X, X)); l.add('search', 15, A_(X + 3))
    for m in range(6):
        l = S['P04']
        l.add('search', 6, EG_(N_w, model))
        l.add('search', 6 * 12, M_(N_w)); l.add('search', 6 * 12, D_(N_w * 2, N_w)); l.add('search', 6, D_(N_w, N_w))
        l.add('congruence', 7, A_(N_w)); l.add('congruence', 1, D_(N_w, N_w))
        l.add('search', 10, M_(N_w * 6)); l.add('search', 1, A_(N_w * 6))
        Z = zlll_widths(6, N_w, Lin(0, 0), eta); zlll_cost(S['P06'], 6, N_w, Z, N_w)
        b = (Z['beta_out']).mx(Z['nu_out'], eta)
        Nl = 1
        for lev in range(1, 7):
            d = 7 - lev
            sub = Ledger(model); node_cost(sub, d, b, eta, N_w, hull=(lev > 1)); S['P07'].merge(sub, Nl)
            if d >= 2:
                b2 = child_width(d, b, eta, hull=(lev > 1)); Nl *= Brd(d); b = b2
        leaf = Ledger(model); node_cost(leaf, 0, b, eta, N_w); S['P07'].merge(leaf, Nl)
    l = S['P09']
    l.add('search', 1, D_(N_w * 2, N_w)); l.add('search', 1, G_(N_w, model)); l.add('search', 2, D_(N_w, N_w))
    l.fop('search', 1, X * 2 + 3); l.fop('search', 12 + 6, X * 2 + 4); l.cons('search', 12, X * 2 + 4)
    l.add('search', 6, M_(X + 3, X)); l.add('search', 12, A_(X + 4))
    l.fop('search', 5, X + 4)
    l.add('box', 12, A_(X + 3)); l.add('congruence', 6, M_(N_w, X)); l.add('congruence', 6, A_(N_w * 2))
    l.add('congruence', 6, D_(N_w * 2, N_w)); l.add('congruence', 6, A_(N_w))
    C_ok(S['P10'], X + 3, X)
    return {k: tot(v) for k, v in S.items()}

def small_items(model):
    """Q235 small unpriced rows given a slot here (polynomials in X = B):
    P05 (<= 6 times): hi = 6*w[m] (1 int mult by a 3-bit constant), lo + hi (1 add), F(lo + hi, 2) (two-argument construction:
         priced as one full Fraction slot at width B+4); the list [..]*6 is a container op (Delta_7).
    P13s (L31-36 status part): st == 'NONE', st != 'OK' -> 2 short string compares, priced 2 A(32).
    P15 (d4cl7 L29-31): `is None` test + tuple unpack -> 2 A(64)."""
    X = Lin(1, 0)
    P05 = pscale(padd(padd(M_(X, Lin(0, 3)), A_(X + 3)), SLOT(X + 4, model)), 6)
    P13s = pscale(A_(Lin(0, 32)), 2)
    P15 = pscale(A_(Lin(0, 64)), 2)
    return P05, P13s, P15

def gate6(): return padd(pscale(D_(Lin(1, 1), Lin(0, 3)), 6), pscale(A_(Lin(0, 3)), 6))     # in b: u_i <= b+1 bits, mod 7

def minsafe_poly(model):
    """dispatch7 L56 minsafe(u, a, D) = min over 6 v of min(a v % D, D - a v % D): 12 mult, 12 mod, 6 sub, 11 cmp;
    L57: 7*m (1 mult, 3-bit constant) + 1 eq.  Widths in b: u <= b+1, a, D <= b+4."""
    a = Lin(1, 4); u = Lin(1, 1)
    p = padd(pscale(M_(a, u), 12), pscale(D_(a + u, a), 12))
    p = padd(p, padd(pscale(A_(a), 6), pscale(A_(a), 11)))
    return padd(p, padd(M_(Lin(0, 3), a), A_(a)))

# ---------------- B5/B7 (CL6 chain6_v10, Q235 sec. 1): per gso, per fail_check, per B7 descent
def b5_station(model, m, s):
    """m rows (k = m), ambient n = m+1, entries of the basis < 2^s; returns dict of prices (integers, widths are constants)"""
    n = m + 1; P = m * (m - 1) // 2
    g = GA(m, n, s)
    Wg = max(g['D'], g['v'], g['dot'], g['mu']); Ws = g['lov']; sd = g['sdur']
    sx = ceil_div(g['env'][-1], 2)                                         # ||x||^2 = d_k <= 2^{e_k} (saturated relation lattice)
    core = P * (4 * n + 1) + 2 * m * n; cons = 2 * m + m * n + P * (n + 1)
    per_gso = padd(pscale(SLOT(Wg, model), core), padd(pscale(A_(Wg), cons + P), pscale(A_(Wg), P)))   # + D1 (CONS) + D2 (A)
    if m == 2:
        sw = 1 + ceil_div(100 * g['R0'], 158)                                # G-A5 as cited by Q235 (Q234-A00 sec. 2)
        Glll = 2 * (sw + 1)
    else:
        sw = g['swaps']                                                    # log_{4/3} prod d_j, d_j <= env_j (Q231 sec. 5)
        Glll = 5 * sw + 5
    GB5 = Glll + 4
    # site-own ops (outside gso), Q235 sec. 1.2
    S1 = padd(pscale(A_(Ws), P), padd(pscale(SLOT(Lin(0, 3), model), P), pscale(SLOT(Ws, model), P)))
    if m == 3: S1 = padd(S1, pscale(padd(SLOT(Lin(0, 3), model), pscale(SLOT(Ws, model), 4)), 2))
    else: S1 = padd(S1, padd(padd(pscale(M_(sd), 2 * n), pscale(A_(2 * sd + clog(n)), 2 * n)), A_(2 * sd + clog(n))))
    # rank_exact(m x n integer, width sd): Fraction GJ, m n constructions, <= n m + m(m-1) != tests, <= m(m-1)(2n+1) ops (E2)
    Wre = Wgj(sd, m)
    RE = padd(padd(pscale(A_(Wre), m * n), pscale(A_(Wre), n * m + m * (m - 1))), pscale(SLOT(Wre, model), m * (m - 1) * (2 * n + 1)))
    S2 = padd(padd(pscale(M_(sd, sx), m * n), pscale(A_(sd + sx + clog(n)), m * n + m)), RE)
    S2 = padd(S2, padd(pscale(SLOT(Ws, model), m + 1), padd(padd(pscale(M_(sx), n), pscale(A_(2 * sx + clog(n)), n)),
                                                       padd(SLOT(Ws, model), G_(sd, model)))))
    own34 = padd(pscale(SLOT(Ws, model), 4), padd(pscale(M_(sd), n), pscale(A_(sd + 1), n)))      # per gso call site in lll34
    perB5 = padd(padd(pscale(per_gso, GB5), pscale(S1, 2)), padd(pscale(S2, 2), pscale(own34, Glll)))
    perB7 = padd(pscale(per_gso, Glll), pscale(own34, Glll))
    rounds = 2 * sx + 3                                                    # int_kernel(x): sec. 4.2 (after round 1 signs agree; pivot halves every 2 rounds)
    IK = dict(rounds=rounds, floordiv=rounds * (n - 1), mult=rounds * (n - 1) * (n + 1), sub=rounds * (n - 1) * (n + 1),
              tests=rounds * (5 * n - 3))
    return dict(n=n, P=P, R0=g['R0'], Wg=Wg, Ws=Ws, sd=sd, sx=sx, core=core, cons=cons, sw=sw, Glll=Glll, GB5=GB5,
                per_gso=per_gso, S1=S1, S2=S2, RE=RE, Wre=Wre, own34=own34, perB5=perB5, perB7=perB7, IK=IK)

SEGS = [  # id, bucket, priced as (Q235 q235-chain-ledger.tsv order)
    ('E01', 'B_d', 'CP04 route_components N=7 entry rows (not recomputed here)'),
    ('E02', 'B_d', 'CP04 (check_Ax rank(A) per call: binding GAP stays with CP04)'),
    ('E03', 'B_d', 'CP04'), ('E04', 'B_d', 'CP04; (a) exact Fraction angle key and (b) R2 entry s -> see sec. 5'),
    ('E04z', 'B_d (alt. exit)', 'outside the rank-2 coeffmax'), ('E05', 'B_d', 'CP04 (g7 SHA binding GAP)'),
    ('E06', 'B_d', 'CP04'), ('E07', 'B_d', 'CP04; umn_v2.construct switch -> Delta_7 until CP04 re-priced'),
    ('E08', 'B_d', 'CP04'), ('L01', 'L_d', 'Q230 sec. C / ld230.out'),
    ('P01', 'C_d^LR7', 'call only (0)'), ('P02', 'C_d^LR7', 'k231 interface (d-dependent)'),
    ('P03', 'C_d^LR7', 'k237 seg P03'), ('P04', 'C_d^LR7', 'k237 seg P04 (x6)'), ('P05', 'C_d^LR7', 'k237 NEW slot (x6)'),
    ('P06', 'C_d^LR7', 'k237 seg P06 (x6)'), ('P07', 'C_d^LR7', 'k237 seg P07 (x6, node counts K4)'),
    ('P08', 'Delta_7', 'container'), ('P09', 'C_d^LR7', 'k237 seg P09'), ('P10', 'C_d^LR7', 'k237 seg P10 = C_ok(B+3, B)'),
    ('P11', 'Delta_7', 'container (dict); j % N would be 1 int mod, inside Delta_7'), ('P12', 'Delta_7', 'diagnostic (W() constructions already in P06/P07)'),
    ('P13', 'Delta_7 (L30) + C_d^LR7 (L31-36)', 'k237 NEW slot P13s = 2 A(32)'), ('P14', 'C_d^LR7', 'C_ok(b+4, b+1)'),
    ('P15', 'C_d^LR7', 'k237 NEW slot = 2 A(64)'), ('P16', 'C_d^LR7', 'C_ok(b+4, b+1)'),
    ('H01', 'Delta_7', 'diagnostic'), ('H02', 'C_d^FP1', 'k237 NEW slot Gate6 = 6 D(b+1, 3) + 6 A(3)'),
    ('H03', 'C_d^FP1', 'k231 interface (same ops as P02)'), ('H04', 'C_d^FP1', 'C_ok(3, b+1) exact widths a=1, D=7 (P10/P14 slot is an upper price)'),
    ('H05', 'Delta_7', 'diagnostic'), ('H06', 'C_d^FP1', 'Gate6 + C_d^LR7'), ('H07', 'C_d^FP1 (form B only)', '+ interface + C_ok(3, b+1)'),
    ('H08', 'Delta_7', 'driver, once per process'),
    ('C01', 'common tail', 'C_ok(b+4, b+1)'), ('C02', 'common tail (d<=3)', 'C_ok(b+4, b+1)'), ('C03', 'Delta_7', 'log formatting'),
    ('C04', 'common tail', 'C_ok(b+4, b+1)'), ('C05', 'common tail', 'k237 NEW slot minsafe 12M/12D/6A/11A + L57 1M + 1A'),
    ('C06', 'Delta_7', 'log formatting'), ('D01', 'excluded (TEST config)', 'swap218 shadow diagnostics: not in P7 (card item 6)')]

def main237():
    Bb = Lin(1, 1)
    print('== S0 segment map (Q235 q235-chain-ledger.tsv, 41 rows) -> bucket, slot')
    for (i, bk, how) in SEGS: print('  %-5s %-34s %s' % (i, bk, how))
    print('  rows: %d' % len(SEGS))
    for model in ('C2', 'V2'):
        seg = seg_compose(model)
        led, _ = compose(model)
        s = {}
        for v in seg.values(): s = padd(s, v)
        print('== S1 model %s: k231 compose split by segment (polynomials in B); sum == k231 compose total: %s' % (model, peq(s, tot(led))))
        for k in ('P03', 'P04', 'P06', 'P07', 'P09', 'P10'): print('  %s deg %d: %s' % (k, deg(seg[k]), fmt(seg[k], 'B')))
        P05, P13s, P15 = small_items(model)
        print('  P05 (new, 6 times) = %s ; P13s (new) = %s ; P15 (new) = %s' % (fmt(P05, 'B'), fmt(P13s), fmt(P15)))
        # to b
        core_b = psub(padd(s, padd(P05, padd(P13s, P15))), Bb)
        k231core_b = psub(s, Bb)
        P14 = ok_poly(model, Lin(1, 4), Bb); P16 = P14
        G6 = gate6(); C17 = ok_poly(model, Lin(0, 3), Bb); P15b = psub(P15, Bb)
        C01 = ok_poly(model, Lin(1, 4), Bb); C02 = C01; C04 = C01; C05 = minsafe_poly(model)
        T = padd(padd(C01, C02), padd(C04, C05)); T45 = padd(C01, padd(C04, C05)); Tm = C05
        print('== S2 model %s: slots in b (B <= b+1)' % model)
        print('  Gate6(b) = %s' % fmt(G6, 'b'))
        print('  C_ok(b+4, b+1) [P10 in b, P14, P16, C01, C02, C04] = %s' % fmt(P14, 'b'))
        print('  C_ok(3, b+1) [H04 cok17, exact a=1, D=7] = %s' % fmt(C17, 'b'))
        print('  C05 minsafe + L57 = %s' % fmt(C05, 'b'))
        print('  T (C01 + C02 + C04 + C05, counted once, outside coeffmax) = %s' % fmt(T, 'b'))
        print('  T_4/5 (no C02) = %s ; T without C01, C04 (if A00 keeps them in B_d) = %s' % (fmt(T45, 'b'), fmt(Tm, 'b')))
        print('  new small items in b: added to C_d^LR7 versus k231 K6: %s' % fmt(psub(padd(P05, padd(P13s, P15)), Bb), 'b'))
        Kmax = {}; KFA = {}; KFB = {}; KH = {}
        for dd in range(1, 6):
            a_d, off_d, ldv2, ldc2 = LD[dd]
            Ld = dict(enumerate(ldv2 if model == 'V2' else ldc2))
            Itf = interface(model, Lin(0, a_d), Lin(1, 1 + off_d), Bb).p['interface']
            C = padd(core_b, padd(Itf, padd(P14, P16)))
            C231 = padd(k231core_b, padd(Itf, padd(P14, P16)))
            HIT = padd(padd(G6, Itf), padd(C17, padd(P15b, P16)))
            MISS = padd(G6, C)
            MISSB = padd(MISS, padd(Itf, C17))
            FA = cmax(HIT, MISS); FB = cmax(HIT, MISSB)
            K = cmax(Ld, C); KA = cmax(Ld, FA); KB = cmax(Ld, FB); KHt = cmax(Ld, HIT)
            print('== S3 model %s d=%d' % (model, dd))
            print('  C_d^LR7(b) = %s' % fmt(C, 'b'))
            print('    minus k231 K6 value = %s' % fmt(psub_(C, C231), 'b'))
            print('  HIT_d = Gate6 + Itf_d + C_ok(3,b+1) + P15 + P16 = %s' % fmt(HIT, 'b'))
            print('  MISS_d (H06) = Gate6 + C_d^LR7 ; MISS_d^B (H07 kept) = MISS_d + Itf_d + C_ok(3,b+1)')
            print('  form A (gate => accept signed): C_d^FP1 = coeffmax(HIT, MISS) == MISS: %s ; C_d^FP1 - C_d^LR7 = %s' % (peq(FA, MISS), fmt(psub_(FA, C), 'b')))
            print('  form B (not signed):            C_d^FP1 = coeffmax(HIT, MISS^B) == MISS^B: %s ; C_d^FP1 - C_d^LR7 = %s' % (peq(FB, MISSB), fmt(psub_(FB, C), 'b')))
            print('  K_d^LR7 = coeffmax(L_d, C_d^LR7) sources b^0..: %s ; K_d^FP1(A) sources: %s ; K_d^FP1(B) sources: %s' % (src(Ld, C), src(Ld, FA), src(Ld, FB)))
            print('  HIT-only (on the FP1 domain): coeffmax(L_d, HIT_d) = %s   sources: %s' % (fmt(KHt, 'b'), src(Ld, HIT)))
            Kmax = cmax(Kmax, K); KFA = cmax(KFA, KA); KFB = cmax(KFB, KB); KH = cmax(KH, KHt)
        print('== S4 model %s: envelopes over d = 1..5 (coeffmax_d), to be added to coeffmax_d B_d (CP04) and T' % model)
        print('  K*^LR7     = %s' % fmt(Kmax, 'b'))
        print('  K*^FP1(A)  = %s' % fmt(KFA, 'b'))
        print('  K*^FP1(B)  = %s' % fmt(KFB, 'b'))
        print('  Delta(A) = K*^FP1(A) - K*^LR7 = %s' % fmt(psub_(KFA, Kmax), 'b'))
        print('  Delta(B) = K*^FP1(B) - K*^LR7 = %s' % fmt(psub_(KFB, Kmax), 'b'))
        print('  K*^HIT (FP1 domain only) = %s' % fmt(KH, 'b'))
        print('  P7^{acc,LR7}  <= coeffmax_d B_d + K*^LR7 + T  : K*^LR7 + T = %s' % fmt(padd(Kmax, T), 'b'))
        print('  P7^{acc,FP1}A <= coeffmax_d B_d + K*^FP1(A) + T : %s' % fmt(padd(KFA, T), 'b'))
        print('  P7^{acc,FP1}B <= coeffmax_d B_d + K*^FP1(B) + T : %s' % fmt(padd(KFB, T), 'b'))
        print('  max degree: %d (basis {1,b,b^2,b^3}%s)' % (deg(Kmax), ' + b^4 needed' if deg(Kmax) > 3 else ' suffices'))
        print('== S5 model %s: B5/B7 slot (CL6 chain6_v10; P6 side, not in P7)' % model)
        for (m, s, tag) in ((3, 12, 'B5/B7 m=3 (r=4) s=12'), (2, 13, 'B5/B7 m=2 (r=3) s=13')):
            r = b5_station(model, m, s)
            print('  %s: n=%d P=%d R0=%d W_gso=%d W_site=%d s_dur=%d s_x=%d core/gso=%d int cons/gso=%d (+D1 %d, +D2 %d)'
                  % (tag, r['n'], r['P'], r['R0'], r['Wg'], r['Ws'], r['sd'], r['sx'], r['core'], r['cons'], r['P'], r['P']))
            print('    sw <= %d  G_lll34 <= %d  G_B5 <= %d   price per gso = %d' % (r['sw'], r['Glll'], r['GB5'], peval(r['per_gso'], 0)))
            print('    own: signed_conditions = %d ; rel_valid = %d (of which rank_exact = %d at width %d) ; lll34 per gso site = %d'
                  % (peval(r['S1'], 0), peval(r['S2'], 0), peval(r['RE'], 0), r['Wre'], peval(r['own34'], 0)))
            print('    per fail_check (B5) <= %d   per B7 descent <= %d   (int_kernel(x) L424 apart: %s, width of U OPEN)'
                  % (peval(r['perB5'], 0), peval(r['perB7'], 0), r['IK']))
    print('== S6 c_k (G-A1 constant, erratum of Q231 sec. 5.1 text): ' + ', '.join('c_%d=%d' % (k, ck(k)) for k in (2, 3, 4, 5, 6)))
    print('== S7 B5 count check on Q235 maxima: chain6b m=3 sw=11 -> 5sw+5 = %d >= 39 measured G_lll34; 3+1+39 = %d = measured 43'
          % (5 * 11 + 5, 3 + 1 + 39))

def psub_(a, b):                                   # a - b (coefficientwise; may be negative, printed as is)
    r = dict(a)
    for k, v in b.items(): r[k] = r.get(k, 0) - v
    return {k: v for k, v in r.items() if v}


# =====================================================================================================================
# Q242 additions
# =====================================================================================================================
def pell_sw(N):
    """O1 (Pell form): lll34 with k = 2 (delta = 1) from an initial b1 with |b1|^2 <= N makes at most
    max{t : P_{t+1} <= N} swaps, P_1 = 1, P_2 = 2, P_{k+1} = 2 P_k + P_{k-1}"""
    p0, p1, t = 1, 2, 0
    while p1 <= N: p0, p1 = p1, 2 * p1 + p0; t += 1
    return t

def ik_price(model, n, sx):
    """O2: m2_first.int_kernel([x], n), one row, U = I.  l = bitlen(alpha) <= sx + ceil(log2 n); w_U <= 3l + 1 (Q240-A00 sec. 4,
    conditional PROOF); raw product q*row[piv] <= (alpha+1) 2 alpha 3^l; rounds <= 2 sx + 3.
    Per round: (5n-3) tests on x-row entries [n `!= 0` (L136) + n abs + (n-1) cmp (L139) + 2(n-1) `!= 0` (L145, L150)],
    (n-1) floordiv (L146), (n-1)(n+1) mult and (n-1)(n+1) sub (L149: one A-row + n U-rows).  After the loop: n tests (L154),
    final assert (L159-161): (n-1) kernel vectors x 1 row: n mult + n add each.  Swaps (L142) and list building: Delta_6."""
    l = sx + clog(n); wU = 3 * l + 1
    wraw = clog(2 ** (2 * l + 1) * 3 ** l)                                  # (alpha+1) 2 alpha 3^l < 2^(2l+1) 3^l
    R = 2 * sx + 3
    per_round = padd(padd(pscale(A_(sx), 5 * n - 3), pscale(D_(sx, sx), n - 1)),
                     padd(pscale(M_(sx, wU), (n - 1) * (n + 1)), pscale(A_(wraw), (n - 1) * (n + 1))))
    tail = padd(pscale(A_(sx), n), padd(pscale(M_(wU, sx), (n - 1) * n), pscale(A_(wU + sx + clog(n)), (n - 1) * n)))
    return padd(pscale(per_round, R), tail), dict(l=l, wU=wU, wraw=wraw, rounds=R)

def b5_242(model, m, s, sw_override=None):
    """B5/B7 per-call price with the Q240-A00 exact count G_B5 = 2 + [R1] + [S2 & Lv2 & R2] + G_lll34 (upper: all indicators 1),
    int_kernel(x) of L424 priced by ik_price, m = 2 swap bound by the Pell form (O1)"""
    r = b5_station(model, m, s)                                    # Q237 slot pieces (widths G-A1..A4, per-gso price, own ops)
    n = m + 1
    if m == 2:
        sw = pell_sw(2 ** r['R0'] - 1) if sw_override is None else sw_override   # |b1|^2 < 2^R0
        Glll = 2 * (sw + 1)
    else:
        sw = r['sw']; Glll = 5 * sw + 5
    IK, ikw = ik_price(model, n, r['sx'])
    own34 = r['own34']
    lll34_part = padd(pscale(r['per_gso'], Glll), pscale(own34, Glll))
    lll34_call = padd(lll34_part, IK)                               # one lll34(x) call = L424 int_kernel + loop
    # rel_valid split: precheck L438 integer part always; rank_exact when rows pass; gso + L440-441 only if R
    pre = padd(pscale(M_(r['sd'], r['sx']), m * n), pscale(A_(r['sd'] + r['sx'] + clog(n)), m * n + m))
    after = padd(pscale(SLOT(r['Ws'], model), m + 1),
                 padd(padd(pscale(M_(r['sx']), n), pscale(A_(2 * r['sx'] + clog(n)), n)), padd(SLOT(r['Ws'], model), G_(r['sd'], model))))
    rv_full = padd(padd(pre, r['RE']), padd(after, r['per_gso']))  # one rel_valid with R = 1 (incl. its gso)
    GB5 = 2 + 1 + 1 + Glll
    perB5 = padd(padd(pscale(r['per_gso'], 2), pscale(r['S1'], 2)), padd(pscale(rv_full, 2), lll34_call))
    perB7 = lll34_call
    return dict(r=r, sw=sw, Glll=Glll, GB5=GB5, IK=IK, ikw=ikw, lll34_call=lll34_call, rv_full=rv_full, perB5=perB5, perB7=perB7)

def main242_():
    Bb = Lin(1, 1)
    print('== O1 Pell swap bound for lll34 k=2: pi(N) = max{t : P_{t+1} <= N}')
    for R0 in (26, 27, 28, 30, 32):
        print('  |b1|^2 < 2^%d : sw <= %d ; conditional route 1 + (1 + ceil(100 R0/158)) = %d' % (R0, pell_sw(2 ** R0 - 1), 2 + ceil_div(100 * R0, 158)))
    for model in ('C2', 'V2'):
        print('== O2 model %s: B5/B7 per-call prices (G-A1..A4 widths at the Q230 stations; s_x <= ceil(e_k/2) as in Q237)' % model)
        for (m, s, tag) in ((3, 12, 'm=3 (r=4) s=12'), (2, 13, 'm=2 (r=3) s=13')):
            q = b5_242(model, m, s); r = q['r']
            print('  %s: s_x=%d l=%d w_U=%d raw=%d rounds<=%d ; sw<=%d G_lll34<=%d G_B5<=%d (= 2+[R1]+[S2&Lv2&R2]+G_lll34, indicators 1)'
                  % (tag, r['sx'], q['ikw']['l'], q['ikw']['wU'], q['ikw']['wraw'], q['ikw']['rounds'], q['sw'], q['Glll'], q['GB5']))
            print('    per gso = %d ; int_kernel(x) = %d ; one lll34 call (int_kernel + loop) = %d ; one rel_valid (R=1) = %d'
                  % (peval(r['per_gso'], 0), peval(q['IK'], 0), peval(q['lll34_call'], 0), peval(q['rv_full'], 0)))
            print('    per fail_check (B5) <= %d ; per B7 descent (L541) <= %d' % (peval(q['perB5'], 0), peval(q['perB7'], 0)))
            if m == 2:
                q2 = b5_242(model, m, s, sw_override=1 + 1 + ceil_div(100 * r['R0'], 158))
                print('    [conditional on the signed rank-2 G-A5 form, sw <= %d] per fail_check <= %d ; per B7 <= %d'
                      % (q2['sw'], peval(q2['perB5'], 0), peval(q2['perB7'], 0)))
        print('    int_kernel(x) as a function of s_x (n=3 / n=4): ' + '; '.join(
            's_x=%d: %d / %d' % (sx, peval(ik_price(model, 3, sx)[0], 0), peval(ik_price(model, 4, sx)[0], 0)) for sx in (8, 13, 16, 28, 39)))
    for model in ('C2', 'V2'):
        seg = seg_compose(model)
        P05, P13s, P15 = small_items(model)
        s = {}
        for v in seg.values(): s = padd(s, v)
        core_b = psub(padd(s, padd(P05, padd(P13s, P15))), Bb)
        P14 = ok_poly(model, Lin(1, 4), Bb); P16 = P14; G6 = gate6()
        C01 = ok_poly(model, Lin(1, 4), Bb); C02 = C01; C04 = C01; C05 = minsafe_poly(model)
        Td13 = padd(padd(C01, C02), padd(C04, C05)); Td45 = padd(C01, padd(C04, C05))
        Ta13 = padd(C05, C02); Ta45 = C05
        print('== O4 model %s: T_d (Q240-A00 sec. 2: C01, C04 in T_d)  dim1-3 = %s ; dim4/5 = %s' % (model, fmt(Td13, 'b'), fmt(Td45, 'b')))
        print('   alternative (C01/C04 kept in B_d): dim1-3 C05 + C02 = %s ; dim4/5 C05 = %s' % (fmt(Ta13, 'b'), fmt(Ta45, 'b')))
        print('   b^4 sources (V2 only): P06 %d ; P07 %d' % (seg['P06'].get(4, 0), seg['P07'].get(4, 0)))
        EL = {}; EF = {}
        for dd in range(1, 6):
            a_d, off_d, ldv2, ldc2 = LD[dd]
            Ld = dict(enumerate(ldv2 if model == 'V2' else ldc2))
            Itf = interface(model, Lin(0, a_d), Lin(1, 1 + off_d), Bb).p['interface']
            C = padd(core_b, padd(Itf, padd(P14, P16)))
            FA = padd(G6, C)
            Td = Td13 if dd <= 3 else Td45
            kl = padd(cmax(Ld, C), Td); kf = padd(cmax(Ld, FA), Td)
            print('   d=%d: coeffmax(L_d, C_d^LR7) + T_d = %s' % (dd, fmt(kl, 'b')))
            print('        coeffmax(L_d, C_d^FP1,A) + T_d = %s' % fmt(kf, 'b'))
            EL = cmax(EL, kl); EF = cmax(EF, kf)
        print('   envelope over d (per-d T_d inside): LR7 %s' % fmt(EL, 'b'))
        print('                                       FP1A %s' % fmt(EF, 'b'))
        print('   (P7 = coeffmax_d [B_d + coeffmax(L_d, C_d) + T_d]; B_d symbolic until the CP04 re-pricing)')

# =====================================================================================================================
# Q245 additions
# =====================================================================================================================
def q234_sw(R0): return 1 + ceil_div(100 * R0, 158)            # Q234 (signed; Q244-A00 sec. 2: applies to lll34 delta = 1 directly)
def sqrt3_sw(R0):                                              # Q244-A00 sec. 3: sw <= ceil(log_3(x0 / lambda1^2)), x0 <= 2^R0 - 1, lambda1 >= 1
    N = 2 ** R0 - 1; t = 0
    while 3 ** t < N: t += 1
    return t
def minor_sx(k, s):                                            # Q246 IDEA: |x_i| = |k x k minor| < (k 4^s)^(k/2)
    return k * s + ceil_div(k * clog(k), 2) if k > 1 else s

def b5_245(model, m, s, sw, sx):
    """split per-call costs; G_B5 = 2 + [R1] + [S2 & Lv2 & R2] + G_lll34 with all indicators 1 (upper)"""
    r = b5_station(model, m, s); n = m + 1
    Glll = 2 * (sw + 1) if m == 2 else 5 * sw + 5
    IK, ikw = ik_price(model, n, sx)
    pre = padd(pscale(M_(r['sd'], sx), m * n), pscale(A_(r['sd'] + sx + clog(n)), m * n + m))
    after = padd(pscale(SLOT(r['Ws'], model), m + 1),
                 padd(padd(pscale(M_(sx), n), pscale(A_(2 * sx + clog(n)), n)), padd(SLOT(r['Ws'], model), G_(r['sd'], model))))
    rv_own = padd(padd(pre, r['RE']), after)                   # rel_valid outside its gso (precheck, rank_exact, L440-441)
    parts = dict(
        gso=pscale(r['per_gso'], Glll + 4),                    # 2 signed_conditions + 2 rel_valid + G_lll34
        signed_own=pscale(r['S1'], 2),
        relvalid_own=pscale(rv_own, 2),
        lll34_own=pscale(r['own34'], Glll),
        int_kernel=IK)
    perB5 = {}
    for v in parts.values(): perB5 = padd(perB5, v)
    perB7 = padd(padd(pscale(r['per_gso'], Glll), parts['lll34_own']), IK)
    return dict(r=r, Glll=Glll, GB5=Glll + 4, ikw=ikw, parts=parts, perB5=perB5, perB7=perB7)

def main245():
    print('== A  swap bounds for lll34 k=2 (delta = 1) at |b1|^2 < 2^R0: Q234 (main account), sqrt3 integer form (Q244-A00 sec. 3), Pell (alternative)')
    for R0 in (26, 27, 28, 30, 32):
        print('  R0=%d: Q234 sw<=%d rounds<=%d lll34 GSO<=%d G_B5<=%d ; ceil(log_3 x0)=%d ; Pell sw<=%d'
              % (R0, q234_sw(R0), q234_sw(R0) + 1, 2 * (q234_sw(R0) + 1), 2 * (q234_sw(R0) + 1) + 4, sqrt3_sw(R0), pell_sw(2 ** R0 - 1)))
    rows = [  # (label, m, s, sw-rule, s_x rule)
        ('m=3 s=13 [main, Q246 entry]', 3, 13, 'G1', 'cons'),
        ('m=3 s=13 s_x=minor IDEA', 3, 13, 'G1', 'minor'),
        ('m=3 s=13 s_x=14 (Q246 TEST)', 3, 13, 'G1', 14),
        ('m=3 s=12 [Q242 row, superseded]', 3, 12, 'G1', 'cons'),
        ('m=2 s=13 [main, Q234 sw]', 2, 13, 'Q234', 'cons'),
        ('m=2 s=13 Pell sw [alternative]', 2, 13, 'Pell', 'cons'),
        ('m=2 s=13 Q234 sw, s_x=minor IDEA', 2, 13, 'Q234', 'minor'),
        ('m=2 s=13 Q234 sw, s_x=14 (Q246 TEST)', 2, 13, 'Q234', 14)]
    for model in ('C2', 'V2'):
        print('== B  model %s: B5 / B7 per-call upper prices, split (bit-operation units; widths G-A1..A4 at entry width s)' % model)
        for (lab, m, s, swr, sxr) in rows:
            g = GA(m, m + 1, s)
            sw = g['swaps'] if swr == 'G1' else (q234_sw(g['R0']) if swr == 'Q234' else pell_sw(2 ** g['R0'] - 1))
            sx = ceil_div(g['env'][-1], 2) if sxr == 'cons' else (minor_sx(m, s) if sxr == 'minor' else sxr)
            q = b5_245(model, m, s, sw, sx); P = q['parts']
            print('  %s: R0=%d env=%s sw<=%d G_lll34<=%d G_B5<=%d | s_x=%d l=%d w_U=%d raw=%d rounds<=%d'
                  % (lab, g['R0'], g['env'], sw, q['Glll'], q['GB5'], sx, q['ikw']['l'], q['ikw']['wU'], q['ikw']['wraw'], q['ikw']['rounds']))
            print('    per gso %d | B5 parts: gso %d, signed_conditions own %d, rel_valid own %d, lll34 own %d, int_kernel %d'
                  % (peval(q['r']['per_gso'], 0), peval(P['gso'], 0), peval(P['signed_own'], 0), peval(P['relvalid_own'], 0),
                     peval(P['lll34_own'], 0), peval(P['int_kernel'], 0)))
            print('    per fail_check (B5) <= %d ; per B7 descent (L541) <= %d' % (peval(q['perB5'], 0), peval(q['perB7'], 0)))

main245()
