"""Hesper exact spot checks, Scenes 262-300 + AB290 lemmas + pending (Fable third'' collapse)."""
import sys, random; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from lib import *
R = []
def ok(tag, cond, note=''):
    R.append((tag, bool(cond), note)); print(('OK  ' if cond else 'FAIL'), tag, note)
rnd = random.Random(20261231)
# 263
U = (2, 6, 12, 16, 20); s, t = F(27, 96), F(47, 96)
ok('263 U mins 16,30,24 /96', [height(U, x) * 96 for x in (s - t, s, s + t)] == [16, 30, 24], str([height(U, x) * 96 for x in (s - t, s, s + t)]))
ok('263 ||9(s-tau)||=1/8', d(9 * (s - t)) == F(1, 8))
# 265
t = F(17, 56)
ok('265 ||2t||=22/56 ||9t||=15/56', d(2 * t) == F(22, 56) and d(9 * t) == F(15, 56))
ok('265 77/56-54/56=23/56<1/2', F(11, 8) - 9 * (F(1, 2) - F(22, 56)) == F(23, 56) < F(1, 2))
U = (6, 7, 12, 16, 20); s = F(13, 56)
ok('265 s=13/56 mins 8,12,12 /56', [height(U, x) * 56 for x in (s - t, s, s + t)] == [8, 12, 12], str([height(U, x) * 56 for x in (s - t, s, s + t)]))
# 266
s = F(5, 23)
for tt, j2, j9 in ((F(6, 23), F(11, 23), F(8, 23)), (F(4, 23), F(8, 23), F(10, 23))):
    ok(f'266 tau={tt}', d(2 * tt) == j2 and d(9 * tt) == j9 and min(height(U, x) for x in (s - tt, s, s + tt)) == F(3, 23), str(min(height(U, x) for x in (s - tt, s, s + tt))))
# 268
ok('268 2=2*7-12 ; 3/24=1/8<1/4', 2 * 7 - 12 == 2 and F(3, 24) < F(1, 4) and F(1, 6) - F(1, 8) == F(1, 24))
# 269 identity random
bad = 0
for _ in range(20000):
    x = F(rnd.randrange(0, 997), 997); y = F(rnd.randrange(0, 991), 991)
    if min(d(x - y), d(x + y)) != abs(d(x) - d(y)): bad += 1
ok('269 identity 20000 random', bad == 0, f'bad={bad}')
# 270: (2v/(Nw)) <= 2/N ; 1/2-3/N >= 1/N for N>=8
ok('270 1/2-3/N>=1/N iff N>=8', all((F(1, 2) - F(3, N) >= F(1, N)) == (N >= 8) for N in range(3, 40)))
# 272 L(v,w) formula vs direct union components
def Lformula(v, w, N):
    if v > w: v, w = w, v
    g = gcd(v, w); a, b = v // g, w // g
    m = (a + b - 1) // N; k = (2 * m) // a
    return F(max(2 * b, a + b + N * m, 2 * a + N * a * k), N * g * a * b)
def Ldirect(v, w, N):
    g = gcd(v, w); per = F(1, g)
    iv = []
    for sp in (v, w):
        for k in range(-1, 2 * sp // g + 2):
            iv.append((F(k * N - 1, N * sp), F(k * N + 1, N * sp)))
    iv.sort(); comps = []
    for l, r in iv:
        if comps and l < comps[-1][1]: comps[-1][1] = max(comps[-1][1], r)
        else: comps.append([l, r])
    return max(r - l for l, r in comps if l >= -per and r <= 2 * per)
bad = []; n = 0
for N in range(4, 13):
    for v in range(1, 26):
        for w in range(v, 26):
            n += 1
            if Lformula(v, w, N) != Ldirect(v, w, N): bad.append((N, v, w, str(Lformula(v, w, N)), str(Ldirect(v, w, N))))
ok('272 L(v,w) formula vs direct (N=4..12, v<=w<=25)', not bad, f'pairs={n} bad={len(bad)} {bad[:6]}')
ok('274 L(16,20)=17/640', Lformula(16, 20, 8) == F(17, 640))
U = (2, 6, 7, 9, 12)
comp = [c for c in safe(U, F(1, 8)) if c[0] <= F(3, 8) <= c[1]]
ok('274 I=[17/48,13/32] is a component of U safe set', (F(17, 48), F(13, 32)) in safe(U, F(1, 8)), str(comp))
ok('274 |I|=5/96 > 17/640', F(13, 32) - F(17, 48) == F(5, 96) > F(17, 640))
ok('275 4/(8*6*12)=1/144 < 17/640 < 5/96', F(4, 8 * 6 * 12) == F(1, 144) < F(17, 640) < F(5, 96))
# 276
U = tuple(v for v in V8 if v != 16)
S = safe(U, F(1, 8))
for (a, b), far in (((F(41, 640), F(45, 640)), F(80, 640)), ((F(120, 640), F(124, 640)), F(64, 640))):
    inside = any(l <= a and b <= r for l, r in S)
    mx = max(d(16 * x) for x in (a, b) + tuple(F(2 * k + 1, 32) for k in range(16) if a <= F(2 * k + 1, 32) <= b))
    ok(f'276 I=[{a},{b}] others safe, 16 farthest {far}', inside and mx == far and b - a == F(1, 160), f'inside={inside} max={mx}')
# 280
ok('280 278 bound 2<=D<17/8', F(14, 7) == 2 and F(14, 8) + F(2 * 24, 8 * 16) == F(17, 8))
l0, r0 = F(1, 16), F(7, 96)
ok('280 l0,r0, r0-l0=1/96<1/64', (F(8 * 0 + 1, 16), F(8 * 1 - 1, 96)) == (l0, r0) and r0 - l0 == F(1, 96) < F(1, 64))
lo, hi = 1 * (16 * r0 - F(1, 8)), 1 * (16 * l0 + F(1, 8))
ok('280 interval (25/24,27/24) no integer', (lo, hi) == (F(25, 24), F(27, 24)) and not any(lo < k < hi for k in range(0, 3)))
# 282
ok('282 [3/16,31/160] component of V8\\16', (F(3, 16), F(31, 160)) in S)
ok('282 contacts p=6 left, q=20 right', (6 * F(3, 16)) % 1 == F(1, 8) and (20 * F(31, 160)) % 1 == F(7, 8))
ok('282 D=6*4-20*1=4>26/7', 6 * 4 - 20 * 1 == 4 > F(26, 7))
ok('282 max ||16t|| = 1/10', max(d(16 * x) for x in (F(3, 16), F(31, 160))) == F(1, 10) and not any(F(3, 16) < F(2 * k + 1, 32) < F(31, 160) for k in range(16)))
# 285/286 construction instance (N=5,K=1) and (N=6,K=1), (N=5,K=2)
from math import prod
def crt(res):
    x, Mm = 0, 1
    for r, q in res:
        while x % q != r % q: x += Mm
        Mm *= q
    return x, Mm
def build(N, K, primes):
    n = N - 1; recs = []  # (prime, owner)
    it = iter(primes)
    for i in range(n):
        for _ in range(K): recs.append((next(it), i))
    req = [[] for _ in range(n)]
    for idx, (q, i) in enumerate(recs):
        r = -(-q // (N - 1)); others = [j for j in range(n) if j != i]
        a, b = others[idx % len(others)], others[(idx + 1) % len(others)]
        for j in range(n):
            if j == i: req[j].append((0, q))
            elif j == a: req[j].append((r, q))
            elif j == b: req[j].append((q - r, q))
            else: req[j].append((q // 2, q))
    P = prod(q for q, _ in recs)
    V = []
    for j in range(n):
        x, Mm = crt(req[j]); assert Mm == P
        while x < P: x += P
        V.append(x)
    return V, recs, P
def local_comp(V, i, s, N):
    dl, dr = [], []
    delta = F(1, N)
    for j, v in enumerate(V):
        if j == i: continue
        fr = (v * s) % 1
        assert delta <= fr <= 1 - delta
        dl.append((fr - delta) / v); dr.append((1 - delta - fr) / v)
    return min(dl), min(dr)
for N, K in ((5, 1), (6, 1), (5, 2)):
    primes = [p for p in range(4 * N + 1, 400) if all(p % q for q in range(2, int(p**.5) + 1))]
    V, recs, P = build(N, K, primes)
    good = True
    for q, i in recs:
        s = F(1, q)
        if not all(d(v * s) >= F(1, N - 1) for j, v in enumerate(V) if j != i): good = False
        L, Rr = local_comp(V, i, s, N)
        if not (V[i] * max(L, Rr) < F(1, N) and d(V[i] * s) == 0): good = False
    tstar = F(1, 4 * P)
    good = good and all(d(v * tstar) >= F(1, 4) for v in V) and all(P <= v < 2 * P for v in V)
    ok(f'285/286 construction N={N} K={K} (P={P})', good, f'V={V}')
# 287/288 standard table
for N in range(5, 13):
    U = tuple(range(2, N)); s = F(N - 2, (N - 1)**2)
    I = (F(1, 2 * N), F(1, N))
    inS = any(l <= I[0] and I[1] <= r for l, r in safe(U, F(1, N)))
    ok(f'288 N={N}', inS and height(U, s) >= F(1, N - 1) and I[0] <= s <= I[1] and d(I[1]) == F(1, N), f'I safe={inS} h(s)={height(U, s)}')
# 292 / 295
V = (1, 4, 6, 9)
ok('292 fractional parts at 1/5', [(v * F(1, 5)) % 1 for v in V] == [F(1, 5), F(4, 5), F(1, 5), F(4, 5)])
for v in V:
    Uv = tuple(u for u in V if u != v)
    comp = [c for c in safe(Uv, F(1, 5)) if c[0] <= F(1, 5) <= c[1]]
    ok(f'292 delete {v}: component at 1/5 is a point', comp == [(F(1, 5), F(1, 5))], str(comp))
SA = [c for c in safe((1, 6), F(1, 5)) if c[0] <= F(1, 5) <= c[1]]
SB = [c for c in safe((4, 9), F(1, 5)) if c[0] <= F(1, 5) <= c[1]]
ok('295 [1/5,3/10] and [2/15,1/5]', SA == [(F(1, 5), F(3, 10))] and SB == [(F(2, 15), F(1, 5))], f'{SA} {SB}')
# AB290 colour map
def bN(v, n):
    while gcd(v, n) > 1: v //= gcd(v, n)
    return v
def colour(v, n): return 'A' if 2 * (bN(v, n) % n) < n else 'B'
ok('294 b_8(4)=1, b_8(28)=7', bN(4, 8) == 1 and bN(28, 8) == 7)
# AB290 two-colour lemma: at ANY time, a left-contact row ({pt}=1/N) and right-contact row ({qt}=1-1/N) differ in colour
events = 0; bad = []
for trial in range(4000):
    N = rnd.randrange(3, 14)
    V = [rnd.randrange(1, 90) for _ in range(N - 1)]
    for p in V:
        for k in range(p):
            t = (k + F(1, N)) / p
            for q in V:
                if (q * t) % 1 == 1 - F(1, N):
                    events += 1
                    if colour(p, N) == colour(q, N): bad.append((N, V, p, q, t))
ok('294 opposite contacts get different colours (4000 random tables)', not bad, f'opposite events={events} bad={bad[:3]}')
# also exhaustive over all pairs p,q<=200, N=3..16: if exists t with {pt}=1/N,{qt}=1-1/N then colours differ
bad = []; ev = 0
for N in range(3, 17):
    for p in range(1, 121):
        for q in range(1, 121):
            g = gcd(p, q); P_, Q_ = p // g, q // g
            # existence: N | P+Q (necessary & sufficient for some t)
            exists = any(((q * ((k + F(1, N)) / p)) % 1) == 1 - F(1, N) for k in range(p)) if (P_ + Q_) % N == 0 else False
            if (P_ + Q_) % N == 0 and not exists: bad.append(('suff', N, p, q))
            if exists:
                ev += 1
                if colour(p, N) == colour(q, N): bad.append(('col', N, p, q))
ok('293/294 exhaustive p,q<=120, N=3..16 (N|P+Q <=> event; colours differ)', not bad, f'events={ev} bad={bad[:4]}')
# beta margin lemma + positive-length components for colour groups
def comps_check(G, N, M):
    delta = F(1, N); beta = delta + F(1, 2 * N * M)
    S = safe(G, delta); Sb = safe(G, beta)
    res = []
    for l, r in S:
        has = any(max(l, a) <= min(r, b) for a, b in Sb)
        res.append((l < r, has, r - l))
    return res
badb = 0; badpos = 0; cnt = 0; pts = 0
for trial in range(1500):
    N = rnd.randrange(3, 10)
    V = [rnd.randrange(1, 40) for _ in range(N - 1)]
    M = max(V)
    # beta lemma on random subgroups
    for _ in range(2):
        G = [v for v in V if rnd.random() < .6] or V[:1]
        for pos, has, ln in comps_check(G, N, M):
            cnt += 1
            if pos != has: badb += 1
            if pos and ln < F(1, N * M * M): badb += 1
            if not pos: pts += 1
    A = [v for v in V if colour(v, N) == 'A']; Bg = [v for v in V if colour(v, N) == 'B']
    if not A or not Bg: A, Bg = V[:1], V[1:]
    for G in (A, Bg):
        if not G: continue
        for pos, has, ln in comps_check(G, N, M):
            if not pos: badpos += 1
ok('291 beta lemma (pos-length <=> contains beta-time; length>=1/(NM^2))', badb == 0, f'components={cnt} point-components={pts} bad={badb}')
ok('295 colour groups have no point components (1500 random tables)', badpos == 0, f'bad={badpos}')
# AB290 md table typo: KEY78 intersection right end
V = (2, 4, 23, 25, 30); N = 6
A = [v for v in V if colour(v, N) == 'A']; Bg = [v for v in V if colour(v, N) == 'B']
SA, SB = safe(A, F(1, 6)), safe(Bg, F(1, 6))
x = [c for c in SA if c[0] <= F(1, 7) <= c[1]][0]; y = [c for c in SB if c[0] <= F(1, 7) <= c[1]][0]
ok('AB290 KEY78 intersection = [5/36,23/150] (md says 29/180: typo)', (max(x[0], y[0]), min(x[1], y[1])) == (F(5, 36), F(23, 150)), str((max(x[0], y[0]), min(x[1], y[1]))))
# 297 (1..8) at threshold 1/8
V = tuple(range(1, 9)); N = 8
A = [v for v in V if colour(v, N) == 'A']; Bg = [v for v in V if colour(v, N) == 'B']
SA, SB = safe(A, F(1, 8)), safe(Bg, F(1, 8))
def circ_dist(SA, SB):
    best = F(1)
    for a, b in SA:
        for c, e in SB:
            for x in (a, b):
                for y in (c, e):
                    z = abs(x - y) % 1; best = min(best, z, 1 - z)
    return best
inter = meet(SA, SB)
dist = circ_dist(SA, SB)
ok('297 A=(1,2,3,4,6,8) B=(5,7); 8 / 9 comps (on [0,1]); disjoint; dist 1/160', (A, Bg) == ([1, 2, 3, 4, 6, 8], [5, 7]) and not inter and dist == F(1, 160), f'nA={len(SA)} nB={len(SB)} dist={dist}')
ok('296 dist >= 1/(N*MA*MB)', dist >= F(1, 8 * 8 * 7))
# Pending: Fable third'' collapse u=1/B -> n=(1,12^9,36), t=1/(8B)
n_ = [round(F(v, B3)) for v in THIRD]
dev = [abs(F(v, B3) - k) for v, k in zip(THIRD, n_)]
t = F(1, 8 * B3)
hV = height(THIRD, t)
hn = height((1, 12, 36), F(1, 8))
ok('Fable collapse: n=(1,12x9,36), max dev=1586971/B', sorted(set(n_)) == [1, 12, 36] and max(dev) == F(1586971, B3))
ok('Fable collapse: h(n) at 1/8 = 1/8; lemma C bound h(V)>=1/8-dev/8 holds', hn == F(1, 8) and hV >= F(1, 8) - max(dev) / 8, f'h(V,1/(8B))={hV}')
ok('Fable collapse: exact h(V,1/(8B)) >= 1/12 (gap 1/8>1/12)', hV >= F(1, 12) and hV == F(1, 8), str(hV))
print('SUMMARY chk3', sum(1 for r in R if r[1]), '/', len(R))
