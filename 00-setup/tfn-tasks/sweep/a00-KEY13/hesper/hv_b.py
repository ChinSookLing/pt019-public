"""A03 (Hesper) KEY-13 check (b): own re-derivation of §3 (single 3-multiple row M, 6|M).
Positions t_{k,j}=(k+jM)/(6M), k=1..5, j=0..5, bit index 6(k-1)+j.
Rule (from the paper text): bit set iff 1 <= (floor(k q/60) + j r) mod 6 <= 4, q=floor(60v/M) mod 360, r=v mod 6.
No author module imported. numpy bitsets, exact ints."""
import numpy as np, random, sys, collections
from fractions import Fraction as F

def pattern(q, r):
    m = 0
    for k in range(1, 6):
        for j in range(6):
            if 1 <= ((k * q) // 60 + j * r) % 6 <= 4: m |= 1 << (6 * (k - 1) + j)
    return m

odd = sorted({pattern(q, r) for q in range(360) for r in (1, 5)})
even = sorted({pattern(q, r) for q in range(360) for r in (2, 4)})
allt = sorted(set(odd) | set(even))
print('types odd', len(odd), 'even', len(even), 'combined', len(allt), 'odd&even overlap', len(set(odd) & set(even)))
print('min popcount odd', min(bin(m).count('1') for m in odd), 'even', min(bin(m).count('1') for m in even))

# reachability of every (q,r) by actual (v,M): v coprime to 3, 6|M
reach = set()
for M in range(6, 6 * 150, 6):
    for v in range(1, 6 * M):
        if v % 3: reach.add(((60 * v) // M % 360, v % 6))
print('reachable (q,r) pairs with M<=894, v<6M:', len(reach), 'of', 360 * 4)

# full ordered intersection: two odd types x two any types
O = np.array(odd, dtype=np.int64); A = np.array(allt, dtype=np.int64)
OO = (O[:, None] & O[None, :]).ravel()          # 3600
AA = (A[:, None] & A[None, :]).ravel()          # 9801
empty = 0; total = 0; minhits = 99
for chunk in range(0, len(OO), 200):
    X = OO[chunk:chunk + 200][:, None] & AA[None, :]
    total += X.size; empty += int((X == 0).sum())
    pc = np.zeros(X.shape, np.int64); Y = X.copy()
    while Y.any(): pc += Y & 1; Y >>= 1
    minhits = min(minhits, int(pc.min()))
print('ordered combos', total, 'empty intersections', empty, 'min common bits', minhits)

# rule soundness: random v, M: marked bit => actual D3 pass at that time for row v; also row M passes all 30
rng = random.Random(13); viol = 0; marked = 0; tight = 0
for _ in range(200000):
    M = 6 * rng.randrange(1, rng.choice([10, 10**4, 10**9]))
    v = rng.randrange(1, rng.choice([10**3, 10**6, 10**12]))
    if v % 3 == 0: v += 1
    v *= rng.choice([1, -1])
    q, r = (60 * v) // M % 360, v % 6
    p = pattern(q, r)
    for k in range(1, 6):
        for j in range(6):
            t = F(k + j * M, 6 * M); a, d = t.numerator, t.denominator
            rv = (a * v) % d; ok = 6 * min(rv, d - rv) >= d
            rM = (a * M) % d; assert 6 * min(rM, d - rM) >= d
            if p >> (6 * (k - 1) + j) & 1:
                marked += 1
                if not ok: viol += 1
            elif ok: tight += 1
print('soundness: marked bits', marked, 'violations', viol, '(unmarked but D3 pass:', tight, ')')

# (e) (1,11,18,19,47): which of the 30 candidates pass D3
W = (1, 11, 18, 19, 47); M = 18; passing = []
for k in range(1, 6):
    for j in range(6):
        t = F(k + j * M, 6 * M); a, d = t.numerator, t.denominator
        if all(6 * min((a * v) % d, d - (a * v) % d) >= d for v in W): passing.append((k, j, 6 * (k - 1) + j, t))
print('(1,11,18,19,47) passing candidates:', passing)
W = (4, 11, 13, 17, 30); M = 30; passing = []
for k in range(1, 6):
    for j in range(6):
        t = F(k + j * M, 6 * M); a, d = t.numerator, t.denominator
        if all(6 * min((a * v) % d, d - (a * v) % d) >= d for v in W): passing.append((k, j, t))
print('(4,11,13,17,30) passing candidates:', passing)
