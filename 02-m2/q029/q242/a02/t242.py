"""PT019-Q242-A02 TEST harness (Opus).  Reads the frozen sources by line number, execs them in a clean namespace (code objects
keep the original line numbers), and checks O1 (lll34 k=2 swap bound, Pell form) and O2 (int_kernel rounds and |U| width)
on deterministic inputs.  Usage:  python3 -I t242.py <chain6_v10.py> <m2_first.py>   (no network, no randomness source
other than a fixed LCG; output is deterministic)."""
import sys, hashlib
from fractions import Fraction as F
from math import floor, gcd

C6, MF = sys.argv[1], sys.argv[2]
SHA = {C6: '33ab17e79e666543dcdce9a5928b38540bc546a7b74b5d80d7006d7f38bf7f60',
       MF: 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39'}
for p, h in SHA.items():
    assert hashlib.sha256(open(p, 'rb').read()).hexdigest() == h, p

def cut(path, a, b):                       # lines a..b (1-based, inclusive), padded so line numbers are kept
    L = open(path).read().split('\n')
    return '\n' * (a - 1) + '\n'.join(L[a - 1:b]) + '\n'

# m2_first.int_kernel L127-162, instrumented copy for |U| (separate namespace), and the verbatim one
ns_m = {}
exec(compile(cut(MF, 127, 162), MF, 'exec'), ns_m)
src_ik = cut(MF, 127, 162).replace('row[c] -= q * row[piv_col]', 'row[c] -= q * row[piv_col]; _W(row[c], q * row[piv_col])') \
                          .replace('        while True:', '        while True:\n            _R()')
ns_i = {'_W': None, '_R': None}
exec(compile(src_ik, MF + '#instr', 'exec'), ns_i)

class _M: pass
M = _M()
ns_c = {'F': F, 'floor': floor, 'dot': lambda a, b: sum(p * q for p, q in zip(a, b)), 'M': M}
exec(compile(cut(C6, 400, 434), C6, 'exec'), ns_c)      # gso L401-409, signed_conditions L411-419, lll34 L421-434
lll34, gso = ns_c['lll34'], ns_c['gso']

def pell_bound(n2):                        # max t with P_{t+1} <= n2  (P_1 = 1, P_2 = 2, P_{k+1} = 2 P_k + P_{k-1})
    p0, p1, t = 1, 2, 0                    # P_{t+1} = p0 for t = 0
    while p1 <= n2: p0, p1 = p1, 2 * p1 + p0; t += 1
    return t
def lam_bound(n2b1, lam2):                 # sw <= 1 + max{t : R_t <= |b1|^2/lam1^2}, R = 1, 1, 3, 7, 17, ...
    r0, r1, t = 1, 1, 0
    while r1 * lam2 <= n2b1: r0, r1 = r1, 2 * r1 + r0; t += 1
    return t + 1

seed = [20261211]
def rnd(k):
    seed[0] = (seed[0] * 6364136223846793005 + 1442695040888963407) % (1 << 64)
    return (seed[0] >> 11) % k

# ---- O1(a): lll34 on given pairs (int_kernel replaced by a stub that returns the pair): arbitrary independent pairs in Z^3
def run_pair(b1, b2):
    M.int_kernel = lambda rows, m: [list(b1), list(b2)]
    Bs, sw = lll34([0, 0, 0])
    return Bs, sw
def lam1sq(Bs):                            # final basis is Lagrange-reduced: lambda_1^2 = min(|b1|^2, |b2|^2)
    return min(sum(c * c for c in b) for b in Bs)

viol = 0; worst = (0, None); N1 = 0; vlam = 0; vchain = 0
cases = []
for e in range(1, 9):                       # random pairs with entries in (-2^e*8, 2^e*8)
    R = 8 << e
    for _ in range(400):
        b1 = [rnd(2 * R + 1) - R for _ in range(3)]; b2 = [rnd(2 * R + 1) - R for _ in range(3)]
        cases.append((b1, b2))
# near-worst pairs for nearest-integer Gauss: b2 = c*b1 + small, nested continued-fraction-like (2, 2, 2, ... quotients)
for k in range(2, 30):
    a, c = [1, 0, 0], [0, 1, 0]
    for _ in range(k): a, c = [2 * p + q for p, q in zip(a, c)], a
    cases.append((a, c)); cases.append((c, a))
    a2, c2 = [1, 0, 1], [0, 1, 1]
    for _ in range(k): a2, c2 = [2 * p - q for p, q in zip(a2, c2)], a2
    cases.append((a2, c2)); cases.append((c2, a2))
for (b1, b2) in cases:
    cx = [b1[1] * b2[2] - b1[2] * b2[1], b1[2] * b2[0] - b1[0] * b2[2], b1[0] * b2[1] - b1[1] * b2[0]]
    if not any(cx): continue
    N1 += 1
    # record the sequence of b1 norms by wrapping: rerun with swap trace
    Bs, sw = run_pair(b1, b2)
    n2 = sum(c * c for c in b1)
    if sw > pell_bound(n2): viol += 1
    if sw > lam_bound(n2, lam1sq(Bs)): vlam += 1
    if sw > worst[0]: worst = (sw, (b1, b2, n2, pell_bound(n2)))
print('O1(a) lll34 (verbatim L421-434, gso L401-409) on %d independent pairs in Z^3: Pell-bound violations %d, lambda-bound violations %d'
      % (N1, viol, vlam))
print('  max swaps %d at |b1|^2 = %d (Pell bound %d)' % (worst[0], worst[1][2], worst[1][3]))

# ---- O1(b): chain inequality x_j >= 2 x_{j+1} + x_{j+2} on the b1-norm sequence (re-implemented trace, same arithmetic as lll34)
def trace(b1, b2):
    xs = [sum(c * c for c in b1)]
    Bs = [list(b1), list(b2)]
    while True:
        mu, D2 = gso(Bs); q = floor(mu[1][0] + F(1, 2))
        if q: Bs[1] = [p - q * s_ for p, s_ in zip(Bs[1], Bs[0])]
        mu, D2 = gso(Bs)
        if D2[1] >= (1 - mu[1][0] ** 2) * D2[0]: break
        Bs[0], Bs[1] = Bs[1], Bs[0]; xs.append(sum(c * c for c in Bs[0]))
    return xs
bad = 0; same = 0
for (b1, b2) in cases:
    cx = [b1[1] * b2[2] - b1[2] * b2[1], b1[2] * b2[0] - b1[0] * b2[2], b1[0] * b2[1] - b1[1] * b2[0]]
    if not any(cx): continue
    xs = trace(b1, b2)
    if len(xs) - 1 == run_pair(b1, b2)[1]: same += 1
    for j in range(len(xs) - 2):
        if xs[j] < 2 * xs[j + 1] + xs[j + 2]: bad += 1
print('O1(b) trace swaps == lll34 swaps on %d pairs; chain inequality x_j >= 2x_{j+1} + x_{j+2} failures: %d' % (same, bad))

# ---- O1(c): real lll34 path: x in Z^3 (int_kernel from m2_first, verbatim)
M.int_kernel = ns_m['int_kernel']
c3 = 0; v3 = 0; mx3 = 0
for x0 in range(-9, 10):
    for x1 in range(-9, 10):
        for x2 in range(-9, 10):
            x = [x0, x1, x2]
            if not any(x): continue
            ker = ns_m['int_kernel']([x], 3); n2 = sum(c * c for c in ker[0])
            Bs, sw = lll34(x); c3 += 1; mx3 = max(mx3, sw)
            if sw > pell_bound(n2): v3 += 1
print('O1(c) lll34(x) for all nonzero x in [-9,9]^3 (%d calls): Pell-bound violations %d, max swaps %d' % (c3, v3, mx3))

# ---- O2: int_kernel single row: rounds <= 2 s_x + 3, max|U| <= 2 alpha 3^l, raw product <= (alpha+1) 2 alpha 3^l
st = {}
def _R(): st['r'] += 1
def _W(v, p):
    st['u'] = max(st['u'], abs(v)); st['p'] = max(st['p'], abs(p))
ns_i['_R'] = _R; ns_i['_W'] = _W
cnt = 0; vr = 0; vu = 0; vp = 0; worst_r = 0
inputs = []
for n in (3, 4):
    for e in range(1, 13):
        R = 1 << e
        for _ in range(300): inputs.append([rnd(2 * R + 1) - R for _ in range(n)])
    for k in range(3, 25):                 # Fibonacci-like entries
        f0, f1 = 1, 1
        for _ in range(k): f0, f1 = f1, f0 + f1
        inputs.append([f1, f0, 1] + ([1] if n == 4 else [])); inputs.append([f1, -f0, f0 - 1] + ([-f1] if n == 4 else []))
for x in inputs:
    if not any(x): continue
    st.update(r=0, u=1, p=0)
    ns_i['int_kernel']([x], len(x)); cnt += 1
    sx = max(abs(c) for c in x).bit_length(); al = sum(abs(c) for c in x); l = al.bit_length()
    if st['r'] - 1 > 2 * sx + 3: vr += 1          # the while-loop is entered rounds+1 times (last entry finds nothing or done)
    if st['u'] > 2 * al * 3 ** l: vu += 1
    if st['p'] > (al + 1) * 2 * al * 3 ** l: vp += 1
    worst_r = max(worst_r, st['r'] - 1 - 2 * sx)
print('O2 int_kernel (verbatim L127-162 + counters) on %d single rows (n = 3, 4): rounds > 2s_x+3: %d ; max|U| > 2 alpha 3^l: %d ; '
      'raw product > (alpha+1) 2 alpha 3^l: %d ; max (rounds - 2 s_x) = %d' % (cnt, vr, vu, vp, worst_r))
