"""PT019-Q207-A02 (Opus) item 2: ZR success exit -- certificate width (Lemma ZD) and the Fraction operand width beta_ZR of
chain6.zr_readout (frozen chain6.py L162-194, 53a9bfe5...) as called from g2cl7.chain_zr L97-104.
usage: python3 -I zr207.py ENV_DIR SEED COUNT        (ENV_DIR: frozen chain6, zrd4, g1, m2_first, umn, chain7, d4, g7, src/)
For random primitive x in Z^r (r = 3, 4, 5; k = bitlen |x|_inf up to 40), the frozen relation basis R (g2cl7.rel_basis: g1 for
r = 5, zrd4 for r = 3, 4) and a centre th0 with common denominator q0 placed near t* x mod Z^r (so that ZR fires often), checks
  CM  det R_J = +-x_c* for the column set J chosen by zr_readout (c* = the column not in J), and |R row|_2 <= the reduced-basis
      bound 2^(n(n-1)/4) |x|_2 (n = r - 1 >= 3, LLL delta 3/4) or (2/sqrt3) |x|_2 (n = 2, Lagrange);
  ZD  on every hit, den(t) <= 2 q0 |x|_inf, and den(t) divides q0 |x_i -/+ x_j|, q0 |x_i| or x_c* (the candidate that won);
  B   every Fraction value formed by a replica of zr_readout (same output as the frozen function, asserted) has numerator and
      denominator bit length <= beta_ZR(r, k, dq, h_theta) of the report (sec 2.4).
Deterministic (fixed seed)."""
import sys, random, itertools, math
from fractions import Fraction as F
from math import gcd, floor
sys.path.insert(0, sys.argv[1])
import chain6 as C6, zrd4 as Z, g1 as G1
M = C6.M

def bl(v):
    if isinstance(v, F): return max(abs(v.numerator).bit_length(), v.denominator.bit_length())
    return abs(v).bit_length()

def rel_basis(x): return G1.relation_basis5(x)[0] if len(x) == 5 else Z.relation_basis(x)     # g2cl7.py:80-81 verbatim

def det(Mx):
    Mx = [[F(v) for v in r] for r in Mx]; n = len(Mx); d = F(1)
    for c in range(n):
        p = next((i for i in range(c, n) if Mx[i][c] != 0), None)
        if p is None: return 0
        if p != c: Mx[c], Mx[p] = Mx[p], Mx[c]; d = -d
        d *= Mx[c][c]
        for i in range(c + 1, n):
            f = Mx[i][c] / Mx[c][c]; Mx[i] = [a - f * b for a, b in zip(Mx[i], Mx[c])]
    return d

def zr_replica(x, th0, rho, Mrel, W):
    """chain6.zr_readout verbatim (same control flow and expressions) with W(v) recording every Fraction value"""
    dot = C6.dot; r = len(x)
    target = []
    for m in Mrel:
        acc = 0
        for p, q in zip(m, th0): pq = p * q; W(pq); acc = acc + pq; W(acc)
        target.append(acc)
    J = next(J for J in itertools.combinations(range(r), r - 1) if M.rank_exact([[m[c] for c in J] for m in Mrel]) == r - 1)
    best = None; win = None
    for k in itertools.product(*[(floor(z), floor(z) + 1) for z in target]):
        aug = [[F(m[c]) for c in J] + [F(kk)] for m, kk in zip(Mrel, k)]
        for c in range(r - 1):
            p = next(i for i in range(c, r - 1) if aug[i][c] != 0); aug[c], aug[p] = aug[p], aug[c]
            for i in range(r - 1):
                if i != c and aug[i][c] != 0:
                    f = aug[i][c] / aug[c][c]; W(f)
                    for b in aug[c]: W(f * b)
                    aug[i] = [a - f * b for a, b in zip(aug[i], aug[c])]
                    for v in aug[i]: W(v)
        thk = [F(0)] * r
        for c, col in enumerate(J): thk[col] = aug[c][r - 1] / aug[c][c]; W(thk[col])
        a0 = [thk[c] - th0[c] for c in range(r)]
        for v in a0: W(v)
        cand = {F(0)}; src = {F(0): ('zero',)}
        for i, j in itertools.combinations(range(r), 2):
            for sg in (1, -1):
                den = x[i] - sg * x[j]
                if den:
                    nume = sg * a0[j] - a0[i]; W(nume); s_ = F(nume, den); W(s_)
                    if s_ not in src: src[s_] = ('pair', abs(den))
                    cand.add(s_)
        for i in range(r):
            if x[i]:
                s_ = F(-a0[i], x[i]); W(s_)
                if s_ not in src: src[s_] = ('one', abs(x[i]))
                cand.add(s_)
        for s in cand:
            vals = []
            for c in range(r):
                sx = s * x[c]; W(sx); e = a0[c] + sx; W(e); vals.append(abs(e))
            dlt = max(vals)
            if best is None or dlt < best[0]:
                th = [thk[c] + s * x[c] for c in range(r)]
                for v in th: W(v)
                best = (dlt, th); win = src[s]
    if best[0] < rho:
        th = best[1]; y = C6.ext_unit(x)
        acc = 0
        for p, q in zip(y, th): pq = p * q; W(pq); acc = acc + pq; W(acc)
        t = acc; t -= floor(t); W(t)
        for c in range(r): W(t * x[c]); W(t * x[c] - th[c])
        assert all((t * x[c] - th[c]).denominator == 1 for c in range(r))
        return t, best[0], J, win
    return None, best[0], J, win

CR = {3: 1, 4: 3, 5: 5}

def beta_zr(r, k, dq, ht):
    n = r - 1; bR = k + CR[r]; g = bR + ht + 3
    return max((3 * n - 2) * g, (r + 2) * k + n * g + dq + 8)

def main():
    seed, count = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
    hits = tot = 0; worstB = 0.0; worstD = 0.0; worstR = 0.0; winners = {}
    while tot < count:
        r = rng.choice((3, 4, 5)); k = rng.choice((3, 6, 10, 16, 24, 40)); hi = (1 << k) - 1
        x = [rng.randint(-hi, hi) for _ in range(r)]
        g = 0
        for z in x: g = gcd(g, z)
        if g != 1 or 0 in x: continue
        R = rel_basis(x); X = max(map(abs, x)); n2x = sum(z * z for z in x); n = r - 1
        for m in R:                                                  # reduced-basis row bound (squared, exact)
            nm = sum(z * z for z in m)
            if n == 2: assert 3 * nm <= 4 * n2x
            else: assert nm <= 2 ** (n * (n - 1) // 2) * n2x
            worstR = max(worstR, max(abs(z) for z in m).bit_length() - (k + CR[r]))
        q0 = rng.randint(2, 1 << rng.choice((4, 12, 24, 40))); Dstar = rng.randint(2, 1 << 20); tstar = F(rng.randint(1, Dstar - 1), Dstar)
        rho = F(1, rng.choice((50, 500, 5000)))
        th0 = []
        for c in range(r):
            e = F(rng.randint(-1000, 1000), 3000) * rho * (1 if rng.random() < 0.8 else 40)
            th0.append(F(round((tstar * x[c] + rng.randint(-3, 3) + e) * q0), q0))
        q0 = 1
        for v in th0: q0 = q0 * v.denominator // gcd(q0, v.denominator)
        Theta = max(abs(v) for v in th0); ht = max(1, math.ceil(Theta)).bit_length(); dq = q0.bit_length()
        beta = beta_zr(r, k, dq, ht); mx = [0]
        def W(v): mx[0] = max(mx[0], bl(v))
        t, dist, J, win = zr_replica(x, th0, rho, R, W)
        t0, d0 = C6.zr_readout(x, th0, rho, R)
        assert (t, dist) == (t0, d0)
        cs = [c for c in range(r) if c not in J][0]
        assert abs(det([[m[c] for c in J] for m in R])) == abs(x[cs]) != 0          # CM
        assert mx[0] <= beta, ('beta', r, k, dq, ht, mx[0], beta); worstB = max(worstB, mx[0] / beta)
        if t is not None:
            D = t.denominator; assert 0 <= t.numerator < D and D <= 2 * q0 * X                # ZD
            if win[0] == 'zero': assert abs(x[cs]) % D == 0 or (q0 * abs(x[cs])) % D == 0
            else: assert (q0 * win[1]) % D == 0
            worstD = max(worstD, D / (2 * q0 * X)); hits += 1; winners[win[0]] = winners.get(win[0], 0) + 1
        tot += 1
    print('ZR207 %s seed=%d: %d zr_readout calls (r = 3,4,5; k <= 40), replica == frozen output in all; CM det R_J = +-x_c* in all; '
          'reduced-basis row bound in all (max bitlen(row) - (k + c_r) = %d); %d hits (winning candidate kinds %s): '
          'den(t) <= 2 q0 |x|_inf and divides q0 |x_i -/+ x_j| (or q0 |x_i|) in all (max D/(2 q0 X) = %.3g); '
          'every Fraction formed <= beta_ZR (max width/beta = %.3f)'
          % (sys.version.split()[0], seed, tot, worstR, hits, dict(sorted(winners.items())), worstD, worstB))

main()
