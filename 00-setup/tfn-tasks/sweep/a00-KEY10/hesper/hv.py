#!/usr/bin/env python3
"""A03 Hesper exact checks for PT-019 KEY-10 (A00 Astra). Own code; imports no author module.
Only data read from the author package: previous.tsv rows (tables), as plain text."""
import random, sys
from fractions import Fraction as F
from math import gcd, lcm, ceil, floor
from functools import reduce
from itertools import combinations

random.seed(20261227)
OUT = []
def say(*a):
    s = " ".join(str(x) for x in a); print(s); OUT.append(s); sys.stdout.flush()

def d3(N, V, t):
    t = F(t); a, D = t.numerator, t.denominator
    assert 0 < a < D
    for v in V:
        r = (a * abs(v)) % D
        if N * min(r, D - r) < D: return False
    return True
def folds(V, t):
    t = F(t); a, D = t.numerator, t.denominator
    return [min((a*abs(v)) % D, D - (a*abs(v)) % D) for v in V], D
def gcdl(L): return reduce(gcd, L, 0)
def L(n): return reduce(lcm, range(2, n+1), 1)

def safe_set(N, V):
    """exact closed safe set in [0,1] as list of closed intervals"""
    cur = [(F(0), F(1))]
    for v in V:
        iv = [(F(j*N+1, N*v), F(j*N+N-1, N*v)) for j in range(v)]
        new = []
        for (l1, r1) in cur:
            for (l2, r2) in iv:
                l, r = max(l1, l2), min(r1, r2)
                if l <= r: new.append((l, r))
        cur = new
    return cur

# floor_sum(n,m,a,b)=sum_{i<n} floor((a*i+b)/m), any integer a,b, m>0
def floor_sum(n, m, a, b):
    ans = 0
    if a < 0 or a >= m:
        q = a // m; ans += q * n * (n - 1) // 2; a -= q * m
    if b < 0 or b >= m:
        q = b // m; ans += q * n; b -= q * m
    while True:
        if a >= m:
            ans += (n - 1) * n // 2 * (a // m); a %= m
        if b >= m:
            ans += n * (b // m); b %= m
        y_max = a * n + b
        if y_max < m: break
        n, b, m, a = y_max // m, y_max % m, a, m
    return ans

def vetoes(N, v, g, a, d, Lc, r=0, m=1):
    """# of i<Lc with t=(a+d(r+m i))/(gd) strictly failing row v"""
    D = g * d; M = N * D
    # Z_i = N v (a + d r) + N v d m i
    A0 = N * abs(v) * (a + d * r); S = N * abs(v) * d * m
    return floor_sum(Lc, M, S, A0 + D - 1) - floor_sum(Lc, M, S, A0 - D)

def arc_bad(N, v, g, a, d, j):
    D = g*d; h = gcd(v, g); p = g//h; T = N*d*h; A = N*v*a + D - 1
    return T*((A//T + j*(v//h)) % p) + (A % T) < 2*D - 1

def bisect_find(N, V, g, a, d, r, m, Lc):
    """balance-bisection on class j=r+m i, i<Lc; returns i or None if end balance<=0"""
    bal = lambda l: l - sum(vetoes(N, v, g, a, d, l, r, m) for v in V)
    if bal(Lc) <= 0: return None, bal(Lc), 0
    lo, hi, it = 0, Lc, 0
    while hi - lo > 1:
        mid = (lo + hi) // 2; it += 1
        if bal(mid) > 0: hi = mid
        else: lo = mid
    return lo, bal(Lc), it

# ---------------- a) N=6, 1..5 ----------------
def part_a():
    s = safe_set(6, [1, 2, 3, 4, 5])
    say("a) N=6 table 1..5 safe set:", [(str(l), str(r)) for l, r in s],
        "== {1/6,5/6}:", s == [(F(1, 6), F(1, 6)), (F(5, 6), F(5, 6))])

# ---------------- b) ten-person ----------------
R = [67, 71, 73, 79]; Pp = 67*71*73*79
def ten(e):
    g0 = L(80) // Pp; g = 2**e * g0
    U = [Pp // p for p in R]; B = 409457
    V = [1, g+1, (B-2)*g+83, (B+2)*g-89, (B+4)*g+97]
    return g, U, V, B
def part_b():
    g, U, V, B = ten(0)
    say("b) e=0 g =", g, " U =", U, " B==P/67:", B == Pp//67)
    T = [g*u for u in U] + V; N = 10
    t = F(1180021276774729949987705581, 4729067536411289070045446400)
    say("   listed time passes D3 (N=10):", d3(N, T, t), " = (1+4j)/(4g) with j=295005319193682487496926395:",
        t == F(1+4*295005319193682487496926395, 4*g))
    fo, D = folds(T, t); say("   min folded residue*10 / D =", F(10*min(fo), D))
    k, d, a, m, r = 5, 4, 1, 25, 6
    b = g // m
    conds = {
        "k<=|U|+1": k <= len(U)+1, "2k<=N": 2*k <= N, "k|g": g % k == 0, "g%m==0": g % m == 0,
        "m|a+rd": (a + r*d) % m == 0, "k∤b(=g/25)": b % k != 0,
        "gcd(v,g)=1 all": all(gcd(v, g) == 1 for v in V),
        "v≡±1 mod 4 all": all(v % 4 in (1, 3) for v in V),
        "core 1/4 safe": d3(N, U, F(1, 4)),
    }
    say("   (G) conditions e=0:", conds)
    cnt = [sum(1 for x in T if x % q == 0) for q in range(2, 81)]
    say("   min #multiple rows over q=2..80:", min(cnt), " (>=3:", min(cnt) >= 3, ")")
    say("   no single row divisible by all q<=80:", all(any(x % q for q in range(2, 81)) for x in T))
    dels = [gcdl(T[:i]+T[i+1:]) for i in range(len(T))]
    say("   single-deletion gcds:", dels)
    # balances and own bisection for e=0..3
    for e in (0, 1, 2, 3):
        g, U, V, B = ten(e); T = [g*u for u in U] + V
        Lc = g // m
        vin = sum(vetoes(N, v, g, a, d, Lc, r, m) for v in V)
        vall = sum(vetoes(N, v, g, a, d, g) for v in V)
        vcore = sum(vetoes(N, u*g, g, a, d, g) for u in U)  # core rows: phase constant, 0 vetoes
        bin_, ball = Lc - vin, g - vall
        bout = ball - bin_
        # choose positive group
        if bin_ > 0:
            i, _, it = bisect_find(N, V, g, a, d, r, m, Lc); j = r + m*i; grp = "in"
        else:
            # complement: scan classes r'≠r of j mod m by bisection over each class until one positive
            j = None
            for rr in range(m):
                if rr == r: continue
                i, bb, it = bisect_find(N, V, g, a, d, rr, m, g//m)
                if i is not None: j = rr + m*i; grp = "out class %d" % rr; break
        t = F(a + d*j, g*d)
        # also check G conditions for this e
        okG = g % 5 == 0 and (g//25) % 5 != 0 and all(gcd(v, g) == 1 for v in V)
        say(f"   e={e}: G conds {okG}; core vetoes {vcore}; global bal {ball}, in {bin_}, out {bout}; own j={j} ({grp}, {it} halvings) D3={d3(N, T, t)}")

# ---------------- c) odd family ----------------
def part_c(trials=1500):
    bad = 0; cnt_fail = 0; done = 0
    for _ in range(trials):
        k = random.choice([3, 5, 7]); N = random.randint(2*k, 2*k+4)
        nU = N - 1 - k
        if nU < k - 1: continue
        e = random.randint(0, 4); mo = k * random.choice([1, 3, 5, 7, 9, 11])
        g = mo * 2**e
        if g > 3000: continue
        U = [random.choice([x for x in range(1, 60) if x % 4]) for _ in range(nU)]
        odd = [x for x in range(1, 4*g+50, 2) if gcd(x, g) == 1]
        V = [random.choice(odd) * random.choice([1, 1, 1, 7919]) for _ in range(k)]
        V = [v if gcd(v, g) == 1 and v % 2 else random.choice(odd) for v in V]
        m = mo; b = 2**e
        T = [g*u for u in U] + V
        wins = [j for j in range(g) if d3(N, T, F(1+4*j, 4*g))]
        s = b % k
        done += 1
        if not wins: bad += 1
        if len(wins) < min(s, k-s): cnt_fail += 1
    say(f"c) odd_family random: {done} tables (k∈{{3,5,7}}, g≤3000 full scan of g shifts): no-win {bad}, safe-count<min(s,k-s) {cnt_fail}")

# ---------------- d) H ----------------
def part_d(trials=3000):
    hb = 0; hn = 0; noj = 0; tried = 0
    for _ in range(trials):
        k = random.randint(2, 5); N = random.randint(2*k, 2*k+4)
        nU = N - 1 - k
        U = [random.randint(1, 400) for _ in range(nU)]
        v = random.randint(1, 10**random.randint(1, 12))
        others = []
        while len(others) < random.randint(0, k-1):
            w = random.randint(1, 10**random.randint(1, 12))
            if gcd(w, k) == 1: others.append(w)
        A = min(U)
        y = None
        i = max(0, ceil(F(2*v, N*A) - 1) // 2 - 1)
        for ii in range(i, i+60):
            yy = F(2*ii+1, 2*v)
            if yy >= F(1, N*A) and yy < 1 and d3(N, U, yy): y = yy; break
        if y is None: continue
        tried += 1
        # half_all: designated row distance >= 1/(2k) at every j
        for j in range(k):
            ph = (v*(y+j)/k) % 1
            if min(ph, 1-ph) < F(1, 2*k): hb += 1
        T = [k*u for u in U] + [v] + others
        if not any(d3(N, T, (y+j)/k) for j in range(k)): noj += 1
    say(f"d) H: {tried} random tables with a found half-integer label: half_all violations {hb}, no passing j {noj}")
    # cheap branch
    cb = 0; ct = 0
    for _ in range(trials):
        k = random.randint(2, 5); N = random.randint(2*k, 2*k+4); nU = N-1-k
        A = random.randint(1, 10**random.randint(1, 15))
        U = [A] + [random.randint(A, (N-1)*A) for _ in range(nU-1)]
        lim = N*A//2
        outs = []
        while len(outs) < N-1-nU:
            w = random.randint(1, lim)
            if w % k: outs.append(w)
        T = [k*u for u in U] + outs
        t = (F(1, N*A) + 1) / k
        ct += 1
        if not d3(N, T, t): cb += 1
    say(f"d) H cheap branch (max U≤(N−1)A, 2w≤NA, k∤w, t=(1/(NA)+1)/k): {ct} tables, failures {cb}")

# ---------------- e) T family ----------------
def T_rule(W, x, y, z):
    A = W // 3; v = max(x, y, z); Tb = [W, 2*W, x, y, z]
    if v < 3*A:
        return [F(1+6*A, 18*A)], "small"
    if v < 4*A:
        s = F(5, 2*v); br = "mid"
        assert F(7, 12) <= A*s <= F(5, 6)
    else:
        i = (v + 3*A) // (6*A); s = F(2*i+1, 2*v); br = "far"
        assert F(1, 6) <= A*s <= F(5, 12), (W, v, A*s)
    return [(s+j)/3 for j in range(3)], br

def part_e(trials=5000):
    from collections import Counter
    c = Counter(); fail = 0
    for _ in range(trials):
        W = 3*random.randint(1, 10**random.choice([1, 3, 8, 20]))
        def h():
            while True:
                mode = random.random()
                if mode < 0.3: x = random.randint(1, 3*W)
                elif mode < 0.5: x = random.randint(3*W//3, 5*W//3 + 2)
                else: x = random.randint(1, 10**random.choice([2, 10, 30, 60]))
                if x % 3: return x
        x, y, z = h(), h(), h()
        if random.random() < 0.1: y = x
        if random.random() < 0.05: z = x
        ts, br = T_rule(W, x, y, z)
        Tb = [W, 2*W, x, y, z]
        ok = None
        for n, t in enumerate(ts):
            if 0 < t < 1 and d3(6, Tb, t): ok = n; break
        if ok is None: fail += 1
        else: c[(br, ok)] += 1
    say(f"e) T rule: {trials} random (W,2W,x,y,z): failures {fail}; (branch, shift used) counts {dict(sorted(c.items()))}")
    # 5.1 guard
    allblk = True; solv = True
    for W in range(3, 61, 3):
        Tb = [1, W, 2*W, 2*W-1, 2*W-2]
        if any(d3(6, Tb, F(1+4*j, 4*W)) for j in range(W)): allblk = False
        ts, br = T_rule(W, 1, 2*W-1, 2*W-2)
        if not any(d3(6, Tb, t) for t in ts): solv = False
    say(f"e) §5.1 guard W=3..60 (3|W): every shift (1+4j)/(4W) blocked: {allblk}; T rule solves each table: {solv}")
    Tb = [3, 6, 1, 2, 4]
    say("e) g=3,d=3,U=(1,2),V=(1,2,4): shifts 1/9,4/9,7/9 all blocked:",
        all(not d3(6, Tb, F(1+3*j, 9)) for j in range(3)), "; core 1/3 safe:", d3(6, [1, 2], F(1, 3)),
        "; table passes at 1/5:", d3(6, Tb, F(1, 5)), folds(Tb, F(1, 5)))
    Tb2 = [6, 12, 1, 10, 11]
    say("e) author second guard (6,4,[1,10,11]) at 25/66:", d3(6, Tb2, F(25, 66)),
        "; all shifts (1+4j)/24 blocked:", all(not d3(6, Tb2, F(1+4*j, 24)) for j in range(6)))
    # 5.2
    W = L(48); t0 = F(1770882573854855260801, 5312647721564565782394)
    say("e) §5.2 W=lcm(2..48) =", W, "==442720643463713815200:", W == 442720643463713815200)
    for name, Tb, xyz in [("original", [1, W, W+1, 2*W-1, 2*W], (1, W+1, 2*W-1)),
                          ("variant", [1, W, 2*W, 2*W-1, 2*W-2], (1, 2*W-2, 2*W-1))]:
        ts, br = T_rule(W, *xyz)
        first = next((t for t in ts if d3(6, Tb, t)), None)
        fo, D = folds(Tb, t0)
        say(f"   {name}: T-rule branch {br}, first passing = listed time: {first == t0}; D3(listed) {d3(6, Tb, t0)}; "
            f"fold(2W-1)*6 == D: {fo[Tb.index(2*W-1)]*6 == D}; min fold*6/D = {F(6*min(fo), D)}")

# ---------------- f) D ----------------
def part_f(trials=4000):
    fail = 0
    for _ in range(trials):
        k = random.randint(2, 8); N = 2*k
        g = 2*random.randint(1, 10**random.choice([1, 3, 9]))
        nM = random.randint(0, N-1)
        rows = []
        for _ in range(nM):
            while True:
                u = random.randint(1, 10**6)
                if u % N: break
            rows.append(g*u)
        cs = list(range(0, k-1)) + list(range(k+1, N+1))
        for _ in range(N-1-nM):
            rr = 2*random.randint(0, (g-1)//2) + 1
            c = random.choice(cs)
            rep = rr + c*g
            v = rep + N*g*random.randint(0, 10**8)
            if random.random() < 0.5:
                v = N*g*random.randint(1, 10**8) - rep
            rows.append(v)
        if not d3(N, rows, F(1, 2) + F(1, N*g)): fail += 1
    say(f"f) D direct_band: {trials} random tables (N=4..16, g even, reps r+cg with sign flips): failures {fail}")
    for N in range(8, 21, 2):
        k = N//2; g = L(8*N)
        rows = [g, 2*g] + [abs(1+c*g) for c in range(2-k, k-1)]
        assert len(rows) == N-1
        t = F(1, 2) + F(1, N*g)
        pc = all(gcd(x, y) == 1 for x, y in combinations(rows[2:], 2))
        tri = all(gcdl(c3) == 1 for c3 in combinations(rows, 3))
        two = all(sum(1 for x in rows if x % q == 0) >= 2 for q in range(2, 8*N+1))
        say(f"   N={N}: D3 at 1/2+1/(Ng): {d3(N, rows, t)}; |1+cg| pairwise coprime {pc}; any 3 rows gcd 1 {tri}; every q≤8N has ≥2 multiples {two}")

# ---------------- g) arc criterion ----------------
def part_g(trials=20000):
    mism = 0; eq = 0; vm = 0
    for _ in range(trials):
        N = random.randint(2, 12); g = random.randint(1, 40); d = random.randint(2, 30)
        a = random.randint(1, d-1); v = random.randint(1, 200); j = random.randint(0, g-1)
        if random.random() < 0.3:  # force equality-friendly: N | gd
            d = N * random.randint(1, 5); a = random.randint(1, d-1)
        D = g*d; A = a + d*j
        rr = (A*v) % D; fold = min(rr, D-rr)
        direct = N*fold < D
        if N*fold == D: eq += 1
        if direct != arc_bad(N, v, g, a, d, j): mism += 1
    for _ in range(3000):
        N = random.randint(2, 12); g = random.randint(1, 60); d = random.randint(2, 20)
        a = random.randint(1, d-1); v = random.randint(1, 10**random.randint(1, 9))
        m = random.randint(1, 6); r = random.randint(0, m-1); Lc = random.randint(0, 50)
        brute = 0
        for i in range(Lc):
            A = a + d*(r + m*i); D = g*d; rr = (A*v) % D
            if N*min(rr, D-rr) < D: brute += 1
        if brute != vetoes(N, v, g, a, d, Lc, r, m): vm += 1
    say(f"g) arc criterion vs direct D3: {trials} cases, equality cases {eq}, mismatches {mism}; floor-sum vetoes vs brute: 3000 cases, mismatches {vm}")

# ---------------- h) listed times ----------------
def prev_tables():
    path = "/workspace/work/sweep/key10/a00/PT019-KEY-10-A00/previous.tsv"
    T = {}
    for line in open(path).read().splitlines()[1:]:
        f = line.split("\t")
        if f[0] == "base13": continue
        core = [int(x) for x in f[2].strip("()").split(",") if x.strip()]
        T[f[0]] = (int(f[1]), core + [int(f[3])])
    return T
def part_h():
    T = prev_tables()
    for tag, t, lab in [("base01", F(1, 6), "H"), ("base10", F(641, 1120), "H"), ("base11", F(11573, 22176), "G"), ("base04", F(17, 32), "D")]:
        N, V = T[tag]; assert len(V) == N-1
        fo, D = folds(V, t)
        say(f"h) {tag} N={N} V={V} {lab} t={t}: D3 {d3(N, V, t)}; min fold*N/D = {F(N*min(fo), D)}")
    Lx = L(64)
    X = [1, Lx, Lx+2, 2*Lx, 2*Lx+3, 3*Lx+5, 4*Lx+7]
    t = F(1, 3) - F(1, 8*Lx)
    fo, D = folds(X, t)
    say(f"h) §8.2 X (L=lcm(2..64)): t=1/3−1/(8L) denominator == 8L: {D == 8*Lx}; D3 {d3(8, X, t)}; min fold == L: {min(fo) == Lx}; folds/L = {[str(F(x, Lx)) for x in fo]}")
    say(f"   X three-row gcd set: {sorted(set(gcdl(c) for c in combinations(X, 3)))}; single deletions gcd {[gcdl(X[:i]+X[i+1:]) for i in range(7)]}")
    return X

# ---------------- i) Sol's KEY-9 rule ----------------
def sol_rule(N, V):
    """enumerate scales g = gcd of a nonempty subset (g>1); multiples = rows divisible by g;
    outer rows b with h=g/gcd(g,b); rule fires iff sum ceil(2h/N)/h < 1 (needs >=1 multiple row)."""
    best = None; fired = []
    gs = set()
    for s in range(1, len(V)+1):
        for S in combinations(V, s):
            gg = gcdl(S)
            if gg > 1: gs.add(gg)
    for gg in gs:
        outs = [b for b in V if b % gg]
        val = sum(F(ceil(F(2*(gg//gcd(gg, b)), N)), gg//gcd(gg, b)) for b in outs)
        if best is None or val < best[0]: best = (val, gg, len(V)-len(outs))
        if val < 1: fired.append((gg, str(val)))
    return best, fired, len(gs)
def part_i(X):
    for name, N, V in [("1..5 (N=6)", 6, [1, 2, 3, 4, 5]), ("X (N=8)", 8, X)]:
        best, fired, ng = sol_rule(N, V)
        say(f"i) Sol rule on {name}: {ng} scales g tried; fires for {len(fired)}; minimum sum = {best[0]} at g={'L' if name.startswith('X') and best[1] > 10**10 else best[1]} (#multiple rows {best[2]})"
            + (f"; firing g: {[(('L·'+str(F(x[0], L(64)))) if x[0] > 10**10 else x[0], x[1]) for x in fired][:8]}" if fired else ""))
    g, U, V, B = ten(0)
    N = 10; Tt = [g*u for u in U] + V
    outs = V
    val = sum(F(ceil(F(2*(g//gcd(g, b)), N)), g//gcd(g, b)) for b in outs)
    say(f"i) Sol rule on the ten-person table at scale g (core rows multiples, 5 outer): sum = {val} (fires: {val < 1}) — G is exactly the equality case")

if __name__ == "__main__":
    parts = sys.argv[1:] or list("abcdefghi")
    X = None
    for p in parts:
        if p == "i":
            Lx = L(64); X = [1, Lx, Lx+2, 2*Lx, 2*Lx+3, 3*Lx+5, 4*Lx+7]
            part_i(X)
        else:
            globals()["part_" + p]()
