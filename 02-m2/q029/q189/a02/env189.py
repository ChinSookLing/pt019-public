"""PT019-Q189-A02 sec 2: pure-integer envelope for the frozen int_kernel (m2_first L127-160), Q133 sec 1 Lemma G recurrence.
M_{-1} = 1; per processed row r (nonzero active part): A_r = alpha * M_{r-1}; b_r = bitlen(A_r); M_r = 2 * A_r * 3^{b_r} * M_{r-1}.
Then |U| <= M_R and |A at any time| <= alpha * M_R (exact integers, no logarithms, no rounding).  Prints bitlen(M_R),
bitlen(alpha*M_R) next to the Q141 Decimal bounds bU = floor(CF_up)+1, bA = floor(log2(alpha) + CF_up)+1 (Decimal only
for the comparison column).  usage: python3 -I env189.py"""
from decimal import Decimal, getcontext, ROUND_CEILING
getcontext().prec = 60

def env(m, B, R):
    alpha = m * (2 ** B - 1); M = 1
    for _ in range(R):
        Ar = alpha * M; M = 2 * Ar * 3 ** Ar.bit_length() * M
    return M, alpha * M

def cf(m, B, R):
    ln2 = Decimal(2).ln(); l2 = lambda x: Decimal(x).ln() / ln2
    lam = l2(3); c = 2 + lam; d = l2(6) + (1 + lam) * l2(m * (2 ** B - 1))
    v = d * (c ** R - 1) / (c - 1) if R else Decimal(0)
    up = v.quantize(Decimal(1).scaleb(-40), rounding=ROUND_CEILING) + Decimal('1e-40')          # Q141: CF_up
    return int(up // 1) + 1, int((l2(m * (2 ** B - 1)) + up) // 1) + 1                          # Q141: bU, bA = floor(.)+1

print('m B R | bitlen(M_R) bitlen(alpha M_R) | Q141-style bU bA (Decimal, comparison only)')
for m, B, Rs in ((5, 3, range(0, 5)), (5, 5, range(0, 5)), (5, 17, (1,)), (6, 2, range(0, 6)), (6, 5, range(0, 6)), (6, 30, (1,))):
    for R in Rs:
        M, MA = env(m, B, R); u, a = cf(m, B, R)
        assert M.bit_length() <= u and MA.bit_length() <= a, (m, B, R)
        print('%d %2d %d | %6d %6d | %6d %6d' % (m, B, R, M.bit_length(), MA.bit_length(), u, a))
print('all rows: bitlen(M_R) <= bU and bitlen(alpha*M_R) <= bA')
