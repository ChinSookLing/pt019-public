"""PT019-Q160-A02 (Opus): calculator for the lift-height constants (sec 1) and the bit-cost composition BC (sec 2-5).
All bounds are exact rationals / integers; log2 constants are replaced by rational upper bounds (RATIONAL table).
usage:  python3 -I bc160.py lift            lift-height constants and the Q139 instantiation (integer recurrence + closed form)
        python3 -I bc160.py bc              BC: per-component (count, operand bits) as forms in b = log2 max u, per-layer and
                                            per-chain totals, final polynomials P_6(b), P_7(b) (degree <= 4, exact coefficients)
        python3 -I bc160.py eval B          evaluate P_6, P_7 at b = B
        python3 -I bc160.py liftcheck FROZEN SEED N6 N7   TEST of sec 1 on frozen m2_first / g7 lifts and real kernel calls
        python3 -I bc160.py replay FROZEN F1.jsonl ...     TEST of the component counts / operand bounds on recorded calls
        python3 -I bc160.py direct FROZEN SEED N           TEST on directed relation lattices (x up to 10^30)
Model (Q159-A00 S1): integer add/sub/compare of s-bit operands <= s+1; mul/div <= (s1+1)(s2+1); Euclid gcd <= (2s+1)(s+1)^2;
one CPython Fraction operation on reduced operands with numerator/denominator bit length <= beta costs <= PHI(beta)
= 2 G(2beta+1) + 6 M(2beta+1) + 2 (2beta+2) = 32 beta^3 + 112 beta^2 + 132 beta + 52 (sec 2.2)."""
import sys
from fractions import Fraction as F

# rational upper bounds of the irrational constants (each checked against float in check_constants)
RATIONAL = dict(log2_3=F(317, 200), log2_3_2=F(117, 200), inv_log2_4_3=F(4819, 2000), log3_2=F(631, 1000),
                log2_5_4=F(33, 100), log2_5=F(2322, 1000), log2_6=F(2585, 1000))


def check_constants():
    import math
    assert math.log2(3) <= RATIONAL['log2_3'] and math.log2(1.5) <= RATIONAL['log2_3_2']
    assert 1 / math.log2(4 / 3) <= RATIONAL['inv_log2_4_3'] and math.log(2, 3) <= RATIONAL['log3_2']
    assert math.log2(1.25) <= RATIONAL['log2_5_4'] and math.log2(5) <= RATIONAL['log2_5'] and math.log2(6) <= RATIONAL['log2_6']


def lg(k):
    """integer upper bound of log2 k for an integer k >= 1"""
    return (k - 1).bit_length()


# ------------------------------------------------------------------ polynomials in b with Fraction coefficients
class P:
    def __init__(self, c): self.c = [F(x) for x in c]; self._trim()
    def _trim(self):
        while len(self.c) > 1 and self.c[-1] == 0: self.c.pop()
    @staticmethod
    def k(x): return P([x])
    def __add__(s, o):
        o = o if isinstance(o, P) else P.k(o); n = max(len(s.c), len(o.c))
        return P([(s.c[i] if i < len(s.c) else 0) + (o.c[i] if i < len(o.c) else 0) for i in range(n)])
    __radd__ = __add__
    def __mul__(s, o):
        o = o if isinstance(o, P) else P.k(o); r = [F(0)] * (len(s.c) + len(o.c) - 1)
        for i, a in enumerate(s.c):
            for j, b in enumerate(o.c): r[i + j] += a * b
        return P(r)
    __rmul__ = __mul__
    def __sub__(s, o):
        o = o if isinstance(o, P) else P.k(o); return s + o * (-1)
    def __call__(s, b): return sum(c * F(b) ** i for i, c in enumerate(s.c))
    def deg(s): return len(s.c) - 1
    def maxp(s, o):
        """coefficient-wise max: an upper bound of max(s, o) for b >= 0 when all coefficients are >= 0"""
        o = o if isinstance(o, P) else P.k(o); n = max(len(s.c), len(o.c))
        assert all(x >= 0 for x in s.c + o.c)
        return P([max(s.c[i] if i < len(s.c) else 0, o.c[i] if i < len(o.c) else 0) for i in range(n)])
    def __repr__(s): return ' + '.join('%s*b^%d' % (c, i) for i, c in enumerate(s.c))


B = P([0, 1])                       # the variable b = log2 max u (bit length of the input is <= b + 1)


def M(s1, s2): return (s1 + 1) * (s2 + 1)
def ADD(s): return s + 1
def G(s): return (2 * s + 1) * (s + 1) * (s + 1)
def PHI(beta): return 2 * G(2 * beta + 1) + 6 * M(2 * beta + 1, 2 * beta + 1) + 2 * (2 * beta + 2)


def check_phi():
    for beta in range(0, 50):
        assert PHI(beta) == 32 * beta ** 3 + 112 * beta ** 2 + 132 * beta + 52


# ------------------------------------------------------------------ sec 1: lift heights and the Q139 instantiation
def lift_consts(N):
    n = N - 1; H = 4; HN = H * (n - 1) - 1; HI = n * H - 1; alpha = (n - 1) * H + 2 * HN
    return dict(n=n, H=H, HN=HN, HI=HI, alpha=alpha)


def mu_recurrence(alpha, R):
    """integer form of Q139: a_r <= alpha mu_{r-1}, mu_r <= 2 a_r 3^bitlen(a_r) mu_{r-1}; returns [mu_1..mu_R] (exact ints)"""
    mu = 1; out = []
    for _ in range(R):
        a = alpha * mu; mu = 2 * a * 3 ** a.bit_length() * mu; out.append(mu)
    return out


def mode_lift():
    c = F(717, 200); L3 = RATIONAL['log2_3']
    for N in (6, 7):
        k = lift_consts(N); n = k['n']
        print('N=%d: n=%d speeds, H=%d, |q|<=HN=%d, height<=HI=%d (bitlen %d), row l1 alpha<=%d' % (
            N, n, k['H'], k['HN'], k['HI'], k['HI'].bit_length(), k['alpha']))
        mus = mu_recurrence(k['alpha'], n - 1)
        for R in range(1, n):
            # closed form with rational upper bounds: d <= log2 6 + (1 + log2 3) * log2 alpha, log2 alpha <= lg(alpha)
            d = RATIONAL['log2_6'] + (1 + L3) * lg(k['alpha'])
            cf = d * (c ** R - 1) / (c - 1)
            A_bits = (k['alpha'] * mus[R - 1]).bit_length()
            print('  R=%d: mu_R < 2^%d (integer recurrence); closed form log2 mu_R <= %.2f (c=717/200, d=%.4f); (Bl.U) entries < 2^%d'
                  % (R, mus[R - 1].bit_length(), float(cf), float(d), A_bits))


# ------------------------------------------------------------------ sec 3-4: components (counts and operand bounds as forms in b)
L3 = RATIONAL['log2_3']


def mu1_L(La):
    """single-row int_kernel (Q139 R=1, K2): row entries |.| <= 2^La -> U entries mu_1 <= 2 a 3^beta, beta <= La + 1:
    log2 mu_1 <= 1 + La + log2(3)(La + 1)"""
    return 1 + La + L3 * (La + 1)


def comp_int_kernel_1row(La, r):
    """K2: passes T <= 2(La+1); per pass <= (r-1) div + (r-1)(r+1) mult-sub (1 row of A plus r rows of U) on entries with
    log2 <= La + lg(r) + log2 mu_1 (A row = row . U) and quotient bits <= La + 1"""
    Lmu = mu1_L(La); Le = La + lg(r) + Lmu; T = 2 * (La + 1) + 1
    per_pass = (r - 1) * (M(Le + 1, Le + 1) + (r + 1) * (M(La + 2, Le + 1) + ADD(Le + 2)))
    final = (r - 1) * r * (M(Le + 1, La + 1) + ADD(Le + La + 2))          # kernel assertion sum(a*b)
    return T * per_pass + final, Lmu


def comp_lll(LX, nL, mL):
    """Q144 LLL on nL integer vectors in Z^mL with log2 X <= LX: counts and operand bound (sec 4.2)"""
    LY = LX + lg(nL + 3) - 2                                              # Y = X (n+3)/4
    LZ = LY + F(nL - 2, 2) * LX + (nL - 1) * RATIONAL['log2_3_2'] + 2
    beta0 = F(3 * nL - 3, 2) * LX + LZ + 1                                # stored values (Q144 table), bit length
    beta0 = beta0.maxp((2 * nL - 2) * LX + 3) if isinstance(beta0, P) else max(beta0, (2 * nL - 2) * LX + 3)
    beta = 2 * beta0 + 2                                                  # operands incl. one-op transients
    swaps = F(nL * (nL - 1), 2) * LX * RATIONAL['inv_log2_4_3']
    rounds = 2 * swaps + nL - 1
    gso_ops = F(nL * (nL - 1), 2) * (4 * mL + 1) + 2 * nL * mL
    gso_calls = rounds * nL + 4                                           # + gram_dets, is_lll, (g1) gram_dets, slack
    frac_ops = gso_calls * gso_ops + rounds * (3 * nL + 6) + nL
    int_ops = rounds * nL * mL * (M(LZ + 1, LZ + 1) + ADD(2 * LZ + 2))     # b_k - q b_j on integers
    LR = F(1, 2) * LY + 1                                                 # output vectors ||b||^2 <= Y
    return frac_ops * PHI(beta) + int_ops, LR, frac_ops, beta


def comp_lagrange(LN0, r=3):
    """Q144 LN + LG1: rounds <= 2 log_3 S0 + 2 <= 2 log3(2) LN0 + 2; per round 15 integer mults on coordinates
    <= (LN0 + log2(5/4))/2 bits (sums <= LN0 + 3), 3 Fraction ops (construct, + 1/2, floor) with beta <= LN0 + 3"""
    rounds = 2 * RATIONAL['log3_2'] * LN0 + 3
    Lc = F(1, 2) * (LN0 + RATIONAL['log2_5_4']) + 1
    per = 15 * M(Lc + 1, Lc + 1) + 15 * ADD(2 * Lc + 4) + 3 * PHI(LN0 + 3)
    final = 9 * M(Lc + 1, Lc + 1) + 3 * PHI(LN0 + 3)
    return rounds * per + final, F(1, 2) * (LN0 + RATIONAL['log2_5_4']) + 1, rounds * 3 + 3, LN0 + 3


def comp_gj(Lh, rows, cols, order):
    """Q144 GJ (column pivoting, no scaling) on an integer rows x cols matrix whose row norms are <= 2^Lh; minors of order <=
    order are <= H = 2^(order*Lh); stored <= H^2, factor <= H^3, transient <= 2H^4 -> operand bits <= 4 order Lh + 2"""
    beta = 4 * order * Lh + 2
    piv = min(rows, cols)
    ops = piv * (rows - 1) * (2 * cols + 1) + piv
    return ops * PHI(beta), beta


def comp_zr(r, LR, Lx, LD0, LW, Lrho):
    """zr_readout (Q144 GJ + PL + Z1): target, J selection, 2^(r-1) cosets, candidates, final read; operand bounds sec 4.3"""
    Lth = LD0 + LW                                                         # theta0 = t w, |t| < 1, den D0
    LK = LR + LW + lg(r) + 1                                               # |k_i| <= ||m_i||_1 W + 1
    Lh = LR.maxp(LK) + 1 + lg(r) if isinstance(LR, P) else max(LR, LK) + 1 + lg(r)
    gj_coset, bGJ = comp_gj(Lh, r - 1, r, r - 1)
    LH = (r - 1) * Lh
    b_a0 = Lx + LD0 + LH + LW + 2
    b_s = 2 * Lx + LD0 + LH + LW + 5
    b_c = b_s + Lx + 3
    cand = r * r + 1
    coset = gj_coset + (r - 1) * PHI(bGJ) + r * PHI(b_a0) + (r * (r - 1) * 3 + 2 * r) * PHI(b_s) + cand * 6 * r * PHI(b_c)
    target = (r - 1) * 2 * r * PHI(LR + Lth + lg(r) + 1) + 2 * (r - 1) * PHI(LR + Lth + lg(r) + 1)
    jsel, _ = comp_gj(LR + lg(r), r - 1, r - 1, r - 1)
    Ly = (r - 1) * (Lx + 1)                                                # ext_unit output (Q149)
    final = PHI(b_c + Lrho) + (2 * r + 2) * PHI(Ly + b_c + lg(r) + 3) + 3 * r * PHI(Ly + b_c + Lx + lg(r) + 4)
    cost = (2 ** (r - 1)) * coset + target + r * jsel + final
    fops = ((2 ** (r - 1)) * ((r - 1) * (r - 2) * (2 * r + 1) + (r - 1) + (r - 1) + r + (r * (r - 1) * 3 + 2 * r) + cand * 6 * r)
            + (r - 1) * 2 * r + 2 * (r - 1) + r * ((r - 1) * (r - 2) * (2 * r - 1) + (r - 1)) + 1 + (2 * r + 2) + 3 * r)
    betas = [bGJ, b_a0, b_s, b_c, LR + Lth + lg(r) + 1, b_c + Lrho, Ly + b_c + Lx + lg(r) + 4, 4 * (r - 1) * (LR + lg(r)) + 2]
    return cost, fops, betas


def comp_ext_unit(r, Lx):
    """Q149 ext_unit: per coordinate <= 2(Lx+1)+1 iterations, each 1 div + 4 mult-sub on <= Lx+2 bit numbers; y update r mults"""
    Ly = (r - 1) * (Lx + 1)
    it = 2 * (Lx + 1) + 1
    per_coord = it * (M(Lx + 2, Lx + 2) + 4 * (M(Lx + 2, Lx + 2) + ADD(2 * Lx + 5))) + r * (M(Lx + 2, Ly + 1) + ADD(Ly + Lx + 3))
    return r * per_coord + r * M(Ly + 1, Lx + 1)


def comp_centre(N, r, La, chain):
    """umn_r / umn_r7 (sec 4.1): m, single-row kernel of m, tau loop, v, centre time (F5-INT / A49 cost excluded: rows 6.4/A1-A5),
    theta0 and the umn safety assertion; returns cost and (LW, LV, LD0)"""
    n = N - 1; tmax = (5 if N == 6 else 6) * (r - 2)
    Lm = La + 1
    cost_k, Lmu = comp_int_kernel_1row(Lm, r)
    LW = Lmu + (r - 2) * lg(max(tmax, 1)) + lg(r - 1) + 1
    tau_loop = (tmax + 1) * (r * (r - 1) * (M(Lmu + 1, (r - 2) * lg(max(tmax, 1)) + 1) + ADD(LW + 1))
                             + n * r * (M(La + 1, LW + 1) + ADD(La + LW + lg(r) + 2)))
    LV = La + LW + lg(r)
    if N == 6:
        LD0 = LV + RATIONAL['log2_5']                                       # Q157 sec 1: D0 <= 5V
    else:                                                                   # Q157 sec 2, all branches (plane-low under Q075/Q087)
        LD0 = (2 * LV + 12).maxp(LV + 60) if isinstance(LV, P) else max(2 * LV + 12, LV + 60)
    Lth = LD0 + LW
    theta = r * PHI(Lth + 1)
    sel = comp_f5int(LV, LD0) if N == 6 else comp_a49_plane(LV)
    Lrho = La + lg(r) + 6
    safety = n * (2 * r + 8) * PHI(Lth + La + lg(r) + Lrho + 3)
    return cost_k + tau_loop + theta + safety + sel, LW, LV, LD0, Lrho


def comp_f5int(LV, LD0):
    """F5-INT (f5int.py 8ac56bce..., sec 4.5): <= 4 values of <= LV bits. Integer part: gcds / modular inverses (Euclid)
    <= 40 G(LV+1), v5 <= LV iterations (mod/div by 5), <= 200 further mult/div; Fraction part: S3, theta, alpha_step
    (<= 5 tries x <= 4 speeds x <= 8 ops), in_arc, final F(a, d): <= 400 ops with operands <= LV + LD0 + 6 bits"""
    ints = 40 * G(LV + 1) + (LV + 1) * M(LV + 1, 3) + 200 * M(LV + 2, LV + 2)
    return ints + 400 * PHI(LV + LD0 + 6)


def comp_a49_plane(LV):
    """A4/A5 poly45 part of the A49 plane branches (sec 4.6), counted for every CL7 centre (upper bound):
    polygons: clips <= 2T (plane-middle T <= 3,634,866; plane-low T <= 2,751,201,114 under Q075/Q087), <= 160 Fraction ops per
    clip on operands <= 16 Lv + 24 bits, Lv = log2 Lambda + 1 (Lambda <= 1000 / 254,820); rule: <= Npoly (middle <= T, low
    <= 5,145,634) scans x 80 ops with operands <= Lab + Lv + 3, hit <= 24 ops <= 2 Lab + 6 Lv + 12; egcd(a, b) <= 2 Lab + 5
    steps; |a| + |b| <= 2.64 ||U||, ||U|| <= sqrt5 (V + 5) -> Lab <= LV + 4"""
    Lab = LV + 4
    tot = None
    for T, scan, lam in ((3634866, 3634866, 1000), (2751201114, 5145634, 254820)):
        Lv = lg(lam) + 1
        poly = 2 * T * 160 * PHI(16 * Lv + 24)
        rule = scan * 80 * PHI(Lab + Lv + 3) + 24 * PHI(2 * Lab + 6 * Lv + 12)
        eg = (2 * Lab + 5) * 5 * M(Lab + 2, Lab + 2)
        c = poly + rule + eg
        tot = c if tot is None else tot.maxp(c) if isinstance(tot, P) else max(tot, c)
    return tot


def comp_c3(N, r, La, Lx, LR, Lu):
    """C3 descent (sec 4.4): failure_ok, gcd of b1, B = int_kernel([b1], r), A' = A Bm, x' = solve(A', u) (GJ) and rank check"""
    n = N - 1
    fail = 6 * PHI(2 * LR + lg(r) + 12)
    gcdc = r * G(LR + 1)
    ck, Lmub = comp_int_kernel_1row(LR, r)
    La2 = La + Lmub + lg(r)
    prod = n * (r - 1) * r * (M(La + 1, Lmub + 1) + ADD(La2 + 1))
    Lh = (La2.maxp(Lu) if isinstance(La2, P) else max(La2, Lu)) + 1 + lg(r)
    solve, _ = comp_gj(Lh, n, r, r)
    rank, _ = comp_gj(La2 + lg(r), n, r - 1, r - 1)
    check = n * (r - 1) * (M(La2 + 1, Lx + 1) + ADD(La2 + Lx + 2))
    # x' = Bm_J^{-1} x_J with |det Bm_J| = |(b1)_{c*}| >= 1 (Pluecker): log2|x'| <= Lx + lg((r-1)!) + (r-2) log2 mu_1(b1)
    import math
    Lx2 = Lx + lg(math.factorial(r - 1)) + (r - 2) * Lmub
    return fail + gcdc + ck + prod + solve + rank + check, La2, Lx2


def layer(N, r, La, Lx, Lu):
    """one ZR layer at rank r: centre, relation basis, readout, ext_unit (on hit), C3 (on failure) -- all counted (upper bound)"""
    cc, LW, LV, LD0, Lrho = comp_centre(N, r, La, 'CL%d' % N)
    ck, Lmux = comp_int_kernel_1row(Lx, r)
    LX = 2 * Lmux + lg(r)
    if r >= 4:
        cb, LR, _, _ = comp_lll(LX, r - 1, r)
    else:
        cb, LR, _, _ = comp_lagrange(LX, 3)
    rk, _ = comp_gj(LR + lg(r), r - 1, r, r - 1)                           # relation_basis rank check
    cz, _, _ = comp_zr(r, LR, Lx, LD0, LW, Lrho)
    ce = comp_ext_unit(r, Lx)
    c3, La2, Lx2 = comp_c3(N, r, La, Lx, LR, Lu)
    parts = dict(centre=cc, kernel_x=ck, basis=cb + rk, zr=cz, ext_unit=ce, c3=c3)
    return parts, La2, Lx2, dict(LW=LW, LV=LV, LD0=LD0, LR=LR, LX=LX)


def chain(N, R):
    """top family from R lift rows (r0 = n - R), x from solve(A, u) by Cramer, then layers r0 .. 3"""
    import math
    k = lift_consts(N); n = k['n']; r0 = n - R
    mu = mu_recurrence(k['alpha'], R)[-1]
    La = F(mu.bit_length())                                                # A entries = U columns of int_kernel(Bl)
    Lu = B
    Lx = Lu + lg(math.factorial(r0)) + (r0 - 1) * La                       # Cramer on an r0 x r0 nonsingular block
    entry_solve, _ = comp_gj((La.maxp(Lu) if isinstance(La, P) else Lu + La) + 1 + lg(r0), n, r0 + 1, r0)
    total = P.k(0) + entry_solve; rows = []
    for r in range(r0, 2, -1):
        parts, La2, Lx2, info = layer(N, r, P.k(La) if not isinstance(La, P) else La, Lx, Lu)
        sub = sum(parts.values(), P.k(0)); total = total + sub
        rows.append((r, parts, info, La, Lx)); La, Lx = La2, Lx2
    return total, rows, r0


def mode_bc():
    check_constants(); check_phi()
    print('PHI(beta) = 32 beta^3 + 112 beta^2 + 132 beta + 52 (checked for beta < 50)')
    for N in (6, 7):
        n = N - 1; worst = None
        for R in range(1, n - 2 + 1):
            if n - R < 3: continue
            tot, rows, r0 = chain(N, R)
            print('N=%d, dim L=R=%d (top rank r0=%d): total degree %d' % (N, R, r0, tot.deg()))
            for r, parts, info, La, Lx in rows:
                print('   layer r=%d: log2|A| <= %s ; log2|x| <= %s' % (r, fmt(La), fmt(Lx)))
                for kname, v in parts.items(): print('      %-9s deg %d, value at b=64: %.3e' % (kname, v.deg(), float(v(64))))
            print('   P_N,R(b) =', fmtp(tot))
            worst = tot if worst is None else worst.maxp(tot)
        print('P_%d(b) (coefficient-wise max over dim L) =' % N, fmtp(worst))
        import math
        print('   integer ceilings of the coefficients (b^0..b^%d): %s' % (worst.deg(), [math.ceil(c) for c in worst.c]))
        for bb in (32, 64, 128, 1024): print('   P_%d(%d) = %.4e bit operations' % (N, bb, float(worst(bb))))


def fmt(x):
    return fmtp(x) if isinstance(x, P) else str(x)


def fmtp(p):
    return ' + '.join('%.6g b^%d' % (float(c), i) for i, c in enumerate(p.c))


def mode_eval(bb):
    for N in (6, 7):
        worst = None
        for R in range(1, N - 1):
            if N - 1 - R < 3: continue
            tot, _, _ = chain(N, R); worst = tot if worst is None else worst.maxp(tot)
        print('P_%d(%s) = %.6e' % (N, bb, float(worst(int(bb)))))




# ------------------------------------------------------------------ TEST modes
FROZEN_SHA = {'m2_first.py': 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39',
              'g7.py': 'da32a0a335ac85c0a1edcb359d5aa8f790ea88025c9e4086da124216fd2730fa',
              'zrd4.py': '175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011',
              'chain6.py': '53a9bfe5f5f84002ddd18441003223fac82f84d6566487e05f00cbe675cf5c53'}


def load_frozen(d):
    import hashlib, os
    for f, h in FROZEN_SHA.items():
        assert hashlib.sha256(open(os.path.join(d, f), 'rb').read()).hexdigest() == h, f
    sys.path.insert(0, d)
    import m2_first, g7, zrd4, chain6
    return m2_first, g7, zrd4, chain6


def mode_liftcheck(frozen, seed, n6, n7):
    """lift-height lemma on frozen lifts (m2_first L102, g7 L53) and the Q139 instantiation on the real multi-row calls"""
    import random
    M2, G7, Z, C6 = load_frozen(frozen); rng = random.Random(seed); st = {}
    for N, mod, cnt in ((6, M2, n6), (7, G7, n7)):
        k = lift_consts(N); n = k['n']; done = 0; mus = mu_recurrence(k['alpha'], n - 1)
        while done < cnt:
            r = rng.randint(2, n - 1)
            A0 = [[rng.randint(0, 3) for _ in range(r)] for _ in range(n)]
            x0 = [rng.randint(60, 1500) for _ in range(r)]
            u = sorted(sum(a * b for a, b in zip(row, x0)) for row in A0)
            if u[0] <= 0 or len(set(u)) < n: continue
            lv = list(mod.lifts(u))
            if not lv: continue
            done += 1
            for h in lv:
                assert max(map(abs, h)) <= k['HI'] and abs(h[-1]) <= k['HN'] and sum(map(abs, h)) <= k['alpha'], ('lift', N, u, h)
                st['N%d_maxheight' % N] = max(st.get('N%d_maxheight' % N, 0), max(map(abs, h)))
                st['N%d_maxl1' % N] = max(st.get('N%d_maxl1' % N, 0), sum(map(abs, h)))
            Bl = mod.basis_rows(lv); m = n
            for rows in (Bl, Bl[:3], Bl[:4]):
                if not rows: continue
                ker = mod.int_kernel([list(x) for x in rows], m)
                R = len(rows); mu = max([abs(v) for z in ker for v in z] + [1])
                assert mu <= mus[R - 1], ('Q139 instantiation', N, R, mu)
                key = 'N%d_R%d_maxmu_bits' % (N, R)
                st[key] = max(st.get(key, 0), mu.bit_length())
            st['N%d_inputs' % N] = done
    for kk in sorted(st): print('  %-28s %s' % (kk, st[kk]))
    print('LIFTCHECK: heights <= HI, |q| <= HN, row l1 <= alpha, kernel mu <= integer recurrence: VIOLATIONS 0')


class FracCounter:
    """counts CPython Fraction operations and the largest operand bit length (numerator or denominator) while active"""
    NAMES = ['__add__', '__radd__', '__sub__', '__rsub__', '__mul__', '__rmul__', '__truediv__', '__rtruediv__',
             '__lt__', '__le__', '__gt__', '__ge__', '__floor__', '__ceil__', '__abs__', '__neg__', '__eq__', '__round__']

    def __init__(self):
        import fractions
        self.Fr = fractions.Fraction; self.ops = 0; self.bits = 0; self.saved = {}

    def _b(self, x):
        if isinstance(x, self.Fr): return max(abs(x._numerator).bit_length(), x._denominator.bit_length())
        if isinstance(x, int): return abs(x).bit_length()
        return 0

    def __enter__(self):
        me = self
        for nm in self.NAMES:
            f = getattr(self.Fr, nm); self.saved[nm] = f
            def w(a, *rest, _f=f):
                me.ops += 1; me.bits = max(me.bits, me._b(a), *(me._b(x) for x in rest)); return _f(a, *rest)
            setattr(self.Fr, nm, w)
        onew = self.Fr.__new__; self.saved['__new__'] = onew
        def new(cls, *a, **k):
            if len(a) == 2: me.ops += 1; me.bits = max(me.bits, me._b(a[0]), me._b(a[1]))
            return onew(cls, *a, **k)
        self.Fr.__new__ = new
        return self

    def __exit__(self, *e):
        for nm, f in self.saved.items(): setattr(self.Fr, nm, f)


def mode_replay(frozen, *paths):
    """per-call TEST of the component bounds (Fraction op count and operand bit length) on recorded frozen calls (Q133 JSONL)"""
    import json
    M2, G7, Z, C6 = load_frozen(frozen); st = {}
    def lg2(v): return F(max(abs(v), 1).bit_length())
    for path in paths:
        for ln in open(path):
            d = json.loads(ln); fn = d['fn']
            if fn == 'lll':
                Bm = d['B']; X = max(sum(c * c for c in b) for b in Bm)
                _, _, fops, beta = comp_lll(lg2(X), len(Bm), len(Bm[0]))
                with FracCounter() as fc: Z.lll(Bm)
            elif fn == 'lagrange':
                N0 = max(sum(c * c for c in d['b1']), sum(c * c for c in d['b2']))
                _, _, fops, beta = comp_lagrange(lg2(N0))
                with FracCounter() as fc: Z.lagrange(d['b1'], d['b2'])
            elif fn == 'zr':
                x = d['x']; th0 = [F(a, b) for a, b in d['th0']]; rho = F(*d['rho']); R = d['Mrel']; r = len(x)
                from math import lcm, ceil
                D0 = 1
                for t in th0: D0 = lcm(D0, t.denominator)
                LW = lg2(ceil(max(abs(t) for t in th0)))
                _, fops, betas = comp_zr(r, lg2(max(abs(v) for row in R for v in row)), lg2(max(map(abs, x))), lg2(D0), LW,
                                         lg2(rho.denominator))
                beta = max(betas)
                with FracCounter() as fc: C6.zr_readout(x, th0, rho, R)
            else:
                continue
            assert fc.ops <= fops, (fn, fc.ops, float(fops))
            assert fc.bits <= beta, (fn, fc.bits, float(beta))
            k = fn; st[k + '_calls'] = st.get(k + '_calls', 0) + 1
            st[k + '_max_ops_ratio'] = max(st.get(k + '_max_ops_ratio', 0), fc.ops / float(fops))
            st[k + '_max_bits_ratio'] = max(st.get(k + '_max_bits_ratio', 0), fc.bits / float(beta))
            st[k + '_max_ops'] = max(st.get(k + '_max_ops', 0), fc.ops); st[k + '_max_bits'] = max(st.get(k + '_max_bits', 0), fc.bits)
    for kk in sorted(st): print('  %-28s %s' % (kk, round(st[kk], 4) if isinstance(st[kk], float) else st[kk]))
    print('REPLAY: Fraction op count <= bound and operand bit length <= bound on every recorded call: VIOLATIONS 0')


def mode_direct(frozen, seed, N):
    """directed TEST: random primitive x (r = 3, 4, 5; up to 10^30) -> frozen single-row int_kernel -> frozen lll / lagrange
    under the Fraction counter; per call the count / operand bounds of comp_lll, comp_lagrange and the K2 kernel bound"""
    import random
    from math import gcd
    M2, G7, Z, C6 = load_frozen(frozen); rng = random.Random(seed); st = {}
    def lg2(v): return F(max(abs(v), 1).bit_length())
    done = 0
    while done < N:
        r = rng.choice([3, 4, 5]); e = 10 ** rng.randint(1, 30); x = [rng.randint(-e, e) for _ in range(r)]
        g = 0
        for v in x: g = gcd(g, v)
        if g != 1 or 0 in x: continue
        E = M2.int_kernel([x], r)
        Lmu = mu1_L(lg2(max(map(abs, x))))
        assert max(abs(v) for z in E for v in z).bit_length() <= Lmu + 1, 'K2 / Q139 R=1'
        X = max(sum(c * c for c in z) for z in E)
        if r == 3:
            _, _, fops, beta = comp_lagrange(lg2(X))
            with FracCounter() as fc: Z.lagrange(*E)
            k = 'lagrange'
        else:
            _, _, fops, beta = comp_lll(lg2(X), len(E), r)
            with FracCounter() as fc: Z.lll(E)
            k = 'lll_r%d' % r
        assert fc.ops <= fops and fc.bits <= beta, (k, fc.ops, float(fops), fc.bits, float(beta))
        st[k + '_calls'] = st.get(k + '_calls', 0) + 1
        st[k + '_max_ops_ratio'] = max(st.get(k + '_max_ops_ratio', 0), fc.ops / float(fops))
        st[k + '_max_bits_ratio'] = max(st.get(k + '_max_bits_ratio', 0), fc.bits / float(beta))
        st[k + '_max_bits'] = max(st.get(k + '_max_bits', 0), fc.bits)
        done += 1
    for kk in sorted(st): print('  %-28s %s' % (kk, round(st[kk], 4) if isinstance(st[kk], float) else st[kk]))
    print('DIRECT: K2 kernel bits, Fraction op count and operand bits within bounds on every call: VIOLATIONS 0')


if __name__ == '__main__':
    a = sys.argv[1:]
    {'lift': lambda: mode_lift(), 'bc': lambda: mode_bc(), 'eval': lambda: mode_eval(a[1]),
     'liftcheck': lambda: mode_liftcheck(a[1], int(a[2]), int(a[3]), int(a[4])),
     'replay': lambda: mode_replay(a[1], *a[2:]), 'direct': lambda: mode_direct(a[1], int(a[2]), int(a[3]))}[a[0]]()
