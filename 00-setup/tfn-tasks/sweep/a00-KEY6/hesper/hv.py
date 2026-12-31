#!/usr/bin/env python3
# A03 Hesper independent exact hand checks for PT-019 KEY-6 (A00 Astra), 2026-12-27.
# Own code; only the numbers printed in PT019-KEY-6-A00.md are used as input.
from fractions import Fraction as F
from math import gcd, lcm
import random, sys, time
from functools import reduce

def d3(N, rows, t):
    """D3 at t=a/d (not necessarily reduced): N*min(r,d-r) >= d for all rows. Return (ok, min residue)."""
    a, d = t
    m = min(min(a*v % d, d - a*v % d) for v in rows)
    return N*m >= d, m

out = []
def P(*x):
    s = ' '.join(str(y) for y in x); out.append(s); print(s); sys.stdout.flush()

# ---------- §2 table ----------
P('== §2 benchmark table (C ∪ {s,b}) ==')
C13 = [w for w in range(1, 30038) if w not in (15031, 15053, 30030, 30036)] + [60060, 60072]
T2 = [  # id, N, C, s, b, t (a,d), m
 (1, 6, [1,3,4], 5, 9, (1,6), 1),
 (2, 7, [1,4,5,6], 7, 11, (15,49), 7),
 (3, 8, [1,3,4,5,7], 2, 12, (1,8), 1),
 (4, 8, [1,3,4,5,7], 11, 12, (1,8), 1),
 (5, 8, [1,3,5,11,18], 4, 7, (22,47), 6),
 (6, 8, [1,4,5,7,11], 6, 13, (1,8), 1),
 (7, 8, [2,6,7,8,10], 13, 14, (1,16), 2),
 (8, 5, [1,2], 3, 4, (1,5), 1),
 (9, 7, [7,12,13,16], 2, 10, (5,19), 3),
 (10, 7, [2,6,13,280], 8, 10, (3,11), 2),
 (11, 6, [1,27720,55440], 271657, 271703, (5,29), 5),
 (12, 5, [3,16], 5, 12, (2,19), 5),
 (13, 30038, C13, 15031, 15053, (1,30038), 1),
]
bad = 0
for i, N, C, s, b, t, m in T2:
    V = C + [s, b]
    ok, mm = d3(N, V, t)
    rowsok = (len(V) == N-1)
    flag = ok and mm == m and rowsok
    bad += not flag
    P(f'table {i}: N={N} rows={len(V)} (N-1? {rowsok}) t={t[0]}/{t[1]} D3={ok} min={mm} listed={m} {"OK" if flag else "MISMATCH"}')
a, d = 5, 29
P('table 11 residues (folded):', [min(a*v % d, d-a*v % d) for v in [1,27720,55440,271657,271703]])
P('§2 mismatches:', bad)

# ---------- §5 example ----------
P('== §5 example ==')
N, C, s, b = 7, [1,2,3,4], 6, 35
H = N-3
# by §5 recipe: p,q in {5,6,7}; 6|6 so p=5,q=7; both divide 35; s mod 5 = 1 -> j = p-1 = 4
t = F(4,5) - F(1, N*b)
ok, mm = d3(N, C+[s,b], (t.numerator, t.denominator))
P('t =', t, 'D3', ok, 'min', mm, 'den', t.denominator, 'b-row equality:', N*min(b*t.numerator % t.denominator, t.denominator - b*t.numerator % t.denominator) == t.denominator)

# ---------- endpoint search (ZBridge endpoint_iff) ----------
def find_t(N, V):
    rows = sorted(set(V))
    for w in rows:
        Nw = N*w
        for k in range(w):
            a = N*k+1
            if 2*a > Nw: break
            if all(N*min(a*v % Nw, Nw - a*v % Nw) >= Nw for v in rows):
                return (a, Nw)
    return None

# ---------- random test of main theorem ----------
P('== random test of KEY-6 main theorem (N=5..9, core g*c_i, c_i in [1,N-3], g in 1..12) ==')
random.seed(20261227)
fails = []; cnt = 0; t0 = time.time(); modes = {}
for it in range(2000):
    N = random.randint(5, 9); H = N-3
    g = random.randint(1, 12)
    core = [g*random.randint(1, H) for _ in range(H)]
    mode = it % 4
    if mode == 0:
        s, b = random.randint(1, 10**6), random.randint(1, 10**6)
    elif mode == 1:
        s, b = random.randint(1, 60), random.randint(1, 60)
    elif mode == 2:   # adversarial: multiples of g and of small lcms
        L = lcm(*range(H+1, H+4))
        s = g*random.randint(1, 3*H); b = random.choice([L, 2*L, g*L, g*random.randint(1,50)*random.choice([H+1,H+2,H+3])])
    else:
        s = random.randint(1, 10**6); b = s*random.randint(1, 5)
    V = core + [s, b]
    r = find_t(N, V)
    cnt += 1; modes[mode] = modes.get(mode, 0)+1
    if r is None:
        fails.append((N, g, core, s, b))
    else:
        assert d3(N, V, r)[0]
P(f'tables tested {cnt} modes {modes} failures {len(fails)} time {time.time()-t0:.1f}s')
for f in fails[:10]: P('FAIL', f)

# ---------- exhaustive check of §5 explicit construction (g=1, full core 1..H, s<3H) ----------
P('== §5 explicit (6.3) construction, exhaustive small cases ==')
tot = 0; badc = 0; eq = 0
for N in range(5, 16):
    H = N-3; C = list(range(1, H+1))
    for s in range(1, 3*H):
        for b in range(s, 2000):
            ds = [p for p in (H+1, H+2, H+3) if s % p]
            assert len(ds) >= 2, (N, s)
            p, q = ds[0], ds[1]
            if b % p:
                t = F(1, p)
            elif b % q:
                t = F(1, q)
            else:
                j = p-1 if s % p == 1 else 1
                t = F(j, p) - F(1, N*b); eq += 1
            ok, _ = d3(N, C+[s,b], (t.numerator, t.denominator))
            tot += 1; badc += not ok
            if not ok and badc < 5: P('CONSTRUCTION FAIL', N, s, b, t)
P(f'§5 small-s construction: N=5..15, all s<3H, s<=b<2000: {tot} tables, (6.3) branch used {eq}, failures {badc}')
# large-s case: interval I=[1/N,(N-1)/(NH)] core-safe; brute D3 existence check
badL = 0; totL = 0
for N in range(5, 12):
    H = N-3; C = list(range(1, H+1))
    I0, I1 = F(1, N), F(N-1, N*H)
    for w in C:  # core safe on I: check endpoints phase
        for x in (I0, I1):
            ph = (w*x) % 1
            assert min(ph, 1-ph) >= F(1, N)
    for s in range(3*H, 3*H+40):
        for b in range(s, s+300):
            totL += 1
            if find_t(N, C+[s, b]) is None: badL += 1
P(f'§5 large-s (s>=3H): core safe at both ends of I for N=5..11; brute existence {totL} tables, failures {badL}')

# ---------- §6.2 modular gates ----------
P('== §6.2 table & Gate ==')
G = [(5, 8, [1,3,5,11,18], [47,79,103,107,109,137], 40608, 451828647936, 611072889809),
     (9, 7, [7,12,13,16], [19,37,41,53,61,71,73], 14592, 31087263744, 482976605897),
     (10, 7, [2,6,13,280], [11,41,47,53,61,67,71,73], 147840, 3191073177600, 23797761951161),
     (11, 6, [1,27720,55440], [29,41,47,53,59,61,67,71,73,79,89], 77172480, 1060095317144371200, 26026186543700620691),
     (12, 5, [3,16], [19,59,79,83,97,107], 14592, 45566263296, 76289770463)]
def strict(N, a, v, p):
    r = a*v % p; return N*min(r, p-r) > p
def gate(N, C, p):
    A = [a for a in range(1, p) if all(strict(N, a, w, p) for w in C)]
    ok = {x: {a for a in A if strict(N, a, x, p)} for x in range(1, p)}
    for x in range(1, p):
        for y in range(x, p):
            if not (ok[x] & ok[y]): return False, (x, y)
    return True, None
for i, N, C, Q, S, req, LQ in G:
    H = 8*max(C); p0 = min(Q); M = max(Q)
    S2 = 6*p0*H; req2 = 2*M*S2*S2; L2 = reduce(lcm, Q)
    gs = [gate(N, C, p) for p in Q]
    inv = all(gcd(g, p) == 1 for p in Q for g in range(1, 9))
    P(f'table {i}: H=8max={H} p0={p0} S={S2} ({"=" if S2==S else "!="}{S}) 2MS^2={req2} ({"=" if req2==req else "!="}) L_Q={L2} ({"=" if L2==LQ else "!="}) (6.4) {L2>=req2} Gate all p: {all(g[0] for g in gs)} {[ (p,g[1]) for p,g in zip(Q,gs) if not g[0]]} g=1..8 invertible {inv}')

# ---------- §6.3 numbers ----------
P('== §6.3 ==')
p, q, r = 15031, 15053, 30038; H = 60072; N = 30038
P('lcm(p,q)=', lcm(p, q), '12H=', 12*H, lcm(p, q) >= 12*H)
P('lcm(p,q,r)=', lcm(p, q, r), '576H^2=', 576*H*H, lcm(p, q, r) >= 576*H*H)
P('max C =', max(C13), '= H?', max(C13) == H, ' none of p,q,r divides a core row:', all(w % x for w in C13 for x in (p, q, r)))
P('3p<=2N', 3*p <= 2*N, '3q<=2N', 3*q <= 2*N, 'r<=N', r <= N, ' p odd, 5<=p<=N', p % 2 == 1 and 5 <= p <= N)
def isprime(n):
    return n > 1 and all(n % k for k in range(2, int(n**0.5)+1))
P('p prime', isprime(p), 'q prime', isprime(q), 'r=', r, '=2*', r//2, 'rows=', len(C13)+2, 'N-1=', N-1)
# why 30030, 30036 removed: check that adding them back would hit p or q or r? (info only)
P('info: 30030 % lists', [30030 % x for x in (p,q,r)], '30036', [30036 % x for x in (p,q,r)])

# ---------- §7 component counts ----------
P('== §7 old/new components (delete fastest row) ==')
def safe_set(rows, thr):
    """intervals in [0,1] where ||u t|| >= thr for all u, as list of closed [l,r] (exact)."""
    segs = [(F(0), F(1))]
    for u in rows:
        band = [(max(F(0), (k+thr)/u), min(F(1), (k+1-thr)/u)) for k in range(u)]
        new = []
        for l, r in segs:
            for bl, br in band:
                L, R = max(l, bl), min(r, br)
                if L <= R: new.append((L, R))
        segs = sorted(new)
    # merge touching
    m = []
    for l, r in segs:
        if m and l <= m[-1][1]: m[-1] = (m[-1][0], max(m[-1][1], r))
        else: m.append((l, r))
    return m
paper7 = {1:(2,2,'{1/6}'),2:(4,2,'[15/49,13/42]'),3:(2,4,'{1/8}'),4:(2,6,'{1/8}'),5:(2,6,'[41/88,15/32]'),6:(2,6,'{1/8}'),7:(4,8,'[1/16,7/104]')}
for i, N, C, s, b, t, m in T2[:7]:
    V = C+[s, b]; v = max(V); U = list(V); U.remove(v)
    X = safe_set(U, F(1, N-1)); Y = safe_set(U, F(1, N))
    old = [c for c in Y if any(max(c[0], x[0]) <= min(c[1], x[1]) for x in X)]
    fresh = [c for c in Y if c not in old]
    tt = F(t[0], t[1])
    cont = [c for c in Y if c[0] <= tt <= c[1]]
    cs = '{%s}' % cont[0][0] if cont and cont[0][0] == cont[0][1] else (f'[{cont[0][0]},{cont[0][1]}]' if cont else 'none')
    isfresh = cont and cont[0] in fresh
    po, pf, pc = paper7[i]
    P(f'table {i}: X={len(X)} Y={len(Y)} old={len(old)} new={len(fresh)} t-cell={cs} fresh={bool(isfresh)} | paper {po}/{pf} {pc} {"MATCH" if (len(old),len(fresh),cs)==(po,pf,pc) else "DIFF"}')
P('DONE')

# ---------- §4.3 counting inequality ----------
P('== §4.3 2*ceil(2g/u) < g ==')
for u, g0 in ((5, 8), (6, 4), (8, 2)):
    okk = all(2*(-(-2*g//u)) < g for g in range(g0+1, 5000))
    edge = 2*(-(-2*g0//u)) < g0
    P(f'u={u}: holds for all {g0}<g<5000: {okk}; fails at g={g0} (base case needed): {not edge}')
P('DONE2')
