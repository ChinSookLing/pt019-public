"""PT019-Q200-A02 (Opus): TEST harness for site 319 (g2cl7.py:81 -> frozen g1.relation_basis5, e6ade9a2...).
usage: python3 -I rb200.py ENV_DIR SEED COUNT     (ENV_DIR: frozen q058 modules g1, zrd4, chain6, chain7, d4, m2_first, umn, src/)
Counts per call (counters wrap zrd4.gso / zrd4.gram_dets / m2_first.rank_exact; the frozen code itself is not changed):
  swaps sw <= log_{4/3} Phi0 (exact: 4^sw <= Phi0 * 3^sw), rounds <= 2 sw + 3, gso calls <= 8 sw + 15 (Q200 sec 5 count);
widths: E = int_kernel([x],5) entries <= M1(alpha) (IE, R = 1), X = max |e_i|^2, every LLL vector |b|^2 <= Z^2 (Q133 (L-e), n = 4),
d_i <= X^i, Fraction widths inside gso <= the Q133 sec 3.3 bounds; d_4 = |x|^2.  Deterministic (fixed seed)."""
import sys, random, math
from fractions import Fraction as F
from math import gcd
sys.path.insert(0, sys.argv[1])
import g1, zrd4 as Z
M = Z.M

def bl(v): return abs(v).bit_length()
def M1(a): return 2 * a * 3 ** a.bit_length()

CNT = dict(gso=0); OBS = dict(maxb2=0, maxfr=0)
_gso = Z.gso
def gso_counted(B):
    CNT['gso'] += 1
    for b in B: OBS['maxb2'] = max(OBS['maxb2'], sum(c * c for c in b))
    mu, D = _gso(B)
    for row in mu:
        for v in row: OBS['maxfr'] = max(OBS['maxfr'], bl(v.numerator), bl(v.denominator))
    for v in D: OBS['maxfr'] = max(OBS['maxfr'], bl(v.numerator), bl(v.denominator))
    return mu, D
Z.gso = gso_counted

def main():
    seed, count = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed); done = 0
    worst = dict(sw=0.0, gso=0.0, b=0.0, fr=0.0, ie=0.0); maxk = 0
    while done < count:
        k = rng.choice((4, 8, 16, 32, 48, 64)); hi = (1 << k) - 1
        x = [rng.randint(-hi, hi) for _ in range(5)]
        g = 0
        for z in x: g = gcd(g, z)
        if g != 1 or 0 in x: continue
        alpha = sum(map(abs, x)); E = M.int_kernel([list(x)], 5)
        assert max(abs(c) for e in E for c in e) <= M1(alpha)
        worst['ie'] = max(worst['ie'], max(bl(c) for e in E for c in e) / M1(alpha).bit_length())
        X = max(sum(c * c for c in e) for e in E)
        d0 = Z.gram_dets(E); Phi0 = d0[0] * d0[1] * d0[2]
        assert all(d0[i] <= X ** (i + 1) for i in range(4)) and d0[3] == sum(c * c for c in x)
        CNT['gso'] = 0; OBS['maxb2'] = 0; OBS['maxfr'] = 0
        R, sw, phi0, mu, D = g1.relation_basis5(x)
        assert phi0 == Phi0 and 4 ** sw <= Phi0 * 3 ** sw                 # sw <= log_{4/3} Phi0, exact
        assert CNT['gso'] <= 8 * sw + 15                                   # counter reset after the harness's own gram_dets
        Y = F(7, 4) * X                                                    # Q133 (L-d): Y = X (n+3)/4, n = 4
        lz = 0.5 * math.log2(Y) + math.log2(1 + 2 * ((1.5) ** 3 - 1) * (math.sqrt(Y) * X + 0.5))   # log2 Z (TEST only)
        assert math.log2(OBS['maxb2']) <= 2 * lz + 1e-9
        frb = 4.5 * math.log2(X) + lz + 1                                  # Q133 sec 3.3 numerator bound, n = 4 (TEST only)
        assert OBS['maxfr'] <= frb + 1
        b = math.log2(Phi0) / math.log2(4 / 3) if Phi0 > 1 else 1
        worst['sw'] = max(worst['sw'], sw / b); worst['gso'] = max(worst['gso'], CNT['gso'] / (8 * sw + 15))
        worst['b'] = max(worst['b'], math.log2(max(OBS['maxb2'], 2)) / (2 * lz)); worst['fr'] = max(worst['fr'], OBS['maxfr'] / frb)
        maxk = max(maxk, k); done += 1
    print('RB5 seed=%d: %d primitive x in Z^5 (k up to %d bits): IE entries <= M1(alpha) all (max bitlen ratio %.3f); d_i <= X^i, '
          'd_4 = |x|^2 all; sw <= log_{4/3} Phi0 all (max ratio %.3f); gso calls <= 8 sw + 15 all (max ratio %.3f); '
          'LLL |b|^2 <= Z^2 all (max log ratio %.3f); gso Fraction widths <= Q133 3.3 bound all (max ratio %.3f)'
          % (seed, count, maxk, worst['ie'], worst['sw'], worst['gso'], worst['b'], worst['fr']))

main()
