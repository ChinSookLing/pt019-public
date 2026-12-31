#!/usr/bin/env python3
"""A03 Hesper independent exact checks for PT-019 KEY-7 (own code; author scripts only used in part F
where the task is explicitly to exercise reader.sparse/front)."""
import sys, random, math, time
from fractions import Fraction as Fr
from math import gcd

def passes(N, rows, a, d):
    """D3: N*min(r,d-r) >= d for r = a*v mod d, every row."""
    for v in rows:
        r = (a * v) % d
        if N * min(r, d - r) < d:
            return False
    return True

def minfold(rows, a, d):
    m = None
    for v in rows:
        r = (a * v) % d
        f = min(r, d - r)
        if m is None or f < m: m = f
    return m

out = []
def P(*x):
    s = ' '.join(str(y) for y in x); print(s); out.append(s); sys.stdout.flush()

# ---- A. Theorem C, deletion time (section 2.2) ----
bad = 0; cnt = 0
for N in range(2, 201):
    for w in range(1, N + 1):
        if 2 * w > N: a, d = 1, w
        else:
            a = (2 * N - 1) // w; d = a * w + 1
            assert N + w < d <= 2 * N
        rows = [v for v in range(1, N + 1) if v != w]
        cnt += 1
        if not passes(N, rows, a, d): bad += 1
        if passes(N, [w], a, d): bad += 1   # missing value itself must be vetoed (paper: '被原缺值否決')
P('A ThmC deletion time N=2..200 all w:', cnt, 'tables,', bad, 'failures (incl. check that w itself fails)')

# ---- B. full 1..N has no solution, N<=12 ----
def endpoint_hit(N, rows):
    for w in set(rows):
        for k in range(0, w):
            a, d = N * k + 1, N * w
            if 2 * a > d: break
            if passes(N, rows, a, d): return (a, d)
    return None
res = []
for N in range(2, 13):
    rows = list(range(1, N + 1))
    e = endpoint_hit(N, rows)
    brute = None
    for d in range(2, 401):
        for a in range(1, d):
            if passes(N, rows, a, d): brute = (a, d); break
        if brute: break
    res.append((N, e, brute))
P('B full 1..N, N=2..12: endpoint hits', [r[1] for r in res], 'brute a/d (d<=400) hits', [r[2] for r in res])
# sanity: endpoint search does find deletions
P('B sanity N=12 minus 7 endpoint:', endpoint_hit(12, [v for v in range(1, 13) if v != 7]))

# ---- C. section 6.1 ----
N = 30038
D = [30030, 30036, 30037, 30038]
Z = [53, 59, 61, 67]
lcms = {(x, y): x * y // gcd(x, y) for i, x in enumerate(D) for y in D[i + 1:]}
mn = min(lcms.values())
P('C pairwise lcm', lcms, 'min', mn, '8*min > N^2:', 8 * mn > N * N, '(N^2=%d)' % (N * N))
U = [w for w in range(1, N + 1) if w not in D]
P('C |U|=', len(U), '+3 free =', len(U) + 3, '= N-1:', len(U) + 3 == N - 1)
P('C no d divides a core row:', all(u % d for d in D for u in U))
okZ = all(gcd(z, d) == 1 and d + z > N and 384 * z <= d for z in Z for d in D[:3])
P('C Z coprime, d+z>N, 384z<=d for d in first three:', okZ, '; all prime:', all(all(z % p for p in range(2, z)) for z in Z))
prods = [r * z for z in Z for r in range(1, 49)]
P('C rz (r<=48) count', len(prods), 'distinct', len(set(prods)), 'max', max(prods), '< min d:', max(prods) < 30030)

# ---- D. section 6.3 ----
L = 1
for d in D: L = L * d // gcd(L, d)
P('D L=lcm(D)=', L, 'paper 9688258304945220 match:', L == 9688258304945220)
t = Fr(263561755341671630563, 291015902963944518360)
a, d = t.numerator, t.denominator
P('D t reduced?', (a, d) == (263561755341671630563, 291015902963944518360), 'denominator == 30038*L:', d == 30038 * L)
rows = U + [L, L + 1, L + 2]
t0 = time.time()
m = minfold(rows, a, d)
P('D min folded residue =', m, '== L:', m == L, '; D3 pass (N*m>=d):', N * m >= d, '; equality N*m==d:', N * m == d, '(%.2fs)' % (time.time() - t0))
P('D all four 1/d blocked by row L (L*k/d integer):', all(L % x == 0 for x in D))

# ---- E. section 7.1 tables ----
BASE = [(1,3,4,5,9),(1,4,5,6,7,11),(1,2,3,4,5,7,12),(1,3,4,5,7,11,12),
        (1,3,4,5,7,11,18),(1,4,5,6,7,11,13),(2,6,7,8,10,13,14),(1,2,3,4),
        (2,7,10,12,13,16),(2,6,8,10,13,280),(1,27720,55440,271657,271703),(3,5,12,16)]
PAPER = {1:'1/6',2:'4/13',3:'1/8',4:'7/15',5:'7/15',6:'1/8',7:'15/16',8:'1/5',9:'miss',10:'miss',11:'miss',12:'9/10'}
PRIOR = {1:'1/6',2:'15/49',3:'1/8',4:'1/8',5:'22/47',6:'1/8',7:'1/16',8:'1/5',9:'5/19',10:'3/11',11:'5/29',12:'2/19'}
ok = True
for i, T in enumerate(BASE, 1):
    N = len(T) + 1
    got = 'miss'
    for w in range(1, N + 1):
        if 2 * w > N: a, d = 1, w
        else: a = (2 * N - 1) // w; d = a * w + 1
        if passes(N, T, a, d):
            got = str(Fr(a, d)); break
    pr = Fr(PRIOR[i]); prior_ok = passes(N, T, pr.numerator, pr.denominator)
    m = got == PAPER[i]
    ok &= m and prior_ok
    P('E table', i, 'N=%d' % N, 'first deletion time', got, 'paper', PAPER[i], 'match' if m else 'MISMATCH', '| KEY-6 time', PRIOR[i], 'D3', prior_ok)
P('E table 13 original backfill (U,30037,60060,60072) at 1/30038:',
  passes(30038, U + [30037, 60060, 60072], 1, 30038))
P('E all tables 1-12 match:', ok)

# ---- G. Theorem A numbers ----
C = 64 ** 64
def N0(k): return (C * 40000000 * k ** 4) ** 6
P('G digits N0(1),N0(2),N0(3):', [len(str(N0(k))) for k in (1, 2, 3)], '; 6240*6241 =', 6240 * 6241)
# 5.2 chain: h=(64k+1)*3R^2 <= 195kR^2; A=32kh <= 6240k^2R^2; R*A*(A+R)+h < 4e7 k^4 R^5 (R>=CB(k))
okc = True
for k in (1, 2, 3, 10):
    R = C * 40000000 * k ** 4
    J = 3 * R * R; h = (64 * k + 1) * J; A = 32 * k * h
    okc &= h <= 195 * k * R * R and A <= 6240 * k * k * R * R and R * A * (A + R) + h < 40000000 * k ** 4 * R ** 5 and k * (16 * k + 3) <= R
P('G 5.2 inequality chain at R=CB(k), k=1,2,3,10:', okc)

# ---- H. (7.4) density with m=2^omega, y=phi on d<=3000 ----
def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
badd = 0
for dd in range(1, 3001):
    f = factor(dd); mm = 2 ** len(f); y = dd
    for p in f: y = y // p * (p - 1)
    if not (y <= dd <= mm * y): badd += 1; continue
    Fx = 0
    for x in range(0, 2 * dd + 1):
        if x >= 1 and gcd(x, dd) == 1: Fx += 1
        if abs(dd * Fx - y * x) > (mm - 1) * dd: badd += 1; break
P('H (7.4) with m=2^omega(d), y=phi(d), d=1..3000, x=0..2d:', badd, 'violations')

with open('/workspace/work/sweep/key7/hv/hv-core.out', 'w') as fh: fh.write('\n'.join(out) + '\n')
