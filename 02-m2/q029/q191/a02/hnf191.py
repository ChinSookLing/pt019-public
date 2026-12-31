"""PT019-Q191-A02: TEST of Lemma HNF2-B (sec 2) on the frozen g7.hnf2 / g7.int_kernel (g7.py da32a0a3...).
Random independent quadruples of CL7 lifts h in V (|h_l| <= 4 (l != i, 6), |h_i - h_6| <= 4, |h_6| <= 19; checked with g7.in_V),
ordered by the basis_rows key; Hb = hnf2(int_kernel(B, 6)).  Checks per sample:
  (E) echelon: pivot columns c1 < c2, d1 = H1[c1] > 0, d2 = H2[c2] > 0, H2[j] = 0 for j < c2, 0 <= H1[c2] < d2;
  (P) |p|_2^2 = sum of squared 2x2 minors of Hb divides det Gram(B) with a square quotient (index^2), so
      P := max|minor| <= |p|_2 <= sqrt(det Gram(B)) <= prod |h|_2 <= 954^2;
  (B) |H2[j]| <= P/d1;  |H1[j]| <= P/d2 (j < c2);  H1[c2] < d2 <= P;  |H1[j]| <= P/d2 + P/d1 (j > c2);  max entry < 2P.
Half the samples are biased to extreme lifts (|h_6| = 19, |h_i| = 23).  usage: python3 -I hnf191.py FROZDIR SEED COUNT"""
import sys, os, random, itertools, math
from fractions import Fraction as F
sys.path.insert(0, sys.argv[1]); import g7
rng = random.Random(int(sys.argv[2])); COUNT = int(sys.argv[3])

def lift(extreme):
    while True:
        i = rng.randrange(5); h = [rng.randint(-4, 4) for _ in range(6)]
        h[5] = rng.choice([-19, 19]) if extreme else rng.randint(-19, 19)
        h[i] = h[5] + (rng.choice([-4, 4]) * (1 if h[5] > 0 else -1) * -1 if extreme else rng.randint(-4, 4))
        h = tuple(h)
        if g7.in_V(h): return h

def det_int(M):
    return g7.det(M)

worst = dict(P_over_954sq=0.0, entry_over_2P=0.0, maxentry=0, maxP=0); n = 0
while n < COUNT:
    ex = n % 2 == 1
    B = sorted({lift(ex) for _ in range(4)}, key=lambda h: (max(map(abs, h)), h))
    if len(B) != 4 or g7.rank(B) != 4: continue
    n += 1
    ker = g7.int_kernel(B, 6); Hb = g7.hnf2(ker); H1, H2 = Hb
    c1 = next(j for j in range(6) if H1[j]); c2 = next(j for j in range(6) if H2[j]); d1, d2 = H1[c1], H2[c2]
    assert c1 < c2 and d1 > 0 and d2 > 0 and all(H1[j] == 0 for j in range(c1)) and all(H2[j] == 0 for j in range(c2)) and 0 <= H1[c2] < d2
    minors = [H1[a] * H2[b] - H1[b] * H2[a] for a, b in itertools.combinations(range(6), 2)]
    p2 = sum(m * m for m in minors); G = det_int([[sum(x * y for x, y in zip(r, s)) for s in B] for r in B])
    assert G % p2 == 0 and math.isqrt(G // p2) ** 2 == G // p2, 'index^2'
    P = max(map(abs, minors)); assert P * P <= p2 <= G <= 954 ** 4
    for j in range(6):
        assert abs(H2[j]) * d1 <= P
        if j < c2: assert abs(H1[j]) * d2 <= P
        elif j == c2: assert H1[j] < d2 <= P
        else: assert F(abs(H1[j])) <= F(P, d2) + F(P, d1)
    me = max(abs(z) for r in Hb for z in r); assert me < 2 * P
    worst['P_over_954sq'] = max(worst['P_over_954sq'], P / 954 ** 2); worst['entry_over_2P'] = max(worst['entry_over_2P'], me / (2 * P))
    worst['maxentry'] = max(worst['maxentry'], me); worst['maxP'] = max(worst['maxP'], P)
print('HNF191 seed=%s: %d quadruples (half extreme): (E), (P), (B) held in all; %s' % (sys.argv[2], n, worst))
