"""PT019-Q231-A02 (Opus): explicit cost generator for LR7-IP, revision of k225.py (Q225-A02) per Q227-A00 sec. 6 (G1-G4)
and Q230-A03 (Hesper: line audit, L_d basis, R2/B5/B7 GSO slots).  Pure integer, deterministic, no input, no float:
    python3 -I k231.py > k231.out      (run twice: identical SHA)
Sources priced: lr7ip.py 752caa21..., lr7bind6.py cbc9312b... (cl7chain_v6-lr7 candidate, Q218/Q220); zrd4.py 175ab6d4...
Sections of the output:
  GA   R2/B5/B7 GSO/LLL/Lagrange slots (Q230 sec. A.4, G-A1..G-A5): explicit widths per locked station (k, m, s)
  K1   per-node width table d = 2..6 (c*b + e), with the G2 denominator-clearing rule applied per call
  K2   G1-corrected LLL swap bounds (prefix determinants j*gamma + lambda_j), RD swaps, t, M = tE, Gt
  K3   child widths;  K4  levels, node counts, layer widths in B;  root zlll numeric widths
  K5   ledger polynomials in B (search / interface / accept / box / congruence; FOP, construction, hash, integer items)
       under C2 (quadratic primitives, full Phi_C2 slot of G4) and V2 (project Phi_V2 slot)
  K6   alignment with the LR2-SQ L_d basis {1, b, b^2, b^3} (Q230 sec. C): B <= b + 1, per dim d = 1..5, and the
       coefficientwise coeffmax(L_d, C_d^LR7) (TEST arithmetic; P7^{acc,LR7} stays OPEN)."""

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

def main():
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

main()
