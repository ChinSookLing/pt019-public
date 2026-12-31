"""PT019-Q225-A02 (Opus): explicit cost generator for LR7-IP (lr7ip.py 752caa21..., lr7bind6.py cbc9312b...).
Pure integer, deterministic, no input, no float:  python3 -I k225.py > k225.out   (run twice: identical SHA)

What it prints (all numbers are UPPER BOUNDS; derivations in PT019-Q225-A02.md, section numbers in brackets):
  K1  per-step width bounds  c*b + e  for d = 1..6 (b = layer width)                                         [2]
  K2  integer Gram data (t, M = tE, adj(M), Gt = t^2 adj(M)^T adj(M)), y-frame LLL swap / width bounds         [2.3]
  K3  child-layer width recursion (branch child, hull child, zlll) as linear forms in b                     [2.4]
  K4  composition over the six levels: node counts N_l and layer widths b_l = c_l*B + e_l (B = bitlen max|u|) [2.5]
  K5  per-node primitive counts x unit prices -> polynomials in B, by ledger column, two price models:
        C2 (classical: mult (w1+1)(w2+1), schoolbook div, Euclid gcd (5w+6)(w+1); Fraction op Phi_C2)  -> cubic
        V2 (project: Phi_V2(beta) = 32b^3+116b^2+148b+64 per Fraction op, gcd G0(s) = (2s+1)(s+1)^2)   -> quartic
  K6  substitution B <= 2h+7 (table branch, |x|_1 <= 21L, L <= 2^(h+1)) -> coefficient tables in h for dim 1..5,
      plus numeric values at the convention heights; standalone entry keeps B.
Ledger columns: search (solver body), interface (lr7bind6 L21-28), accept (C_ok per site), box (L193, L196 inP, L203,
L207, L325 first conjunct), congruence (L325 second conjunct, L159).  NONE enters only the interface/worst-case ledger."""

def lam(j):                       # ceil((j/2) log2 j) exactly: least L with 4^L >= j^j   (Hadamard term of a j-minor)
    if j <= 1: return 0
    L = 0
    while 4 ** L < j ** j: L += 1
    return L
def lg(n): return max(0, (n - 1).bit_length())     # ceil(log2 n), n >= 1
def binom(n, k):
    r = 1
    for i in range(k): r = r * (n - i) // (i + 1)
    return r

class Lin:                         # c*X + e with integers c, e >= 0 (X = b or B, X >= 0); max taken coefficientwise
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
    def sub(s, lin_b):             # substitute X := lin_b (a Lin in a further variable)
        return Lin(s.c * lin_b.c, s.c * lin_b.e + s.e)
    def __repr__(s): return '%d*X+%d' % (s.c, s.e)

def Hj(s, j): return s * j + lam(j)                 # width of any j-minor, entries of width s           (Lemma E1)
def Wgj(s, d): return Hj(s, d) * 3 + 1              # Fraction GJ operand width, d pivots, entries width s  (Lemma E2)
def Brd(d):                                         # Lemma BR, exact: least integer >= 2 d^1.5 (d+1) 2^((d-1)/2), + 1
    x = 1
    while x * x < 4 * d ** 3 * (d + 1) ** 2 * 2 ** (d - 1): x += 1
    return x + 1
SW = (241, 100)                                     # 1/log2(4/3) = 2.4094... <= 241/100

def ceil_div(a, b): return -((-a) // b)

# ---------------- K1/K2/K3: widths at one node, as Lin in b (layer width), dimension d >= 2; eta = box width (Lin)
def node_widths(d, b, eta):
    W = {}
    H = Hj(b, d); W['H'] = H
    W['rhs'] = b + 1                                            # lo - v0_i, hi - v0_i
    W['gj_sub'] = Wgj(b, d)                                     # rank_of / inverse of the d x d row subsets
    W['vtx'] = H + 1                                            # vertex coordinates (Cramer: num <= H+1, den <= H)
    W['vsolve'] = H * 2 + b + 2 + lg(d)                         # Minv*rhs products and partial sums
    W['inP'] = H + b + 2 + lg(d)                                # a_i . c partial sums (common den det M_S)
    # hull: rows v_k - v_0 scaled per row to integers (scale <= 2H), entries sigma = 2H + 2
    sig = H * 2 + 2; W['hull_sig'] = sig
    W['hull_gj'] = Wgj(sig, d) + H * 2                          # rank_of / nullspace on dirs (row scaling adds <= 2H)
    W['hull_A'] = Hj(sig, d)                                    # primitive integer equation rows (e-minors)
    nops = d * (d - 1) // 2                                     # int_affine column operations (r <= d-1 rows)
    W['ia'] = (W['hull_A'] + 2) * (2 ** nops)                   # each colop: |new| <= 2 max^2-ish -> width doubles +1 (crude)
    # simplex / RD: homogeneous (d+1)x(d+1) rows [1, s_i] scaled per row by den <= H
    W['rd_gj'] = Wgj(H + 1, d + 1) + H
    W['rd_lam'] = W['rd_gj'] + W['vtx'] + lg(d + 1)
    W['greedy'] = (W['vtx'] * 2 + 2) * (2 * d) + d * lg(d)      # Gram-Schmidt of vertex differences (crude)
    # E (columns s_k - s_0; column scaling Q_k <= 2H), t = lcm of the column scales, M = t E integer   (K2)
    W['E'] = H * 2 + 2
    W['t'] = H * (2 * d)                                        # t | prod Q_k
    W['M'] = W['t'] + W['vtx'] + 1
    W['adjM'] = W['M'] * (d - 1) + lam(d - 1)
    W['detM'] = W['M'] * d + lam(d)
    W['Gt'] = W['t'] * 2 + W['adjM'] * 2 + lg(d)                # Gt = t^2 adj(M)^T adj(M): integer Gram, gamma
    W['Einv_gj'] = Wgj(H * 2 + 2, d) + H * 2                    # Fraction inverse(E): column scaling adds <= 2H
    W['Einv'] = W['detM'] + W['t']                              # E^-1 = t adj(M)/det M
    W['G'] = W['Einv'] * 2 + lg(d) + 1
    gam = W['Gt']
    W['U'] = gam * d + d + lg(d) + 1                            # c-coordinates of LLL vectors (lambda_min argument)
    W['lll'] = W['G'] + (gam * d + d) * 3 + 4 * lg(d) + 8       # mu, |b*|^2, GSO vectors, ip operands (crude)
    W['cen'] = W['vtx'] * (d + 1) + lg(d + 1)
    W['babai'] = W['lll'] + W['cen'] + W['U']
    W['Ui'] = W['U'] * (d - 1) + lg(max(1, fact(d - 1)))        # adj(U^T), det = +-1
    W['phi'] = W['Ui'] + W['vtx'] + lg(d) + W['H']              # phi(vertex): num and den
    W['t_br'] = W['Ui'] + W['vtx'] + lg(d)                      # |t| bound
    W['Bsub'] = W['U'] + b + lg(d)
    W['v1'] = (b).mx(W['t_br'] + W['U'] + b + lg(d)) + 1
    return W, gam

def fact(n):
    r = 1
    for i in range(2, n + 1): r *= i
    return r

def zlll_widths(k, beta_in, nu_in, eta):
    """zlll on a rank-k integer basis (entries width beta_in) with offset width nu_in, box width eta (Lemma Z)"""
    Z = {}
    gz = beta_in * 2 + 3                                        # integer Gram entries (6 terms)
    Z['gamma'] = gz
    Z['U'] = gz * k + k + lg(max(k, 1)) + 1
    Z['beta_out'] = beta_in + (ceil_div(k - 1, 2) + 2)          # |b'| <= 2^((k-1)/2) * max input row (sqrt6 < 4)
    Z['nu_out'] = (eta).mx(nu_in, Z['beta_out'] + lg(max(k, 1)) + 1) + 2   # old offset + lattice vector (Q217 sec 3)
    Z['B2'] = Z['U'] + beta_in + lg(max(k, 1))
    Z['ops'] = (gz * k + k) * 3 + Z['beta_out'] * (2 * k) + (nu_in).mx(eta) + 12   # GSO / Babai Fraction operands (crude)
    return Z

def lll_counts(d, swaps):
    """Fraction-op count of lr7ip.lll(G), d x d Gram, with `swaps` an upper bound (Lin) on Lovasz swaps"""
    gso = d * (2 * d * d + 2 * d) + (2 * d * d + 3 * d + 1) * (d * (d - 1) // 2)
    iters = swaps * 2 + d                                       # advances <= swaps + d - 1
    per_iter = d * gso + 4 + (d - 1) * (d + 1)                  # <= d-1 size reductions with gso each + 1 gso after a swap
    return iters * per_iter + gso, iters                        # + initial gso

def inv_count(n): return n * (n + 2 * n + (n - 1) * (4 * n + 1)) + 2 * n * n
def rank_count(rows, cols): return cols * ((rows - 1) * (2 * cols + 1) + rows) + rows * cols

# ---------------- polynomials in X (dict deg -> int), price models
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
def lin(L): return P(L.e, L.c)
def cnt(c): return lin(c) if isinstance(c, Lin) else P(c)
def A_(w): return lin(w + 1)
def M_(w1, w2=None): return pmul(lin(w1 + 1), lin((w2 if w2 is not None else w1) + 1))
def D_(w1, w2): return pmul(lin(w1 + 2), lin(w2 + 1))       # schoolbook: (len q + 1)(len b + 1), len q <= w1 - w2 + 1 <= w1
def G_(w, model):
    if model == 'C2': return pmul(lin(w * 5 + 6), lin(w + 1))       # sum_i (len q_i + 1)(s+1), sum len q_i <= s + steps, steps <= 2s+3
    return pmul(lin(w * 2 + 1), pmul(lin(w + 1), lin(w + 1)))
def EG_(w, model): return pscale(G_(w, model), 3)
def F_(w, model):                                            # one Fraction operation, operands (num, den) of width <= w
    if model == 'V2':
        b = lin(w); return padd(padd(pscale(pmul(b, pmul(b, b)), 32), pscale(pmul(b, b), 116)), padd(pscale(b, 148), P(64)))
    w2 = w * 2 + 3
    return padd(padd(pscale(G_(w2, 'C2'), 2), pscale(M_(w2), 8)), pscale(A_(w2), 2))

class Ledger:
    COLS = ('search', 'interface', 'accept', 'box', 'congruence')
    def __init__(s, model): s.m = model; s.p = {c: {} for c in s.COLS}
    def add(s, col, count, price): s.p[col] = padd(s.p[col], pmul(cnt(count), price))
    def fop(s, col, count, w): s.add(col, count, F_(w, s.m))
    def total(s):
        t = {}
        for c in s.COLS: t = padd(t, s.p[c])
        return t

def C_ok(led, wa, wu):                                       # 18 mult / 12 mod / 6 sub / 14 cmp (Q221 receipts)
    led.add('accept', 18, M_(wa, wu)); led.add('accept', 12, D_(wa + wu, wa))
    led.add('accept', 6, A_(wa)); led.add('accept', 14, A_(wa + 3))

# ---------------- one search node of dimension d (worst of: branch path + hull path, summed), layer width b (Lin)
def node_cost(led, d, b, eta, N_w, hull=True):
    if d == 0:
        led.add('box', 12, A_(b)); return                     # L193
    if d == 1:                                                # L197-207
        led.fop('search', 12, b + 1); led.fop('search', 12, b + 2)   # 12 F(.,.) + max/min/ceil/floor
        led.add('box', 12, A_(b + 1))                         # L203 zero-row tests (<= 2 per row)
        led.add('search', 6, M_(b + 2, b)); led.add('search', 6, A_(b * 2 + 3))   # z = v0 + c B
        led.add('box', 12, A_(b * 2 + 3))                     # L207
        led.add('search', 1, M_(b + 2, N_w)); led.add('search', 1, D_(b + N_w + 2, N_w))
        return
    W, gam = node_widths(d, b, eta)
    nS = binom(6, d); nV = nS * 2 ** d; Br = Brd(d)
    # (a) vertices
    led.fop('search', nS * (rank_count(d, d) + inv_count(d)), W['gj_sub'])
    led.fop('search', nV * (2 * d * d - d), W['vsolve'])
    led.fop('box', nV * 6 * (2 * d + 1), W['inP'])            # L196 inP on every candidate
    led.add('search', nV, A_(W['vtx']))                       # set insertion compare (hash/eq), crude
    # (b) hull path (impossible at the root: the root polytope is the preimage of the full box under an invertible map)
    if hull: hull_cost(led, d, b, eta, N_w, W, nV)
    simplex_branch_cost(led, d, b, eta, N_w, W, gam, nV, Br)

def hull_cost(led, d, b, eta, N_w, W, nV):
    led.fop('search', d * ((nV - 1) * (2 * d + 1) + nV) + d * nV, W['hull_gj'])
    led.fop('search', d * (nV + d + (nV - 1) * (2 * d + 1)), W['hull_gj'])
    led.add('search', d * d, G_(W['hull_gj'], led.m)); led.add('search', 2 * d * d, D_(W['hull_gj'], W['hull_gj']))
    led.fop('search', d * d, W['hull_A'] + W['vtx'] + lg(d))
    nops = d * (d - 1) // 2
    led.add('search', nops, EG_(W['ia'], led.m))
    led.add('search', nops * 2 * (2 * d) * 3, M_(W['ia']))
    led.add('search', d * (d + 3), M_(W['ia'] + W['hull_A']))
    led.add('search', 6 * d * 2 + 6 * d * d * 2, M_(W['ia'] + b + lg(d)))
    zh = zlll_widths(d - 1, W['ia'] + b + lg(d), W['ia'] * 2 + b + lg(d) + 2, eta)
    zlll_cost(led, d - 1, W['ia'] + b + lg(d), zh, N_w)

def simplex_branch_cost(led, d, b, eta, N_w, W, gam, nV, Br):
    # (c) simplex
    led.fop('search', d * (nV + 1) * (d + (d - 1) * (6 * d + 1)) + d, W['greedy'])
    rd_swaps = (W['vtx'] + W['H']) * (d + 1) + lam(d + 1)
    led.fop('search', (rd_swaps + 1) * (inv_count(d + 1) + (d + 1) ** 2), W['rd_gj'])
    led.fop('search', (rd_swaps + 1) * nV * (2 * (d + 1) ** 2 + 2 * (d + 1)), W['rd_lam'])
    # (d) E, E^-1, G, LLL
    led.fop('search', d * d + inv_count(d), W['Einv_gj'])
    led.fop('search', d * d * (2 * d - 1), W['G'])
    swaps_y = ceil_lin(gam * (d * (d - 1) // 2 * SW[0]), SW[1])
    ops, iters = lll_counts(d, swaps_y)
    led.fop('search', ops, W['lll'])
    led.add('search', iters * (d - 1) * d * 2, M_(W['U']))     # integer row updates U[k] -= q U[j]
    # (e) Babai + inP(cb)
    led.fop('search', d * (d + 1) + d + d * (2 * d * d + 3 * d + 2), W['babai'])
    led.add('search', d * d * 2, M_(W['babai'] + W['U']))
    led.fop('box', 6 * (2 * d + 1), W['inP'] + W['babai'])
    # (f) branch
    led.fop('search', inv_count(d) + nV * (2 * d - 1) + 2 * d + 2 * nV + 2, W['phi'])
    led.add('search', Br * lg(Br + 1) + Br, A_(W['t_br']))
    led.add('search', (d - 1) * 6 * (2 * d - 1) + 6 * (2 * d - 1), M_(W['Bsub']))
    led.add('search', d * (2 * d + 1), M_(W['U'] + N_w)); led.add('search', d, D_(W['U'] + N_w + lg(d), N_w))
    led.add('search', Br * (6 * (2 * d + 2)), M_(W['t_br'] + W['U'] + b + lg(d)))
    led.add('search', Br * 3, M_(W['t_br'] + W['U'] + N_w))
    zb = zlll_widths(d - 1, W['Bsub'], W['v1'], eta)
    for _ in range(Br): zlll_cost(led, d - 1, W['Bsub'], zb, N_w)

def ceil_lin(L, q): return Lin(ceil_div(L.c, q), ceil_div(L.e, q))

def zlll_cost(led, k, beta_in, Z, N_w):
    if k == 0: return
    led.add('search', k * k * 6, M_(beta_in)); led.add('search', k * k * 5, A_(beta_in * 2 + 3))
    swaps = ceil_lin(Z['gamma'] * (k * (k - 1) // 2 * SW[0]), SW[1])
    ops, iters = lll_counts(k, swaps)
    led.fop('search', ops, Z['ops'])
    led.add('search', iters * (k - 1) * k * 2, M_(Z['U']))
    led.add('search', k * 6 * (2 * k - 1), M_(Z['U'] + beta_in))
    led.add('search', k * (2 * k + 1), M_(Z['U'] + N_w)); led.add('search', k, D_(Z['U'] + N_w + lg(k), N_w))
    led.fop('search', 6 * k + k * (k - 1) // 2 * (6 * 4 + 2) + 6 + k * (6 * 4 + 4), Z['ops'])
    led.add('search', 6 * k * 2 + k * 2, M_(Z['ops'] + Z['beta_out']))

def child_width(d, b, eta, hull=True):
    """K3: width of every child of a dimension-d node (branch child and, unless at the root, hull child), Lin in b"""
    W, gam = node_widths(d, b, eta)
    zb = zlll_widths(d - 1, W['Bsub'], W['v1'], eta)
    r = (zb['beta_out']).mx(zb['nu_out'], eta)
    if hull:
        zh = zlll_widths(d - 1, W['ia'] + b + lg(d), W['ia'] * 2 + b + lg(d) + 2, eta)
        r = r.mx(zh['beta_out'], zh['nu_out'])
    return r

# ---------------- K4: composition, K5: ledger
def compose(model):
    X = Lin(1, 0)                                            # the variable B (bitlen max|u|)
    eta = X + 3; N_w = X + 3                                 # box endpoints 6 w_m < N = 7 w_m < 2^(B+3)
    led = Ledger(model)
    rows = []
    # normalisation (once per solve)
    led.add('search', 6, A_(X)); led.add('search', 6, G_(X, model)); led.add('search', 6, D_(X, X)); led.add('search', 15, A_(X + 3))
    for m in range(6):                                       # full six-coordinate worst case (Q220-A00 sec 2.2, Q222-A00 sec 1)
        # lambda_basis
        led.add('search', 6, EG_(N_w, model))
        led.add('search', 6 * 12, M_(N_w)); led.add('search', 6 * 12, D_(N_w * 2, N_w)); led.add('search', 6, D_(N_w, N_w))
        led.add('congruence', 7, A_(N_w)); led.add('congruence', 1, D_(N_w, N_w))          # L159
        led.add('search', 10, M_(N_w * 6)); led.add('search', 1, A_(N_w * 6))                # prod == N**5 (L162)
        # root zlll (rank 6, entries < N, offset 0)
        Z = zlll_widths(6, N_w, Lin(0, 0), eta); zlll_cost(led, 6, N_w, Z, N_w)
        b = (Z['beta_out']).mx(Z['nu_out'], eta)
        Nl = 1
        for lev in range(1, 7):
            d = 7 - lev
            rows.append((m, lev, d, Nl, b)) if m == 0 else None
            sub = Ledger(model); node_cost(sub, d, b, eta, N_w, hull=(lev > 1))
            for c in Ledger.COLS: led.p[c] = padd(led.p[c], pscale(sub.p[c], Nl))
            if d >= 2:
                b2 = child_width(d, b, eta, hull=(lev > 1)); Nl *= Brd(d); b = b2
        leaf = Ledger(model); node_cost(leaf, 0, b, eta, N_w)            # hull-made d = 0 leaves: <= one per level-6 node
        for c in Ledger.COLS: led.p[c] = padd(led.p[c], pscale(leaf.p[c], Nl))
    # success: certificate recovery, L325, L330 (accept)
    led.add('search', 1, D_(N_w * 2, N_w)); led.add('search', 1, G_(N_w, model)); led.add('search', 2, D_(N_w, N_w))
    led.fop('search', 1, X * 2 + 3); led.fop('search', 12, X * 2 + 4)
    led.add('search', 6, M_(X + 3, X)); led.add('search', 6, G_(X + 4, model)); led.add('search', 12, D_(X + 4, X + 4))
    led.fop('search', 5, X + 4)
    led.add('box', 12, A_(X + 3)); led.add('congruence', 6, M_(N_w, X)); led.add('congruence', 6, A_(N_w * 2))
    led.add('congruence', 6, D_(N_w * 2, N_w)); led.add('congruence', 6, A_(N_w))
    C_ok(led, X + 3, X)                                                   # lr7ip:330
    return led, rows

def interface(model, hA, kx, Bw):
    """lr7bind6 L21-28 with family entry width hA, x width kx, u width Bw (Lins in the chosen variable)"""
    led = Ledger(model)
    led.add('interface', 12 + 12, A_(hA))                                 # zero-row and column tests
    led.add('interface', 15 * 2, M_(hA)); led.add('interface', 15 * 2, A_(hA * 2 + 2))  # rank-2 minors (worst: all 15)
    led.add('interface', 1, G_(kx, model))
    led.add('interface', 12, M_(hA, kx)); led.add('interface', 6, A_(Bw))
    led.add('interface', 6 + 6, A_(Bw))                                   # nonzero, list(u) != uu
    return led

def fmt(p):
    if not p: return '0'
    return ' + '.join('%d*X^%d' % (p[k], k) if k else '%d' % p[k] for k in sorted(p))
def deg(p): return max(p) if p else 0
def peval(p, x): return sum(v * x ** k for k, v in p.items())
def psub(p, L):                                               # substitute X := L.c*Y + L.e
    r = {}
    for k, v in p.items():
        term = {0: 1}
        for _ in range(k): term = pmul(term, P(L.e, L.c))
        r = padd(r, pscale(term, v))
    return r

def main():
    print('== K1 per-step widths at a node of dimension d, layer width b (as c*b+e); eta = b' )
    keys = ('H', 'vtx', 'gj_sub', 'vsolve', 'inP', 'hull_gj', 'hull_A', 'ia', 'rd_gj', 'rd_lam', 'greedy',
            'E', 't', 'M', 'Gt', 'Einv', 'G', 'U', 'lll', 'babai', 'Ui', 't_br', 'Bsub', 'v1')
    for d in range(2, 7):
        W, gam = node_widths(d, Lin(1, 0), Lin(1, 0))
        print('d=%d  Br=%d  vertex candidates<=%d  ' % (d, Brd(d), binom(6, d) * 2 ** d) +
              '  '.join('%s=%s' % (k, W[k]) for k in keys))
    print('d=1  interval node: F widths <= b+2, z <= 2b+3;  d=0: 12 comparisons at width b')
    print('== K2 RD swaps and y-frame LLL swap bounds (Lin in b); t = lcm of the column scales of E (proof device)')
    for d in range(2, 7):
        W, gam = node_widths(d, Lin(1, 0), Lin(1, 0))
        rd = (W['vtx'] + W['H']) * (d + 1) + lam(d + 1)
        sw = ceil_lin(gam * (d * (d - 1) // 2 * SW[0]), SW[1])
        print('d=%d  RD swaps <= %s   width(t) <= %s   M=tE <= %s   gamma(Gt=t^2 adj(M)^T adj(M)) <= %s   LLL swaps <= %s'
              % (d, rd, W['t'], W['M'], gam, sw))
        tp = padd(pmul(P(d - 1), G_(W['t'], 'C2')), pmul(P(2 * (d - 1)), M_(W['t'])))
        print('      price of computing t if an implementation did (d-1 lcm steps: gcd + mult + div), model C2: %s' % fmt(tp).replace('X', 'b'))
    print('== K3 child width (Lin in b) for a node of dimension d (eta = b)')
    for d in range(2, 7): print('d=%d  b_child <= %s   (branch child only: %s)' % (d, child_width(d, Lin(1, 0), Lin(1, 0)),
                                child_width(d, Lin(1, 0), Lin(1, 0), hull=False)))
    print('  root (level 1, d = 6) is full-dimensional: no hull path, branch child only')
    for model in ('C2', 'V2'):
        led, rows = compose(model)
        if model == 'C2':
            print('== K4 levels (coordinate m, level l = depth, dimension d, nodes at level, layer width in B)')
            for (m, lev, d, Nl, b) in rows: print('  level %d d=%d nodes<=%d  b_l <= %s' % (lev, d, Nl, b))
            print('  nodes per coordinate <= %d, six coordinates <= %d' % (sum(r[3] for r in rows), 6 * sum(r[3] for r in rows)))
        print('== K5 model %s: polynomials in X = B (ascending coefficients), per ledger column' % model)
        for c in Ledger.COLS: print('  %-10s deg %d: %s' % (c, deg(led.p[c]), fmt(led.p[c])))
        tot = led.total(); print('  TOTAL(solve)  deg %d: %s' % (deg(tot), fmt(tot)))
        # K6: table branch, variable h: B <= 2h+7, A entries <= h, x <= h+6, D <= 2h+10
        H_ = Lin(1, 0); Bh = Lin(2, 7)
        itf = interface(model, H_, H_ + 6, Bh)
        cd = {}
        for c in Ledger.COLS: cd[c] = psub(led.p[c], Bh)
        cd['interface'] = padd(cd['interface'], itf.p['interface'])
        acc2 = Ledger(model); C_ok(acc2, Lin(2, 10), Bh); C_ok(acc2, Lin(2, 10), Bh)   # lr7bind6:37, d4cl7:32
        cd['accept'] = padd(cd['accept'], acc2.p['accept'])
        tot_h = {}
        for c in Ledger.COLS: tot_h = padd(tot_h, cd[c])
        print('== K6 model %s: C_d^LR7 in Y = h (table branch), identical for dim 1..5; columns then total' % model)
        for c in Ledger.COLS: print('  %-10s deg %d: %s' % (c, deg(cd[c]), fmt(cd[c]).replace('X', 'h')))
        print('  C_d^LR7(h) deg %d: %s' % (deg(tot_h), fmt(tot_h).replace('X', 'h')))
        for dim, hv in ((1, 1343), (2, 1113), (3, 1060), (4, 21), (5, 21)):
            print('  dim %d  h=%d  C_d^LR7 <= %d  (~2^%d)' % (dim, hv, peval(tot_h, hv), peval(tot_h, hv).bit_length()))
        com = Ledger(model); C_ok(com, Lin(2, 10), Bh)
        print('  common, outside C_d^LR7: one C_ok(h) = %s ; threefcl7:57 + dispatch7:55 = 2 C_ok (dim 4/5), + g2cl7_v4:124 = 3 C_ok (dim 1-3)'
              % fmt(com.p['accept']).replace('X', 'h'))
        sa = interface(model, Lin(1, 0), Lin(1, 0), Lin(1, 0))
        print('  standalone entry (X = B, A and x widths <= B): interface %s' % fmt(sa.p['interface']))

main()
