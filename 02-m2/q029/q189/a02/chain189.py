"""PT019-Q189-A02 sec 3.4: explicit (very loose) integer height envelope of the rank-2 families reaching the R7 call on the
CL7 dim L = 1, 2, 3 paths (g2cl7 chain_zr -> certify), from (i) the sec-2 integer envelope of int_kernel (Q133 Lemma G),
(ii) the ZR-D(5)/(4)/(3) failure bounds at rho = 1/(42L) (Q058-A02 sec 4: |b1|_2 <= 336L, |b1|_2^2 <= 33075 L^2, |b1|_2 <= 42L),
(iii) CL7 lift box |h|_1 <= 4*4 + 23 + 19 = 58 (H = 4, HI = 23, HN = 19).  CL6 (m = 5, |h|_1 <= 46, 130L / 30L) for comparison.
Exact integers only.  Prints bitlen of: max entry H2 of the rank-2 family, S <= 2*rows*H2, N6 bound 2S^2+4S+4, k = bitlen(21 L).
usage: python3 -I chain189.py"""
from math import isqrt

def M_env(alpha, R):
    M = 1
    for _ in range(R):
        Ar = alpha * M; M = 2 * Ar * 3 ** Ar.bit_length() * M
    return M

def chain(m, alpha_lift, d, Kc2, rows):
    """top: int_kernel(d lifts, m); rank r = m - d; then descents r -> r-1 ... -> 2 with |c|_2^2 <= Kc2[r] * L^2"""
    r = m - d; H = M_env(alpha_lift, d); steps = ['top r=%d H<=2^%d' % (r, H.bit_length())]
    while r > 2:
        L = r * H
        c2 = Kc2[r] * L * L                         # |c|_2^2 bound
        a1 = isqrt(r * c2) + 1                      # |c|_1 <= sqrt(r) |c|_2
        Bm = M_env(a1, 1)                           # single-row int_kernel([c], r) envelope
        H = L * Bm; r -= 1
        steps.append('C3 -> r=%d H<=2^%d' % (r, H.bit_length()))
    L = 2 * H; S = rows * L; N6 = 2 * S * S + 4 * S + 4
    return H, S, N6, (21 * L).bit_length(), steps

KC7 = {5: 336 ** 2, 4: 33075, 3: 42 ** 2}
KC6 = {4: 16875, 3: 30 ** 2}
for name, m, al, rows, KC in (('CL7', 6, 58, 6, KC7), ('CL6', 5, 46, 5, KC6)):
    for d in (1, 2, 3) if m == 6 else (1, 2, 3):
        H, S, N6, k, steps = chain(m, al, d, KC, rows)
        print('%s dim L=%d: %s | rank-2 H <= 2^%d, S <= 2^%d, N6 <= 2^%d, k <= %d' % (name, d, '; '.join(steps), H.bit_length(), S.bit_length(), N6.bit_length(), k))
