"""PT019-Q233-A03 (Hesper) k233: chain6_v10 gso L401-409 / lll34 L421-433 vs zrd4 gso L25-33 / lll L41-53 / lagrange L61-70.
Read-only: source lines are read from the frozen files and exec'd verbatim in a clean namespace. Pure integer/Fraction, seeded."""
import sys, hashlib, random
from fractions import Fraction
from math import floor
R = sys.argv[1]
C6 = R + '/02-m2/q029/q178/chain6_v10.py'; Z4 = R + '/02-m2/q029/srczip/Q058/A/q058/zrd4.py'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
assert sha(C6).startswith('33ab17e7') and sha(Z4).startswith('175ab6d4')
c6 = open(C6).read().split('\n'); z4 = open(Z4).read().split('\n')
src_c6 = '\n'.join(c6[400:409] + [''] + c6[420:433]); src_z4 = '\n'.join(z4[24:33] + [''] + z4[40:53] + [''] + z4[60:70])
print('src c6 L401-409+L421-433 sha', hashlib.sha256(src_c6.encode()).hexdigest()[:16])
print('src z4 L25-33+L41-53+L61-70 sha', hashlib.sha256(src_z4.encode()).hexdigest()[:16])
CNT = [0]
def Fc(*a): CNT[0] += 1; return Fraction(*a)
def dot(a, b): return sum(p * q for p, q in zip(a, b))          # = chain6_v10 L181 = chain6.py L32 (zrd4 dot = C.dot)
def n2(v): return sum(c * c for c in v)                         # = zrd4 L22
class Mstub:
    nxt = None
    @staticmethod
    def int_kernel(X, n): return [list(b) for b in Mstub.nxt]
nc = {'F': Fc, 'floor': floor, 'dot': dot, 'M': Mstub}; exec(src_c6, nc)
nz = {'F': Fc, 'floor': floor, 'dot': dot, 'n2': n2, 'DELTA': Fraction(3, 4), 'gram_dets': None}; exec(src_z4, nz)
def gram_dets(B):                                               # zrd4 L35-39 (only feeds phi0, not the reduction)
    mu, D = nz['gso'](B); out = []; p = Fraction(1)
    for d in D: p *= d; out.append(p)
    return [int(v) for v in out]
nz['gram_dets'] = gram_dets
rng = random.Random(233)
def rbasis(k, m, s):
    while True:
        B = [[rng.randint(-(2**s - 1), 2**s - 1) for _ in range(m)] for _ in range(k)]
        _, D = nz['gso'](B)
        if all(D): return B
# T1 gso values identical, else-branch never taken, explicit-construction delta = C(k,2)
bad = 0; dcon = set(); guard = 0
for k, m, s in [(2, 3, 13), (3, 4, 12), (3, 4, 14), (4, 5, 12)]:
    for _ in range(150):
        B = rbasis(k, m, s)
        CNT[0] = 0; a = nc['gso'](B); ca = CNT[0]; CNT[0] = 0; b = nz['gso'](B); cb = CNT[0]
        bad += (a != b); dcon.add((k, ca - cb, k * (k - 1) // 2)); guard += sum(1 for d in a[1] if not d)
print('T1 gso c6==z4 mismatches', bad, '| zero-D2 guard hits', guard, '| (k, extra F() calls, C(k,2))', sorted(dcon))
# T2 k=3: lll34 (delta=3/4) == zrd4.lll, same basis and swaps
bad = 0; mxs = 0
for s in (12, 14):
    for _ in range(150):
        B = rbasis(3, 4, s); Mstub.nxt = B
        b1, s1 = nc['lll34']([0]); b2, s2, _ = nz['lll'](B)
        bad += (b1 != b2 or s1 != s2); mxs = max(mxs, s1)
print('T2 k=3 lll34 vs zrd4.lll mismatches', bad, '| max swaps', mxs)
# T3 k=2: lll34 (delta=1) vs zrd4.lagrange; termination, swap counts, output
def lag_count(b1, b2):                                          # zrd4 L61-70 with a counter (same statements)
    b1, b2 = list(b1), list(b2); pre = 0; it = 0
    if n2(b1) > n2(b2): b1, b2 = b2, b1; pre = 1
    while True:
        it += 1; q = floor(Fraction(dot(b1, b2), n2(b1)) + Fraction(1, 2))
        b2 = [a - q * c for a, c in zip(b2, b1)]
        if n2(b2) < n2(b1): b1, b2 = b2, b1; continue
        break
    return [b1, b2], pre, it
stats = {}; same_out = 0; same_n = 0; tot = 0; mxsw = 0; viol = 0; hard = 0
for s, N in ((13, 400), (14, 400), (3, 400)):
    for _ in range(N):
        B = rbasis(2, 3, s)
        if rng.random() < 0.3:                                  # skewed inputs: b2 = t*b1 + small
            t = rng.randint(-50, 50); B[1] = [t * a + rng.randint(-2, 2) for a in B[0]]
            if not all(nz['gso'](B)[1]): continue
        Mstub.nxt = B; bl, sw = nc['lll34']([0]); bg, pre, it = lag_count(*B); tot += 1
        same_out += (bl == bg); same_n += (sorted(map(n2, bl)) == sorted(map(n2, bg)))
        # Lagrange swaps = it-1 (+pre); lll34 swaps vs that
        d = sw - (it - 1 + pre); stats[(pre, d)] = stats.get((pre, d), 0) + 1; mxsw = max(mxsw, sw)
        viol += sw > n2(B[0]); hard += (sw >= 6)
        mu, D = nc['gso'](bl); assert abs(mu[1][0]) <= Fraction(1, 2) and n2(bl[0]) <= n2(bl[1])
print('T3 k=2 cases', tot, '| identical basis', same_out, '| same norm pair', same_n, '| max swaps', mxsw,
      '| swaps > n2(b1 entry)', viol, '| (pre-swap, lll34 swaps - lagrange swaps) ->', sorted(stats.items()))
