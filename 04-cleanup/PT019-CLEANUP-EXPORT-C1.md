# PT019-CLEANUP-EXPORT-C1 · PT019 旧卡导出（Opus）

2026-12-09（+08）｜A02 Opus → A03 Hesper｜依清理建议 C1 组；不写入 Project，不删任何文件

**内容：** C1 组 11 份，全部在下面照录。

**来源：** 这 11 份是本席交件时上传到 Project 的本地原件，仍在本席当日的工作目录中，按字节照录，没有重打。
- 上传用的是 `project_write` 的 local_path，按字节上传。
- 各文件的本地修改时间与 Project 中的 created_at 相差在 1 分钟以内。Q001-v3 是例外：本地时间早约 35 分钟，即先写成、后上传。
- `PT019-Q071-A02-SRC.md` 的 SHA（9971d6b2…5fac）与 Project 里 PT019-Q071-A02.md §6 记录的值相同。
- 本卷**没有**把 Project 中的文本逐份回读比对。如需逐字节确认，请以此表的 SHA 对照 Hesper 的 GitHub 存档或 Project 下载件。

**格式（同 Q098）：** 每份文件前有一行 `BEGIN 路径 | sha256 完整值 | bytes 字节数 | final_newline 0或1`，接一个反引号围栏，围栏内是原文逐字节照录，然后是闭合围栏和一行 `END 路径`。文末附整表 SHA256SUMS 与还原脚本。

**还原：** `python3 -I extract_src98.py PT019-CLEANUP-EXPORT-C1.md 输出目录`。脚本逐份核对字节数与 SHA-256，任一不符即停。

| # | 文件 | 字节 | sha256 |
|---|---|---|---|
| 1 | `claude/PT019-Q071-A02-SRC.md` | 146922 | `9971d6b20ed8b903dce41015efdd7ec355f625075121cded6612d3b2dd795fac` |
| 2 | `claude/PT019-Q045-A02.md` | 9996 | `05242f69b2a96c3b6554c87caf4d3d3b21688f85abd283b0c279c72462087106` |
| 3 | `claude/PT019-Q043-A02.md` | 10430 | `3376bdf09149d9e3f391c827af2df5596fd335f910ea8503733e4cff26703295` |
| 4 | `claude/PT019-Q040-A02.md` | 10438 | `3b81bc3b1c1189dfd7427901af4fff01835e6b54535ab17e77a3df637dd07822` |
| 5 | `claude/PT019-Q030-A02-v3.md` | 6340 | `1d23b5c8bad976b1105e2350014e409fe5d32c5320cbc6008ab688cf48cfcc66` |
| 6 | `claude/PT019-Q037-A02.md` | 7870 | `0a28c2d750bc757d0a5a59edf039bc862f996edddfcef0ef04d900647971fd5c` |
| 7 | `claude/PT019-Q001-A02-v3.md` | 8694 | `0559cee7884ef4531a75a4fe5304f011ffb2e840b4f32c362ae8eeb569ecd614` |
| 8 | `claude/PT019-Q016-A02.md` | 10822 | `5370aed79cb5007f09f10141c705c4e839e0c6cc82e3df22c3d621ec5a39c12b` |
| 9 | `claude/PT019-Q009-A02.md` | 16920 | `dac0573967a645a172b75a6ebf196e2edfc8a0b8bd095f26f81b2d1975a0dc14` |
| 10 | `claude/PT019-Q006-A02.md` | 10290 | `10313ab2a3d6c08500096e07ff22030822ffae0e76ec6010b34014df7305c5b0` |
| 11 | `claude/PT019-Q004-A02.md` | 8032 | `6cb225443f3c2f383ccde1d0280e9ff98f84ad740eaf9f8ec30d7a828f50ca6d` |

## 文件

BEGIN claude/PT019-Q071-A02-SRC.md | sha256 9971d6b20ed8b903dce41015efdd7ec355f625075121cded6612d3b2dd795fac | bytes 146922 | final_newline 1
```text
# PT019-Q071-A02-SRC · 源码纯文本归档（Opus）

2026-12-08（+08）｜A02 Opus → A03 Hesper｜应 Q071 第 5 项：zip 无法下载时的纯文本替代

**用法：** 把本文件原样存盘，然后运行 `python3 -I extract_src.py PT019-Q071-A02-SRC.md 输出目录`。脚本按字节还原每个文件，并逐个核对 SHA-256，任一不符即停。`extract_src.py` 本身在 q071/ 下，第一次请手工复制出来。

**格式：** 每个文件以一行 BEGIN 标记开头，标记中写明 path、sha256、bytes、final_newline；以一行 END 标记结束；中间是原文逐行照录。

**路径：** 第一层目录是交件题号。q049/ 下是 Q052、Q055、Q058 三件共用的 N = 6 文件，与 Q049 逐字节相同；q055/ 下是 Q055、Q058 共用的 N = 7 文件；q049/src/ 下的两个是冻结源（548ef333…、45e0ceb3…），原样照录。

~~~~text
==== BEGIN FILE path=q049/chain6.py sha256=53a9bfe5f5f84002ddd18441003223fac82f84d6566487e05f00cbe675cf5c53 bytes=18743 final_newline=1
"""PT019-Q049 (Opus, A02): N = 6 frozen residual R_6 = E_6 and not (d) on all 10 pairs -- composite chain, TEST harness.
Frozen: tfn_sr.py v1.1 (548ef333...), b14_rank2_boundary_v12.py (45e0ceb3...) via m2_first.py (sha checked at import).
n = 5 speeds, H = k_sharp(6) = 4, L1 bounds |h_5| <= 15, |h|_inf <= 19.

 dim L = 0     E0(6): from E_6 on a max-speed pair (i,5) build y in S_i from the folded relation -> nonzero lift   (check e0)
 dim L = 1, 2  G(6)-r dispatch -> rank r = 5 - dim L in {4, 3} saturated kernel, u = A x
               CL6: UMN-r centre theta0 = t w (t: closed 1/5 time for the <= 4 distinct |l.w|; exhaustive search stands in
               for F5), cube rho' = 1/(30 L); C2 order k certified in exact integers; ZR readout attempt (IDEA, sec 7);
               else C3 descent along a short relation (pairwise-reduced kernel basis of x), rank r-1; repeat to rank 2
 dim L = 3     G(6) (Q009) dispatch -> rank 2
 dim L = 4     K1(6): ||g||_2 <= 634^2 checked; R12(6): drop one of 4 independent lifts -> rank-2 auxiliary key (in K_th(6))
 rank 2        UMN centre (F5 stand-in), rho = 1/(30 L); LR2-SQ if |x|_1 > 15 L, else table witness via
               m2_first.witness (pair denominators, then D = 2, 3, ...: stands in for A49-T01)
Integer acceptance 6*min(a u mod D, D - a u mod D) >= D at the end of every path.
usage: chain6.py sample SEED PER_DIM | chain6.py sample-signed SEED PER_DIM (ZR off: signed C1-C3 path only) | chain6.py e0 SEED COUNT | chain6.py edge SEED FAMILIES"""
import sys, os, random, itertools, math
from fractions import Fraction as F
from math import gcd, floor, comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import m2_first as M          # pins the frozen sources
import umn

N, n, H = 6, 5, 4
HN, HI = H * (n - 1) - 1, n * H - 1          # 15, 19
K1BOUND = 3 * H * H + HI * HI + HN * HN     # 634: max squared norm of a lift
USE_ZR = True
STATS = dict(zr_try=0, zr_fire=0, zr_fail=0, zr_fail_ratio=[], c1_hit=0, descents=0)

def nrm(x):
    x = x - floor(x); return min(x, 1 - x)

def dot(a, b): return sum(p * q for p, q in zip(a, b))

def solve(A, u):
    r = len(A[0]); Mx = [[F(A[i][j]) for j in range(r)] + [F(u[i])] for i in range(len(A))]
    piv = []; row = 0
    for c in range(r):
        p = next((i for i in range(row, len(Mx)) if Mx[i][c] != 0), None)
        if p is None: continue
        Mx[row], Mx[p] = Mx[p], Mx[row]
        for i in range(len(Mx)):
            if i != row and Mx[i][c] != 0:
                f = Mx[i][c] / Mx[row][c]; Mx[i] = [a - f * b for a, b in zip(Mx[i], Mx[row])]
        piv.append(c); row += 1
    assert len(piv) == r
    x = [Mx[k][r] / Mx[k][c] for k, c in enumerate(piv)]
    assert all(v.denominator == 1 for v in x); x = [int(v) for v in x]
    assert [dot(A[i], x) for i in range(len(A))] == list(u)
    return x

# ---------------- E0(6) ----------------
def folded_relation(u, i):
    """pair (i, 5): folded deduplicated rows over l != 5 (tfn_sr.fold), a nonzero c in [-4,4]^rows with c.rows = 0 mod d"""
    d, rows = M.SR.fold(u, i, n - 1)
    for c in itertools.product(range(-H, H + 1), repeat=len(rows)):
        if any(c) and dot(c, rows) % d == 0: return d, rows, c
    return d, rows, None

def e0_lift(u, i):
    d, rows, c = folded_relation(u, i)
    assert c is not None                       # E_6 holds on this pair
    y = [0] * (n - 1); used = set()
    for l in range(n - 1):
        x = u[l] % d; f = min(x, d - x); t = rows.index(f)
        if t in used: continue
        used.add(t); y[l] = c[t] if x == f else -c[t]
    assert any(y) and dot(y, u[:-1]) % d == 0 and max(map(abs, y)) <= H
    S = dot(y, u[:-1]); q = S // d; h = list(y) + [-q]; h[i] -= q
    assert dot(h, u) == 0 and any(h) and abs(h[-1]) <= HN and max(map(abs, h)) <= HI
    return tuple(h)

# ---------------- rank-2 endpoint ----------------
def f5_time(v):
    """closed 1/5 time for <= 4 distinct |v| (exhaustive search: stand-in for the signed five-runner selector F5)"""
    c, D = umn.lrc_time(v, 5); return F(c, D)

def certify2(u, A, x):
    A = [tuple(r) for r in A]
    w, v = umn.construct(A); assert len(set(map(abs, v))) <= 4
    t = f5_time(v); th = (t * w[0], t * w[1])
    L = max(abs(a) + abs(b) for a, b in A); rho = F(1, 30 * L)
    assert all(rho * (abs(a) + abs(b)) <= nrm(a * th[0] + b * th[1]) - F(1, 6) for a, b in A)
    if abs(x[0]) + abs(x[1]) > 15 * L:
        tt = M.lr2sq_time(th, rho, x[0], x[1]); a_, D_ = tt.numerator, tt.denominator; how = 'LR2-SQ'
    else:
        a_, D_, _ = M.witness(u); how = 'table'
    assert M.ok_closed(u, a_, D_)
    return how, a_, D_, L

# ---------------- UMN-r centre (rank r >= 3) ----------------
def umn_r(A):
    r = len(A[0]); rk = M.rank_exact
    i, j = next((i, j) for i, j in itertools.combinations(range(n), 2) if rk([A[i], A[j]]) == 2)
    inP = [k for k in range(n) if rk([A[i], A[j], A[k]]) == 2]
    def coords(l):
        for c1, c2 in itertools.combinations(range(r), 2):
            D = A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1]
            if D: return (F(l[c1] * A[j][c2] - l[c2] * A[j][c1], D), F(A[i][c1] * l[c2] - A[i][c2] * l[c1], D))
    reps = []
    for k in inP:
        a, b = coords(A[k]); s = 1 if (b > 0 or (b == 0 and a > 0)) else -1
        reps.append((math.atan2(float(s * b), float(s * a)), k, s, (s * a, s * b)))
    reps.sort(); lines = []
    for ang, k, s, ab in reps:
        if not lines or lines[-1][3][0] * ab[1] - lines[-1][3][1] * ab[0] != 0: lines.append((ang, k, s, ab))
    (_, k1, s1, _), (_, k2, s2, _) = lines[0], lines[1]
    m = [s1 * A[k1][c] + s2 * A[k2][c] for c in range(r)]
    assert all(rk([m, A[k]]) == 2 for k in range(n))
    E = M.int_kernel([m], r)
    # deterministic w = sum_q tau^q e_q: each l_k.w is a nonzero polynomial in tau of degree <= r-2 -> <= 5(r-2) bad tau
    for tau in range(0, 5 * (r - 2) + 1):
        w = [sum(tau ** q * E[q][c] for q in range(len(E))) for c in range(r)]
        if all(dot(A[k], w) != 0 for k in range(n)): break
    else: raise AssertionError('polynomial choice failed')
    v = [dot(A[k], w) for k in range(n)]; assert abs(v[k1]) == abs(v[k2]) and len(set(map(abs, v))) <= 4
    t = f5_time(v); th = [t * c for c in w]
    L = max(sum(map(abs, A[k])) for k in range(n)); rho = F(1, 30 * L)
    assert all(rho * sum(map(abs, A[k])) <= nrm(dot(A[k], th)) - F(1, 6) for k in range(n))
    return th, rho, L, tau

def k_C2(r, rho):
    """B1-15 C2 with rho = p/q: smallest certified k with q^(2k) > r(2k+1)(q^2-4p^2)^k.  Float only PROPOSES k; the
    certificate is exact: (1+a)^k >= sum_{j<=J} C(k,j) a^j with a = 4p^2/(q^2-4p^2), compared in Fractions."""
    p, q = rho.numerator, rho.denominator; a = F(4 * p * p, q * q - 4 * p * p)
    k = 1
    while not (k * math.log1p(float(a)) > math.log(r * (2 * k + 1)) + 1e-9): k = max(k + 1, int(k * 1.2))
    while True:
        s = F(0); term = F(1)
        for j in range(0, 80):
            if j: term = term * (k - j + 1) / j * a
            s += term
            if s > r * (2 * k + 1): return k
        k = int(k * 1.1) + 1

def reduced_relations(x):
    E = [list(e) for e in M.int_kernel([list(x)], len(x))]
    n2 = lambda v: sum(c * c for c in v); changed = True
    while changed:
        changed = False
        for i in range(len(E)):
            for j in range(len(E)):
                if i == j: continue
                qq = round(F(dot(E[i], E[j]), n2(E[j])))
                if qq:
                    c = [p - qq * s for p, s in zip(E[i], E[j])]
                    if n2(c) < n2(E[i]): E[i] = c; changed = True
    for m in E: assert any(m) and dot(m, x) == 0
    return sorted(E, key=lambda v: (sum(map(abs, v)), v))

def ext_unit(x):
    """integer y with y.x = 1 (x primitive), by iterated extended Euclid"""
    y = [0] * len(x); g = 0; coef = []
    for i, xi in enumerate(x):
        if g == 0: g = abs(xi); y = [0] * len(x); y[i] = 1 if xi >= 0 else -1; continue
        a, b = g, xi; s0, s1, t0, t1 = 1, 0, 0, 1
        while b: qq = a // b; a, b = b, a - qq * b; s0, s1 = s1, s0 - qq * s1; t0, t1 = t1, t0 - qq * t1
        if a < 0: a, s0, t0 = -a, -s0, -t0
        y = [s0 * c for c in y]; y[i] += t0; g = a
    assert g == 1 and dot(y, x) == 1
    return y

def zr_readout(x, th0, rho, Mrel):
    """IDEA (sec 7): theta in R x + Z^r  <=>  Mrel.theta in Z^(r-1).  Try the <= 2^(r-1) integer vectors k around Mrel.theta0
    (floor/ceil per coordinate); on each coset line theta_k + s x minimise |theta - theta0|_inf exactly over s (1-D, convex,
    piecewise linear); accept if < rho.  Then t = y.theta mod 1 with y.x = 1.  No denominator search."""
    r = len(x); target = [dot(m, th0) for m in Mrel]
    J = next(J for J in itertools.combinations(range(r), r - 1) if M.rank_exact([[m[c] for c in J] for m in Mrel]) == r - 1)
    best = None
    for k in itertools.product(*[(floor(z), floor(z) + 1) for z in target]):
        # particular solution theta_k with support J
        aug = [[F(m[c]) for c in J] + [F(kk)] for m, kk in zip(Mrel, k)]
        for c in range(r - 1):
            p = next(i for i in range(c, r - 1) if aug[i][c] != 0); aug[c], aug[p] = aug[p], aug[c]
            for i in range(r - 1):
                if i != c and aug[i][c] != 0:
                    f = aug[i][c] / aug[c][c]; aug[i] = [a - f * b for a, b in zip(aug[i], aug[c])]
        thk = [F(0)] * r
        for c, col in enumerate(J): thk[col] = aug[c][r - 1] / aug[c][c]
        a0 = [thk[c] - th0[c] for c in range(r)]
        cand = {F(0)}
        for i, j in itertools.combinations(range(r), 2):
            for sg in (1, -1):
                den = x[i] - sg * x[j]
                if den: cand.add(F(sg * a0[j] - a0[i], den))
        for i in range(r):
            if x[i]: cand.add(F(-a0[i], x[i]))
        for s in cand:
            dlt = max(abs(a0[c] + s * x[c]) for c in range(r))
            if best is None or dlt < best[0]: best = (dlt, [thk[c] + s * x[c] for c in range(r)])
    if best[0] < rho:
        th = best[1]; y = ext_unit(x); t = dot(y, th); t -= floor(t)
        assert all((t * x[c] - th[c]).denominator == 1 for c in range(r))
        return t, best[0]
    return None, best[0]

def chain(u, A, x, log):
    r = len(x)
    while r >= 3:
        th0, rho, L, tau = umn_r(A); k = k_C2(r, rho); Mrel = reduced_relations(x)
        STATS['zr_try'] += 1
        t, dist = zr_readout(x, th0, rho, Mrel) if USE_ZR else (None, F(-1))
        b1 = Mrel[0]; h1 = max(map(abs, b1))
        if t is not None:
            STATS['zr_fire'] += 1
            assert M.ok_closed(u, t.numerator, t.denominator)
            log.append('rank %d: ZR readout fired (dist %.3g < rho=1/%d), t=%d/%d' % (r, float(dist), rho.denominator, t.numerator, t.denominator))
            return t.numerator, t.denominator, 'ZR'
        STATS['zr_fail'] += 1; STATS['zr_fail_ratio'].append(float(rho * sum(map(abs, b1))))
        log.append('rank %d: UMN-r rho=1/%d (tau=%d) k(C2)=%d; ZR failed (dist %.3g); shortest reduced relation |b1|_inf=%d, rho|b1|_1=%.3g'
                   % (r, rho.denominator, tau, k, float(dist), h1, float(rho * sum(map(abs, b1)))))
        if h1 > k: raise SystemExit('C1 hit branch: no relation of height <= k found by reduction (not reached in this TEST)')
        c = list(b1); g = 0
        for z in c: g = gcd(g, z)
        c = [z // g for z in c]
        B = M.int_kernel([c], r); Bm = [[B[q][i] for q in range(r - 1)] for i in range(r)]
        A = [[sum(A[row][i] * Bm[i][q] for i in range(r)) for q in range(r - 1)] for row in range(n)]
        x = solve(A, u); r -= 1; STATS['descents'] += 1
        g = 0
        for z in x: g = gcd(g, z)
        assert g == 1 and all(any(rw) for rw in A) and M.rank_exact(A) == r
    how, a_, D_, L = certify2(u, A, x)
    log.append('rank 2: %s witness %d/%d (L=%d |x|_1=%d 15L=%d)' % (how, a_, D_, L, abs(x[0]) + abs(x[1]), 15 * L))
    return a_, D_, how

# ---------------- dispatch for every dim L ----------------
def handle(u, cl):
    lv = cl['lifts']; d = cl['dimL']; log = []
    if d == 0: raise AssertionError('E0(6) violated: %s' % u)
    if d == 4:
        g = 0
        for v in u: g = gcd(g, v)
        assert sum(v * v for v in u) // (g * g) <= K1BOUND ** 4                   # K1(6): ||g||_2 <= 634^2
        Bl = M.basis_rows(lv); assert len(Bl) == 4
        res = []
        for drop in range(4):
            three = [b for q, b in enumerate(Bl) if q != drop]
            Kk = M.int_kernel(three, n); A = [[Kk[q][i] for q in range(2)] for i in range(n)]; x = solve(A, u)
            how, a_, D_, L = certify2(u, A, x); res.append(how)
            assert M.ok_closed(u, a_, D_)
        log.append('dim 4: K1 ok (|g|^2=%d <= 634^4); R12 four drops: %s' % (sum(v * v for v in u) // (g * g), ','.join(res)))
        return log, res[-1]
    Bl = M.basis_rows(lv); r = n - d
    Kk = M.int_kernel(Bl, n); A = [[Kk[q][i] for q in range(r)] for i in range(n)]; x = solve(A, u)
    a_, D_, how = chain(u, A, x, log)
    assert M.ok_closed(u, a_, D_)
    return log, how

def sample(seed, per):
    rng = random.Random(seed); out = {}; e0n = 0
    for target in (4, 3, 2, 1):
        r = n - target; got = tries = 0
        while got < per and tries < 6000:
            tries += 1
            if r == 1:
                u = sorted(rng.sample(range(33, 400), 5))
            else:
                A0 = [[rng.randint(0, 3) for _ in range(r)] for _ in range(n)]
                x0 = [rng.randint(60, 1500) for _ in range(r)]
                u = sorted(dot(rw, x0) for rw in A0)
            if u[0] <= 0 or len(set(u)) < 5 or u[-1] <= 32: continue
            g = 0
            for v in u: g = gcd(g, v)
            if g != 1: continue
            e, _ = M.entry(u)
            if not e: continue
            lv = M.lifts(u); dl = M.rank_exact(lv) if lv else 0
            h = e0_lift(u, 0); assert h in set(lv); e0n += 1                    # E0(6) constructive check
            if dl != target: continue
            df, _ = M.d_all_fail(u)
            if not df: continue
            log, how = handle(u, dict(lifts=lv, dimL=dl))
            got += 1; out[(target, how)] = out.get((target, how), 0) + 1
            print('u=%s dimL=%d | %s' % (','.join(map(str, u)), dl, ' ; '.join(log)), flush=True)
    print('CHAIN6 seed=%d: R6 inputs certified, by (dim L, final route): %s' % (seed, dict(sorted(out.items()))))
    print('E0(6) constructive lift checked on %d E_6 inputs (pair (1,5)), all nonzero and in L(u)' % e0n)
    fr = STATS['zr_fail_ratio']
    print('ZR (IDEA): tried %d, fired %d, failed %d; on failure rho*|b1|_1 max %.4g; descents %d'
          % (STATS['zr_try'], STATS['zr_fire'], STATS['zr_fail'], max(fr) if fr else float('nan'), STATS['descents']))

def e0(seed, count):
    """E0(6) on random E_6 inputs (not restricted to R_6): for every max-speed pair (i,5) the folded relation lifts"""
    rng = random.Random(seed); done = zero = 0
    while done < count:
        u = sorted(rng.sample(range(1, 3000), 5))
        e, _ = M.entry(u)
        if not e: continue
        lv = set(M.lifts(u))
        for i in range(n - 1): assert e0_lift(u, i) in lv
        done += 1
    print('E0(6) TEST seed=%d: %d random E_6 inputs, all 4 max-speed pairs give a nonzero lift in L(u); dim L = 0 never' % (seed, done))

def edge(seed, fams):
    """rank-2 threshold regression: random rank-2 five-row families; members with |x|_1 in {15L-1, 15L, 15L+1, 15L+2}
    in the open positive cone: LR2-SQ is used only for |x|_1 > 15L; the equality layer goes to the table; all accepted."""
    rng = random.Random(seed); tot = {}
    for _ in range(fams):
        while True:
            A = [(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in range(n)]
            if all(a or b for a, b in A) and M.rank_exact([list(a) for a in A]) == 2: break
        L = max(abs(a) + abs(b) for a, b in A); T = 15 * L
        for X in (T - 1, T, T + 1, T + 2):
            for s in range(-X, X + 1):
                for sg in (1, -1):
                    p = sg * (X - abs(s))
                    if gcd(s, p) != 1: continue
                    u = [a * s + b * p for a, b in A]
                    if min(u) <= 0 or len(set(u)) < 5: continue
                    u = sorted(u); how, a_, D_, _ = certify2(u, A_sorted(A, s, p), (s, p))
                    tot[(X - T, how)] = tot.get((X - T, how), 0) + 1
    for (dx, how), c in sorted(tot.items()):
        assert (how == 'LR2-SQ') == (dx > 0)
    print('EDGE seed=%d families=%d: |x|_1 - 15L -> route counts %s (LR2-SQ only above, equality layer to table, all accepted)'
          % (seed, fams, dict(sorted(tot.items()))))

def A_sorted(A, s, p):
    return sorted(A, key=lambda ab: ab[0] * s + ab[1] * p)

def zr_stress(seed, per):
    """IDEA TEST for ZR on random families (rank 2, 3, 4; five nonzero rows; entries in [-3,3]) and random primitive x.
    Records: fire rate; on failure the value rho*|b1|_1 (b1 = shortest reduced relation); rank 2: LR2-SQ condition => ZR fires."""
    rng = random.Random(seed)
    for r in (2, 3, 4):
        fire = fail = imp_bad = 0; worst = 0.0
        while fire + fail < per:
            A = [[rng.randint(-3, 3) for _ in range(r)] for _ in range(n)]
            if not all(any(rw) for rw in A) or M.rank_exact(A) != r: continue
            if r == 2:
                w, v = umn.construct([tuple(a) for a in A]); t0 = f5_time(v); th0 = [t0 * w[0], t0 * w[1]]
                L = max(sum(map(abs, a)) for a in A); rho = F(1, 30 * L)
            else:
                th0, rho, L, _ = umn_r(A)
            sc = 10 ** rng.randint(1, 5)
            x = [rng.randint(-sc, sc) for _ in range(r)]
            g = 0
            for z in x: g = gcd(g, z)
            if g != 1: continue
            u = [abs(dot(a, x)) for a in A]
            if 0 in u: continue
            Mrel = reduced_relations(x); t, dist = zr_readout(x, th0, rho, Mrel)
            if t is not None:
                fire += 1; assert M.ok_closed(u, t.numerator, t.denominator) if t.numerator else False
            else:
                fail += 1; worst = max(worst, float(rho * sum(map(abs, Mrel[0]))))
                if r == 2 and 2 * rho * (abs(x[0]) + abs(x[1])) > 1: imp_bad += 1
        extra = ('; LR2-SQ condition held but ZR failed: %d' % imp_bad) if r == 2 else ''
        print('ZR-STRESS seed=%d rank %d: %d families/x, fired %d, failed %d, on failure max rho*|b1|_1 = %.4f%s'
              % (seed, r, per, fire, fail, worst, extra), flush=True)

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'sample-signed': USE_ZR = False; a[0] = 'sample'
    {'sample': lambda: sample(int(a[1]), int(a[2])), 'e0': lambda: e0(int(a[1]), int(a[2])),
     'edge': lambda: edge(int(a[1]), int(a[2])), 'zr': lambda: zr_stress(int(a[1]), int(a[2]))}[a[0]]()
==== END FILE path=q049/chain6.py
==== BEGIN FILE path=q049/m2_first.py sha256=ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39 bytes=14433 final_newline=1
"""PT019-M2 first piece (Opus, A02).  N = 6, dim L = 3 (rank-2 residual).  Exact integer / Fraction arithmetic only.

Frozen sources (imported unchanged, sha256 checked at start):
  src/tfn_sr.py                  548ef333...  fold, has_relation, k_sharp, r_bound   (B1-1 entry E(u); FSR constants)
  src/b14_rank2_boundary_v12.py  45e0ceb3...  analyze_omega_2d (exact strip LP -> theta, rho), ok_int

Definitions used (all from the received sources):
  E(u)      B1-1 sec 2: every pair (i, j) has a short relation on folded, deduplicated rows, box H = k_sharp(6) = 4.
  (d)       B1-7 v1.1 sec 4.2: mu_ij = sum over y in Box(k)^(n-1), sum_{l != j} y_l u_l = 0 mod d_ij (unfolded rows l != j),
            of prod c_{y_l}, c_s = (-1)^s C(2k, k+s) / 4^k, k = k_sharp(6) = 4;  (d) passes for the pair iff mu_ij > r_6^k.
            Here mu_ij is computed EXACTLY (Fraction), so Delta = mu_ij - r_6^k is exact (no fixed-point certification needed).
  L(u)      B1-7 v1.1 sec 4.1 / L1: lifts of y in Box(H)^(n-1) \\ 0 with sum_{l<n} y_l u_l = 0 mod (u_i + u_n), pairs (i, n).
  R_6       RUL-001: E(u) and (d) fails for every pair.
  U32       Hesper: all strictly increasing tuples with u_5 <= 32 (TEST coverage only).
  member    S91 sec 0.1: (s, p) primitive, A (s, p) >= 1 componentwise, five speeds pairwise distinct.
  LR2-SQ    S91 sec 2 (ruling 19/20), extended by ruling 54 to any rank-2 family with a certified safe box:
            covered iff 2 rho ||x||_1 > 1 (strict); the equality layer and below go to the finite table.

usage: python3 -I -S -B m2_first.py scan SEED COUNT        # search reachable inputs (TEST)
       python3 -I -S -B m2_first.py piece u1,u2,u3,u4,u5     # full first-piece certificate chain for the family of u
"""
import sys, os, hashlib, itertools, random
from fractions import Fraction as Fr
from math import comb, gcd, floor, ceil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'src')
PIN = {'tfn_sr.py': '548ef3334b0fe64b7155723203fa24c74f096ae9375a5e82f10b8471af2997e2',
       'b14_rank2_boundary_v12.py': '45e0ceb37e8bb23f59df43090e6e98ce3e8262c9b1392a04da1ab719602f8f53'}
for f, h in PIN.items():
    assert hashlib.sha256(open(os.path.join(SRC, f), 'rb').read()).hexdigest() == h, ('frozen source changed', f)
sys.path.insert(0, SRC)
import tfn_sr as SR
import b14_rank2_boundary_v12 as B14

N = 6
n = N - 1
K = SR.k_sharp(N)            # 4
H = K                        # B1-1: H = k_sharp(N)
R6 = SR.r_bound(N)
THR = R6 ** K
C = {s: Fr((-1) ** (s % 2) * comb(2 * K, K + s), 4 ** K) for s in range(-K, K + 1)}
assert K == 4


# ---------------- entry and (d) ----------------
def entry(u):
    for i in range(n):
        for j in range(i + 1, n):
            d, rows = SR.fold(u, i, j)
            if not SR.has_relation(rows, d, H):
                return False, (i + 1, j + 1)
    return True, None


BOXK = list(itertools.product(range(-K, K + 1), repeat=n - 1))


def mu(u, i, j):
    d = u[i] + u[j]
    rows = [u[l] for l in range(n) if l != j]
    tot = Fr(0)
    for y in BOXK:
        if sum(a * b for a, b in zip(y, rows)) % d == 0:
            p = Fr(1)
            for s in y:
                p *= C[s]
            tot += p
    return d, tot


def d_all_fail(u):
    out = []
    for i in range(n):
        for j in range(i + 1, n):
            d, m = mu(u, i, j)
            out.append(((i + 1, j + 1), d, m - THR))
    return all(x[2] <= 0 for x in out), out


# ---------------- exact linear algebra ----------------
def rank_exact(vecs):
    M = [[Fr(x) for x in v] for v in vecs]
    r = 0
    cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r


BOXH = [y for y in itertools.product(range(-H, H + 1), repeat=n - 1) if any(y)]


def lifts(u):
    un = u[-1]
    out = []
    for i in range(n - 1):
        d = u[i] + un
        for y in BOXH:
            S = sum(a * b for a, b in zip(y, u[:-1]))
            if S % d == 0:
                q = S // d
                h = list(y) + [-q]
                h[i] -= q
                assert sum(a * b for a, b in zip(h, u)) == 0
                out.append(tuple(h))
    return out


def basis_rows(vecs):
    """independent subset (greedy) of the lifted vectors"""
    B = []
    for v in sorted(set(vecs), key=lambda h: (max(map(abs, h)), h)):
        if rank_exact(B + [v]) > len(B):
            B.append(v)
    return B


def int_kernel(rows, m):
    """integer kernel of the integer matrix 'rows' (k x m) by unimodular column operations; returns a saturated basis"""
    A = [list(r) for r in rows]
    U = [[int(i == j) for j in range(m)] for i in range(m)]   # columns of U track the operations
    piv_col = 0
    for r in range(len(A)):
        if piv_col >= m:
            break
        while True:
            nz = [c for c in range(piv_col, m) if A[r][c] != 0]
            if not nz:
                break
            c0 = min(nz, key=lambda c: abs(A[r][c]))
            for M_ in (A, U):
                for row in M_:
                    row[piv_col], row[c0] = row[c0], row[piv_col]
            done = True
            for c in range(piv_col + 1, m):
                if A[r][c] != 0:
                    q = A[r][c] // A[r][piv_col]
                    for M_ in (A, U):
                        for row in M_:
                            row[c] -= q * row[piv_col]
                    if A[r][c] != 0:
                        done = False
            if done:
                break
        if any(A[r][c] != 0 for c in range(piv_col, m)):
            piv_col += 1
    ker = [[U[i][c] for i in range(m)] for c in range(piv_col, m)]
    for z in ker:
        for r in rows:
            assert sum(a * b for a, b in zip(r, z)) == 0
    return ker


def minors_gcd(A):
    g = 0
    for i in range(len(A)):
        for j in range(i + 1, len(A)):
            g = gcd(g, A[i][0] * A[j][1] - A[i][1] * A[j][0])
    return g


# ---------------- LR2-SQ readout (S91 sec 2, verbatim construction) ----------------
def sgn(x):
    return (x > 0) - (x < 0)


def lr2sq_time(theta, rho, s, p):
    assert gcd(s, p) == 1
    L1 = abs(s) + abs(p)
    f0 = p * theta[0] - s * theta[1]
    lo, hi = f0 - rho * L1, f0 + rho * L1
    k = ceil(lo)
    assert k <= hi
    tau = (k - f0) / L1
    th = (theta[0] + tau * sgn(p), theta[1] - tau * sgn(s))
    assert p * th[0] - s * th[1] == k
    if s != 0:
        S = abs(s)
        m = 0 if S == 1 else ((-k) * pow(p % S, -1, S)) % S
        t = (th[0] + m) / s
    else:
        t = th[1] / p
    t = t - floor(t)
    assert (s * t - th[0]).denominator == 1 and (p * t - th[1]).denominator == 1
    return t


def ok_closed(u, a, d):
    return 0 < a < d and all(N * min(a * v % d, d - a * v % d) >= d for v in u)


def strict_cnt(u, a, d):
    return all(N * min(a * v % d, d - a * v % d) > d for v in u)


def witness(u):
    """finite-table witness: pair denominators d = u_i + u_j first (S91 convention), then d = 2..; closed threshold"""
    for i in range(len(u)):
        for j in range(i + 1, len(u)):
            d = u[i] + u[j]
            for a in range(1, d):
                if ok_closed(u, a, d):
                    return a, d, 'pair(%d,%d)' % (i + 1, j + 1)
    for d in range(2, 10 ** 6):
        for a in range(1, d):
            if ok_closed(u, a, d):
                return a, d, 'scan'
    return None


# ---------------- modes ----------------
def classify(u):
    u = sorted(u)
    g = 0
    for v in u:
        g = gcd(g, v)
    e, _ = entry(u)
    if not e:
        return dict(u=u, gcd=g, entry=False)
    dfail, dl = d_all_fail(u)
    lv = lifts(u)
    dimL = rank_exact(lv) if lv else 0
    return dict(u=u, gcd=g, entry=True, d_fail=dfail, dlist=dl, dimL=dimL, lifts=lv)


def scan(seed, count):
    rng = random.Random(seed)
    tried = hit = 0
    while tried < count:
        P = [rng.randint(-3, 3) for _ in range(n)]
        Q = [rng.randint(-3, 3) for _ in range(n)]
        x, y = rng.randint(30, 300), rng.randint(30, 300)
        if gcd(x, y) != 1:
            continue
        u = sorted(p * x + q * y for p, q in zip(P, Q))
        if u[0] <= 0 or len(set(u)) < n or u[-1] <= 32:
            continue
        g = 0
        for v in u:
            g = gcd(g, v)
        if g != 1:
            continue
        tried += 1
        c = classify(u)
        if c['entry'] and c['dimL'] == 3:
            print('dimL=3 u=%s entry=1 d_all_fail=%d max_Delta=%s' % (
                ','.join(map(str, c['u'])), c['d_fail'], float(max(x[2] for x in c['dlist']))), flush=True)
            hit += c['d_fail']
    print('SCAN seed=%d tried=%d reachable(dimL=3, entry, (d) fails all pairs)=%d' % (seed, tried, hit))


def piece(u):
    out = []
    pr = lambda *a: out.append(' '.join(str(x) for x in a))
    c = classify(u)
    u = c['u']
    pr('# PT019-M2 first piece, N=6, k_sharp=H=%d, r_6=%s, r_6^k=%s' % (K, R6, THR))
    pr('## 1 entry evidence for u =', u)
    pr('gcd(u) =', c['gcd'], '; u_5 =', u[-1], '> 32 (outside U32 TEST range):', u[-1] > 32)
    pr('E(u) (B1-1, tfn_sr.fold/has_relation, H=4):', c['entry'])
    assert c['entry']
    for (pair, d, De) in c['dlist']:
        pr('  (d) pair %s d=%d Delta=mu-r^k=%s (%.6g) -> %s' % (pair, d, De, float(De), 'FAIL' if De <= 0 else 'PASS'))
    pr('(d) fails for every pair:', c['d_fail'])
    assert c['d_fail']
    pr('lifted relations (pairs (i,5), y in Box(4)^4):', len(c['lifts']), '; dim L(u) =', c['dimL'])
    assert c['dimL'] == 3
    Bl = basis_rows(c['lifts'])
    pr('independent lifted relations (height-first):', Bl)
    ker = int_kernel(Bl, n)
    assert len(ker) == 2
    A = [(ker[0][i], ker[1][i]) for i in range(n)]
    g = minors_gcd(A)
    pr('## 2 saturated basis A (rows = (alpha_i, beta_i)), gcd of 2x2 minors =', g)
    assert g == 1
    # solve u = A x
    sol = None
    for (i, j) in itertools.combinations(range(n), 2):
        det = A[i][0] * A[j][1] - A[i][1] * A[j][0]
        if det:
            s = Fr(u[i] * A[j][1] - u[j] * A[i][1], det)
            p = Fr(A[i][0] * u[j] - A[j][0] * u[i], det)
            sol = (s, p)
            break
    s, p = sol
    assert s.denominator == 1 and p.denominator == 1
    s, p = int(s), int(p)
    assert [a * s + b * p for a, b in A] == u and gcd(s, p) == 1
    pr('A =', A, '; x = (s, p) =', (s, p), '; u = A x checked; gcd(s, p) = 1')
    for h in Bl:
        assert all(sum(h[l] * A[l][col] for l in range(n)) == 0 for col in (0, 1))
    pr('every independent lifted relation annihilates both columns of A: True')
    kind, info = B14.analyze_omega_2d([tuple(r) for r in A], N)
    pr('## 3 strict margin certificate (B1-14 v1.3 exact strip LP, b14 v12):', kind)
    assert kind == 'LR2-SQ'
    theta, rho = info['theta'], info['rho']
    pr('theta =', theta, '; eta* =', info['eta'], '; rho =', rho, '; 1/(2 rho) =', 1 / (2 * rho))
    for a, b in A:
        lhs = rho * (abs(a) + abs(b))
        v = a * theta[0] + b * theta[1]
        nv = min(v - floor(v), 1 - (v - floor(v)))
        assert lhs <= nv - Fr(1, N)
    pr('box condition rho*|l_i|_1 <= ||l_i . theta|| - 1/6 checked for all 5 rows (exact)')
    pr('## 4 readout for u (ruling 54: need 2 rho ||x||_1 > 1):', 2 * rho * (abs(s) + abs(p)), '> 1:', 2 * rho * (abs(s) + abs(p)) > 1)
    assert 2 * rho * (abs(s) + abs(p)) > 1
    t = lr2sq_time(theta, rho, s, p)
    a_, d_ = t.numerator, t.denominator
    pr('t = %s ; integer check N*min(r, d-r) >= d: %s ; strict: %s' % (t, ok_closed(u, a_, d_), strict_cnt(u, a_, d_)))
    assert ok_closed(u, a_, d_)
    # finite table
    X = floor(1 / (2 * rho))
    pr('## 5 finite table: primitive (s,p), A x >= 1, ||x||_1 <= 1/(2 rho) (=%s, so ||x||_1 <= %d)' % (1 / (2 * rho), X))
    mem = dup = 0
    rows_out = []
    in_u32 = 0
    for S_ in range(-X, X + 1):
        for P_ in range(-(X - abs(S_)), X - abs(S_) + 1):
            if gcd(S_, P_) != 1:
                continue
            v = [a * S_ + b * P_ for a, b in A]
            if min(v) < 1:
                continue
            w = witness(sorted(v))
            assert w is not None and ok_closed(v, w[0], w[1])
            if len(set(v)) < n:
                dup += 1
                rows_out.append(('DUP', S_, P_, sorted(v), w))
            else:
                mem += 1
                in_u32 += max(v) <= 32
                rows_out.append(('MEM', S_, P_, sorted(v), w))
    pr('members below threshold: %d (u_max <= 32: %d) ; duplicate-speed records: %d ; every one has an integer closed witness, fail 0' % (mem, in_u32, dup))
    # LR2-SQ self-test above threshold
    rng = random.Random(20261207)
    st = 0
    while st < 2000:
        S_, P_ = rng.randint(-10 ** 9, 10 ** 9), rng.randint(-10 ** 9, 10 ** 9)
        if gcd(S_, P_) != 1 or 2 * rho * (abs(S_) + abs(P_)) <= 1:
            continue
        v = [a * S_ + b * P_ for a, b in A]
        if 0 in v:
            continue
        tt = lr2sq_time(theta, rho, S_, P_)
        assert ok_closed([abs(x) for x in v], tt.numerator, tt.denominator)
        st += 1
    for S_ in range(-3 * X, 3 * X + 1):
        for P_ in range(-3 * X, 3 * X + 1):
            if gcd(S_, P_) != 1 or 2 * rho * (abs(S_) + abs(P_)) <= 1:
                continue
            v = [a * S_ + b * P_ for a, b in A]
            if 0 in v:
                continue
            tt = lr2sq_time(theta, rho, S_, P_)
            assert ok_closed([abs(x) for x in v], tt.numerator, tt.denominator)
            st += 1
    pr('LR2-SQ readout self-test above threshold (random |s|,|p| <= 1e9 and full window ||x||_inf <= 3X): %d, fail 0 (TEST)' % st)
    return out, rows_out


if __name__ == '__main__':
    if sys.argv[1] == 'scan':
        scan(int(sys.argv[2]), int(sys.argv[3]))
    elif sys.argv[1] == 'piece':
        u = list(map(int, sys.argv[2].split(',')))
        out, rows = piece(u)
        print('\n'.join(out))
        if len(sys.argv) > 3:
            with open(sys.argv[3], 'w') as fh:
                fh.write('kind\ts\tp\tspeeds\ta\td\twhere\n')
                for kd, S_, P_, v, w in rows:
                    fh.write('%s\t%d\t%d\t%s\t%d\t%d\t%s\n' % (kd, S_, P_, ','.join(map(str, v)), w[0], w[1], w[2]))
==== END FILE path=q049/m2_first.py
==== BEGIN FILE path=q049/umn.py sha256=e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0 bytes=2615 final_newline=1
"""TEST of Theorem UMN (UM(N) <= LRC(N-1)) on random and boxed row sets.
Construction: sort row directions by angle in [0, pi); take the two smallest consecutive lines, representatives a, b with
those angles; m = a + b; w = primitive integer normal of m; v_k = l_k . w (all nonzero, |v_a| = |v_b|).
Then find t = c/D with (N-1)*min(c v mod D, D - c v mod D) >= D for every v (closed 1/(N-1); exists by LRC(N-1)),
by exhaustive search over D = 1, 2, ... (TEST stand-in for the signed selector), and check STRICT N*min(...) > D for all rows.
usage: umn.py N COUNT ENTRYMAX SEED"""
import sys, random, math
from fractions import Fraction as F
def det(a, b): return a[0] * b[1] - a[1] * b[0]
def construct(S):
    reps = []
    for l in S:
        a = l if (l[1] > 0 or (l[1] == 0 and l[0] > 0)) else (-l[0], -l[1])
        reps.append((math.atan2(a[1], a[0]), a))
    # distinct lines, exact comparison by cross product
    lines = []
    for ang, a in sorted(reps):
        if not lines or det(lines[-1], a) != 0:
            lines.append(a)
    assert len(lines) >= 2
    a, b = lines[0], lines[1]
    m = (a[0] + b[0], a[1] + b[1])
    assert all(det(m, l) != 0 for l in S), 'consecutive-lines lemma violated'
    g = math.gcd(abs(m[0]), abs(m[1])); w = (-m[1] // g, m[0] // g)
    v = [l[0] * w[0] + l[1] * w[1] for l in S]
    assert all(x != 0 for x in v)
    return w, v
def lrc_time(vals, n):
    vals = sorted(set(abs(x) for x in vals))
    D = 1
    while True:
        D += 1
        for c in range(1, D):
            if all(n * min(c * x % D, D - c * x % D) >= D for x in vals):
                return c, D
def run(N, count, E, seed):
    rng = random.Random(seed); done = 0; maxD = 0; distinct_hist = {}
    while done < count:
        S = []
        while len(S) < N - 1:
            l = (rng.randint(-E, E), rng.randint(-E, E))
            if l == (0, 0) or any(l == s or l == (-s[0], -s[1]) for s in S): continue
            S.append(l)
        if all(det(S[0], s) == 0 for s in S[1:]): continue
        w, v = construct(S)
        k = len(set(abs(x) for x in v)); distinct_hist[k] = distinct_hist.get(k, 0) + 1
        c, D = lrc_time(v, N - 1)
        assert all(N * min(c * x % D, D - c * x % D) > D for x in v), ('not strict', S)
        maxD = max(maxD, D); done += 1
    print('UMN N=%d rows=%d random sets=%d entries<=%d: construction valid, strict point t*w found for all; '
          'distinct |v| counts=%s; max D=%d' % (N, N - 1, count, E, dict(sorted(distinct_hist.items())), maxD))
if __name__ == '__main__':
    run(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
==== END FILE path=q049/umn.py
==== BEGIN FILE path=q049/src/tfn_sr.py sha256=548ef3334b0fe64b7155723203fa24c74f096ae9375a5e82f10b8471af2997e2 bytes=10490 final_newline=1
"""TF-N Fourier short-relation reduction (S88, Opus).  Lemma FSR(N, k), its constants, readout and tests.  v1.1

v1.1 (chair 14:44, Kimi first review): routing remark corrected - the pigeonhole clause is per pair and uses the folded,
deduplicated row count n'_ij, NOT N-2 (counterexample N=6, u=(1,99,101,199,201), pair d=100: n'=1, 5 < 100, a=50 is a
strict witness, the input is NOT forwarded; mode 'regress').  Notation r = s^2 (rational); --ilp checks the frozen solver.

Setting.  N >= 3 runners, speeds u_1 < ... < u_{N-1} (positive integers).  For a pair i < j put d = u_i + u_j; then
u_j = -u_i (mod d), so at t = a/d the pair has equal distance.  Fold: the rows are the classes
c_l = min(u_l mod d, d - u_l mod d) of the speeds l != j; dedupe equal classes -> n' <= N-2 distinct rows w.
Lemma FSR.  Let k >= 1 and a rational r >= sin^2(pi/N) with  (C(2k,k)/4^k)^(N-2) > r^k
            (r = 3/4 works for every N >= 3, giving the coarse condition (2k+1)^(-(N-2)) > (3/4)^k).
            If no row is 0 and no nonzero h in [-k, k]^(n') has h.w = 0 (mod d), then some a in [1, d-1] has
            N ||a u_l / d|| > 1 for every speed l (strict, hence also closed).
Readout.   Exact ILP in x = (a, k_1..k_{n'}):  1 <= a <= d-1,  d+1 <= N (a w_l - d k_l) <= (N-1) d - 1, solved by the S81
           exhaustive solver (tf5_ip2.ip_solve, frozen SHA-256 below); under FSR it never returns 'empty'.  Node bound
           (S81-SLICE): at most prod_{m=2}^{n'+1} (B(m) + 1),  B(m) = (2m+3)(m+1) m ceil(sqrt(2^(m-1))) + 1, independent of d.
Routing.   An input is handled here if SOME pair (i, j) passes the FSR test; it goes to the short-relation branch (Neon)
           iff EVERY pair fails, i.e. for every pair: a row is 0, or a nonzero h in [-k,k]^(n'_ij) has h.w = 0 (mod d_ij).
           Pigeonhole: if d_ij < (k+1)^(n'_ij) such an h exists (so that pair fails).  Since n'_ij <= N-2, a pair failed by
           pigeonhole has d_ij < (k+1)^(N-2), but d_ij < (k+1)^(N-2) alone does NOT make the pair fail.
python3 -I -S -B tfn_sr.py table NMAX
python3 -I -S -B tfn_sr.py test N COUNT SEED UMIN UMAX [--ilp SOLVER_DIR]
python3 -I -S -B tfn_sr.py regress [--ilp SOLVER_DIR]
"""
import sys
import os
import random
import hashlib
from fractions import Fraction as Fr
from math import comb, isqrt, gcd

PI_UP = Fr(355, 113)          # pi < 355/113
FROZEN_SOLVER = 'e280f402debd5fbc547481581c59cf2198a6cdf93beade130e7ab9f49da36c19'   # tf5_ip2.py (S81; same file as R4 v1.1)
SCAN_MAX = 50000              # tests: pairs with d <= SCAN_MAX are also checked by a full scan of a


def sin_up(x):
    """upper bound of sin x for 0 <= x: x - x^3/6 + x^5/120 (Taylor, valid for all x >= 0)"""
    return x - x ** 3 / 6 + x ** 5 / 120


def s_bound(N):
    """rational s >= sin(pi/N): sin increasing on [0, pi/2] and pi/N < 355/(113 N) <= pi/2 for N >= 3 ... use min with 1"""
    return min(Fr(1), sin_up(PI_UP / N))


def r_bound(N):
    """rational r = s_N^2 >= sin^2(pi/N)  (s_N itself is a rational upper bound of sin(pi/N); sin(pi/N) is irrational in general)"""
    return s_bound(N) ** 2


def k_crude(N):
    n = N - 2
    k = 1
    while not ((2 * k + 1) ** n * 3 ** k < 4 ** k):
        k += 1
    return k


def k_sharp(N):
    n = N - 2
    r = r_bound(N)
    k = 1
    while not (Fr(comb(2 * k, k), 4 ** k) ** n > r ** k):
        k += 1
    return k


def B(m):
    r = isqrt(2 ** (m - 1))
    if r * r < 2 ** (m - 1):
        r += 1
    return (2 * m + 3) * (m + 1) * m * r + 1


def node_bound(dim):
    p = 1
    for m in range(2, dim + 1):
        p *= B(m) + 1
    return p


def fold(u, i, j):
    d = u[i] + u[j]
    rows = sorted({min(x % d, d - x % d) for l, x in enumerate(u) if l != j})
    return d, rows


def has_relation(rows, d, k):
    """nonzero h in [-k,k]^len(rows) with h.rows = 0 (mod d)?  meet in the middle"""
    if any(r == 0 for r in rows):
        return True
    n = len(rows)
    h1, h2 = rows[:n // 2], rows[n // 2:]

    def sums(part):
        out = {}
        vals = [(0, True)]
        for r in part:
            vals = [((v + t * r) % d, z and t == 0) for v, z in vals for t in range(-k, k + 1)]
        for v, z in vals:
            out[v] = out.get(v, 0) | (1 if z else 2)       # bit 1: from h = 0, bit 2: from some h != 0
        return out
    A, Bm = sums(h1), sums(h2)
    for v, fa in A.items():
        fb = Bm.get((-v) % d)
        if fb is None:
            continue
        if (fa & 2) or (fb & 2):
            return True
    return False


def strict_witness(u, d, N):
    for a in range(1, d):
        if all(N * min(a * x % d, d - a * x % d) > d for x in u):
            return a
    return None


def ilp_readout(T, u, d, rows, N):
    n = len(rows)
    G, h = [], []
    G.append([-1] + [0] * n); h.append(-1)
    G.append([1] + [0] * n); h.append(d - 1)
    for l, w in enumerate(rows):
        e = [0] * n
        e[l] = N * d
        G.append([-N * w] + e); h.append(-(d + 1))
        e2 = [0] * n
        e2[l] = -N * d
        G.append([N * w] + e2); h.append((N - 1) * d - 1)
    T.NODES[0] = 0
    x = T.ip_solve(G, h)
    return (None if x is None else x[0]), T.NODES[0]


def load_solver(sdir):
    h = hashlib.sha256(open(os.path.join(sdir, 'tf5_ip2.py'), 'rb').read()).hexdigest()
    if h != FROZEN_SOLVER:
        raise SystemExit('frozen solver changed: tf5_ip2.py %s' % h)
    sys.path.insert(0, os.path.abspath(sdir))
    import tf5_ip2
    return tf5_ip2


REGRESS = [   # (label, N, speeds, expected routing)
    ('KIMI-d100', 6, (1, 99, 101, 199, 201), 'handled'),     # chair 14:44: d = 100 < (k+1)^(N-2) = 625 but n' = 1
    ('SMALL-forward', 6, (1, 2, 3, 4, 5), 'short'),          # every pair has a short relation
    ('SMALL7-forward', 7, (3, 7, 11, 20, 41, 52), 'short'),
]


def pair_report(u, N, k, T):
    out, any_ok = [], False
    for i in range(N - 1):
        for j in range(i + 1, N - 1):
            d, rows = fold(u, i, j)
            n1 = len(rows)
            pig = d < (k + 1) ** n1
            rel = has_relation(rows, d, k)
            if pig:
                assert rel, ('pigeonhole without relation', u, i, j)
            line = 'pair=%d,%d d=%d n1=%d rows=%s pigeon=%d small_vs_N-2=%d relation=%d' % (
                i, j, d, n1, ','.join(map(str, rows)), pig, d < (k + 1) ** (N - 2), rel)
            if not rel:
                any_ok = True
                wa = strict_witness(u, d, N)
                assert wa is not None, ('FSR VIOLATED', N, u, i, j)
                line += ' first_strict_a=%d' % wa
                if T is not None:
                    aa, nodes = ilp_readout(T, u, d, rows, N)
                    assert aa is not None and all(N * min(aa * x % d, d - aa * x % d) > d for x in u), ('ILP', u, i, j)
                    line += ' ilp_a=%d nodes=%d' % (aa, nodes)
            out.append(line)
    return out, any_ok


def main(a):
    if a[0] == 'table':
        print('N  n=N-2  k_crude(r=3/4)  k_sharp  r_N=s_N^2(upper)  A=(C(2k,k)/4^k)^n  r_N^k        box(2k+1)^n  pigeon_if_n1=n  ILP_dim  node_bound(S81)')
        for N in range(3, int(a[1]) + 1):
            n = N - 2
            ks = k_sharp(N)
            A = Fr(comb(2 * ks, ks), 4 ** ks) ** n
            print('%-2d %-6d %-15d %-8d %-17.6f %-18.6g %-12.6g %-12d %-15d %-8d %d' % (
                N, n, k_crude(N), ks, float(r_bound(N)), float(A), float(r_bound(N) ** ks),
                (2 * ks + 1) ** n, (ks + 1) ** n, n + 1, node_bound(n + 1)))
        return
    if a[0] == 'regress':
        T = load_solver(a[a.index('--ilp') + 1]) if '--ilp' in a else None
        for label, N, u, want in REGRESS:
            k = k_sharp(N)
            lines, ok = pair_report(list(u), N, k, T)
            route = 'handled' if ok else 'short'
            assert want is None or route == want, (label, route)
            print('REGRESS %s N=%d k=%d u=%s route=%s' % (label, N, k, ','.join(map(str, u)), route))
            for l in lines:
                print('  ' + l)
        print('REGRESS END cases=%d ok' % len(REGRESS))
        return
    if a[0] == 'test':
        N, count, seed, umin, umax = map(int, a[1:6])
        T = None
        if '--ilp' in a:
            T = load_solver(a[a.index('--ilp') + 1])
        k = k_sharp(N)
        rng = random.Random(seed)
        handled = short = pairs_ok = pairs_rel = pig = small_pass = 0
        maxnodes = 0
        for _ in range(count):
            u = sorted(rng.sample(range(umin, umax + 1), N - 1))
            g = 0
            for x in u:
                g = gcd(g, x)
            if g != 1:
                continue
            any_ok = False
            for i in range(N - 1):
                for j in range(i + 1, N - 1):
                    d, rows = fold(u, i, j)
                    rel = has_relation(rows, d, k)
                    if d < (k + 1) ** len(rows):
                        pig += 1
                        assert rel, ('pigeonhole without relation', u, i, j)
                    elif d < (k + 1) ** (N - 2) and not rel:
                        small_pass += 1                    # Kimi-type: d below the N-2 bound, yet the pair passes
                    if rel:
                        pairs_rel += 1
                        continue
                    pairs_ok += 1
                    any_ok = True
                    if d <= SCAN_MAX or T is None:
                        wa = strict_witness(u, d, N)        # independent of the ILP
                        assert wa is not None, ('FSR VIOLATED', N, u, i, j)
                    if T is not None:
                        aa, nodes = ilp_readout(T, u, d, rows, N)
                        assert aa is not None and all(N * min(aa * x % d, d - aa * x % d) > d for x in u), ('ILP', u, i, j)
                        maxnodes = max(maxnodes, nodes)
            handled += any_ok
            short += not any_ok
        print('FSRTEST N=%d k=%d seed=%d speeds in [%d,%d]: inputs %d ; handled (some pair passes) %d ; short-relation branch %d ; '
              'passing pairs %d (strict witness for all; full scan when d <= %d%s) ; pairs with a relation %d '
              '(pigeonhole d < (k+1)^n1: %d, all confirmed) ; passing pairs with d < (k+1)^(N-2): %d' % (
                  N, k, seed, umin, umax, handled + short, handled, short, pairs_ok, SCAN_MAX,
                  (', ILP readout ok, max nodes %d' % maxnodes) if T is not None else '', pairs_rel, pig, small_pass))
        return
    raise SystemExit(__doc__)


if __name__ == '__main__':
    main(sys.argv[1:])
==== END FILE path=q049/src/tfn_sr.py
==== BEGIN FILE path=q049/src/b14_rank2_boundary_v12.py sha256=45e0ceb37e8bb23f59df43090e6e98ce3e8262c9b1392a04da1ab719602f8f53 bytes=19578 final_newline=1
#!/usr/bin/env python3
"""b14_rank2_boundary_v12.py — PT-008 TF-N B1-14 v1.2 定稿配套脚本（Neon，纯 stdlib，python3 -I -S -B）
相对 v2 (daccad9d...) 改动（对齐主席裁定 31 与 B1-14 v1.2 定稿）:
  1. b3_1d_shear_segment 保留未拆分实线闭区间 (x_lo, x_hi) 与全弧长 ell = x_hi - x_lo；
  2. b3_1d_readout 门槛以上（SR-1，S' >= S_main）直接在未拆分实线区间 [D*x_lo, D*x_hi] 上取命中整数 c* 再取模 D；
     门槛以下（G2）在拆分后的各不卷绕单段上分别按自身端点判定；
  3. S' = 1, K >= 2 时显式直接取 b = 0（a = a0, D = K）；
  4. selftest 增补跨 0/1 卷绕闭弧 SR-1 实线区间回读与 S'=1, K>=2 直取 b=0 的回归用例（6/6）。
用法:
  python3 -I -S -B b14_rank2_boundary_v12.py selftest
  python3 -I -S -B b14_rank2_boundary_v12.py check N a1,b1;a2,b2;...
"""
import math, sys
from fractions import Fraction


def xgcd(a, b):
    """Return (g, x, y) with g = gcd(|a|, |b|) >= 0 and a*x + b*y = g."""
    if b == 0:
        return (abs(a), 1 if a >= 0 else -1, 0)
    g, x1, y1 = xgcd(b, a % b)
    return (g, y1, x1 - (a // b) * y1)


def fold(x, d):
    r = x % d
    return r if r <= d - r else d - r


def ok_int(u, N, a, d):
    """Closed threshold check: 0 < a < d and N * fold_d(a * u_i) >= d for all i."""
    return 0 < a < d and all(N * fold(a * v, d) >= d for v in u)


def clip_poly_halfplane(poly, a, b, c):
    """Exact 2D convex polygon clipping by a*y + b*x <= c (Fraction)."""
    if not poly:
        return []
    val = lambda pt: a * pt[0] + b * pt[1] - c
    if len(poly) == 1:
        return poly if val(poly[0]) <= 0 else []
    if len(poly) == 2:
        p0, p1 = poly
        v0, v1 = val(p0), val(p1)
        if v0 <= 0 and v1 <= 0:
            return [p0, p1]
        if v0 > 0 and v1 > 0:
            return []
        t = v0 / (v0 - v1)
        inter = (p0[0] + t * (p1[0] - p0[0]), p0[1] + t * (p1[1] - p0[1]))
        if v0 <= 0:
            return [p0] if p0 == inter else [p0, inter]
        return [p1] if inter == p1 else [inter, p1]
    out = []
    n = len(poly)
    for i in range(n):
        p0, p1 = poly[i], poly[(i + 1) % n]
        v0, v1 = val(p0), val(p1)
        if v0 <= 0:
            out.append(p0)
            if v1 > 0:
                t = v0 / (v0 - v1)
                out.append((p0[0] + t * (p1[0] - p0[0]), p0[1] + t * (p1[1] - p0[1])))
        elif v1 <= 0:
            t = v0 / (v0 - v1)
            out.append((p0[0] + t * (p1[0] - p0[0]), p0[1] + t * (p1[1] - p0[1])))
    clean = []
    for pt in out:
        if not clean or pt != clean[-1]:
            clean.append(pt)
    if len(clean) > 1 and clean[0] == clean[-1]:
        clean.pop()
    return clean


def poly_dim(poly):
    if not poly:
        return -1
    if len(poly) == 1:
        return 0
    if len(poly) == 2:
        return 0 if poly[0] == poly[1] else 1
    y0, x0 = poly[0]
    y1, x1 = poly[1]
    for y2, x2 in poly[2:]:
        if (y1 - y0) * (x2 - x0) - (x1 - x0) * (y2 - y0) != 0:
            return 2
    return 1


def poly_endpoints_1d(poly):
    pts = sorted(set(poly))
    return pts[0], pts[-1]


def exact_lp_max_eta(A, ks, N):
    """Exact 3-variable LP (y, x, eta) for a single 2D integer strip P(ks) ONLY (poly_dim == 2).
    Returns (eta*, (y*, x*)) where (y*, x*) is the (y, x)-projection of an optimal 3D LP vertex."""
    ineqs = [
        (Fraction(-1), Fraction(0), Fraction(0), Fraction(0)),
        (Fraction(1), Fraction(0), Fraction(0), Fraction(1)),
        (Fraction(0), Fraction(-1), Fraction(0), Fraction(0)),
        (Fraction(0), Fraction(1), Fraction(0), Fraction(1)),
    ]
    invN = Fraction(1, N)
    for (al, be), k in zip(A, ks):
        ineqs.append((Fraction(al), Fraction(be), Fraction(1), Fraction(k) + 1 - invN))
        ineqs.append((Fraction(-al), Fraction(-be), Fraction(1), Fraction(-k) - invN))
    best_eta, best_pt = Fraction(-1), None
    m = len(ineqs)
    for i in range(m):
        a1, b1, c1, d1 = ineqs[i]
        for j in range(i + 1, m):
            a2, b2, c2, d2 = ineqs[j]
            for l in range(j + 1, m):
                a3, b3, c3, d3 = ineqs[l]
                det = a1 * (b2 * c3 - b3 * c2) - b1 * (a2 * c3 - a3 * c2) + c1 * (a2 * b3 - a3 * b2)
                if det == 0:
                    continue
                det_eta = a1 * (b2 * d3 - b3 * d2) - b1 * (a2 * d3 - a3 * d2) + d1 * (a2 * b3 - a3 * b2)
                eta = det_eta / det
                if eta < 0 or eta <= best_eta:
                    continue
                det_y = d1 * (b2 * c3 - b3 * c2) - b1 * (d2 * c3 - d3 * c2) + c1 * (d2 * b3 - d3 * b2)
                det_x = a1 * (d2 * c3 - d3 * c2) - d1 * (a2 * c3 - a3 * c2) + c1 * (a2 * d3 - a3 * d2)
                y, x = det_y / det, det_x / det
                if all(ia * y + ib * x + ic * eta <= id_ for ia, ib, ic, id_ in ineqs):
                    best_eta, best_pt = eta, (y, x)
    return best_eta, best_pt


def apply_shear_matrix(A, M):
    """Compute A' = A * M^(-1) for M = [[am, bm], [cm, dm]] in SL_2(Z)."""
    (am, bm), (cm, dm) = M
    assert am * dm - bm * cm == 1
    return [(al * dm - be * cm, -al * bm + be * am) for al, be in A]


def b3_1d_shear_segment(p0, p1, A=None):
    """Given 1D closed segment [p0, p1] in [0, 1]^2 (p0 != p1), compute SL_2(Z) matrix M = [[am, bm], [cm, dm]]
    mapping the line to horizontal y' = a0/K (mod 1), keep unsplit real-line closed interval [x_lo, x_hi]
    (for SR-1 full-length readout), and split into non-wrapping closed arcs in [0, 1] (for per-segment G2)."""
    dy = p1[0] - p0[0]
    dx = p1[1] - p0[1]
    L = math.lcm(dy.denominator, dx.denominator)
    ny, nx = int(dx * L), int(-dy * L)
    g = math.gcd(abs(ny), abs(nx))
    am, bm = ny // g, nx // g
    if am < 0 or (am == 0 and bm < 0):
        am, bm = -am, -bm
    g1, dm, u = xgcd(am, bm)
    assert g1 == 1
    cm = -u
    assert am * dm - bm * cm == 1
    M = ((am, bm), (cm, dm))
    y_const = am * p0[0] + bm * p0[1]
    assert y_const == am * p1[0] + bm * p1[1]
    y_mod = y_const - math.floor(y_const)
    a0, K = y_mod.numerator, y_mod.denominator
    x0 = cm * p0[0] + dm * p0[1]
    x1 = cm * p1[0] + dm * p1[1]
    lo, hi = (x0, x1) if x0 < x1 else (x1, x0)
    ell = hi - lo
    if ell >= 1:
        arcs = [(Fraction(0), Fraction(1))]
    else:
        L_mod = lo - math.floor(lo)
        R_mod = hi - math.floor(lo)
        if R_mod <= 1:
            arcs = [(L_mod, R_mod)]
        else:
            arcs = [(L_mod, Fraction(1)), (Fraction(0), R_mod - 1)]
    A_prime = apply_shear_matrix(A, M) if A is not None else None
    zero_in_arc = any(L_a == 0 or R_a == 1 for L_a, R_a in arcs)
    if K == 1:
        S_main = max(2, math.ceil(2 / ell)) if zero_in_arc else max(2, math.ceil(1 / ell))
    else:
        S_main = math.ceil(1 / ell)
    return {
        "M": M, "A_prime": A_prime, "a0": a0, "K": K,
        "x_lo": lo, "x_hi": hi, "arcs": arcs, "ell": ell,
        "S_main": S_main, "zero_in_arc": zero_in_arc,
    }


def b3_1d_g2_classes(info, S_prime):
    """For fixed S' >= 1, classify residue classes r_K in {0..K-1} into G2-covered vs G2-miss
    using each split non-wrapping segment individually. Uncovered classes remain residual."""
    K, arcs = info["K"], info["arcs"]
    if K == 1 and S_prime == 1:
        return [], [0]
    D = K * S_prime
    hit_cls, miss_cls = [], []
    for rK in range(K):
        found = None
        for L_a, R_a in arcs:
            cmin = math.ceil(D * L_a)
            cmax = math.floor(D * R_a)
            if K == 1:
                c_lo = max(1, cmin)
                c_hi = min(S_prime - 1, cmax)
                if c_lo <= c_hi:
                    found = c_lo
                    break
            else:
                cstar = cmin + ((rK - cmin) % K)
                if cstar <= cmax:
                    found = cstar % D
                    break
        if found is not None:
            hit_cls.append((rK, found))
        else:
            miss_cls.append(rK)
    return hit_cls, miss_cls


def b3_1d_readout(info, s, p):
    """Full B3-1D readout for primitive (s, p):
      1. Transform (s', p')^T = M * (s, p)^T.
      2. Sign dispatch on s': s'=0 -> FINITE_S0; s'<0 -> (S', p'_eff)=(-s', -p'); s'>0 -> (s', p').
      3. K == 1 and S' == 1 -> RESIDUAL_S1.
      4. SR-1 (S' >= S_main): find hit integer c* on UNSPLIT real interval [D*x_lo, D*x_hi] of full length
         D*ell >= K, then reduce c_use = c* mod D.
      5. G2 (1 <= S' < S_main): judge each split non-wrapping segment individually; misses -> G2_MISS (residual).
      6. Back-substitution: when K >= 2 and S' == 1, directly take b = 0 (a = a0, D = K).
    """
    assert math.gcd(s, p) == 1
    (am, bm), (cm, dm) = info["M"]
    s_pr = am * s + bm * p
    p_pr = cm * s + dm * p
    assert math.gcd(s_pr, p_pr) == 1
    if s_pr == 0:
        return "FINITE_S0", None
    if s_pr < 0:
        S_pr, p_eff = -s_pr, -p_pr
    else:
        S_pr, p_eff = s_pr, p_pr
    K, a0 = info["K"], info["a0"]
    if K == 1 and S_pr == 1:
        return "RESIDUAL_S1", None
    D = K * S_pr
    rK = (a0 * p_eff) % K
    c_use = None
    is_sr1 = S_pr >= info["S_main"]
    if is_sr1:
        # Unsplit real-line interval [x_lo, x_hi] with full length ell
        cmin = math.ceil(D * info["x_lo"])
        cmax = math.floor(D * info["x_hi"])
        if K == 1:
            for cand in range(cmin, cmax + 1):
                if cand % S_pr != 0:
                    c_use = cand % S_pr
                    break
        else:
            cstar = cmin + ((rK - cmin) % K)
            assert cstar <= cmax
            c_use = cstar % D
    else:
        # Per-segment check on split non-wrapping closed arcs
        for L_a, R_a in info["arcs"]:
            cmin = math.ceil(D * L_a)
            cmax = math.floor(D * R_a)
            if K == 1:
                c_lo = max(1, cmin)
                c_hi = min(S_pr - 1, cmax)
                if c_lo <= c_hi:
                    c_use = c_lo
                    break
            else:
                cstar = cmin + ((rK - cmin) % K)
                if cstar <= cmax:
                    c_use = cstar % D
                    break
    if c_use is None:
        return "G2_MISS", None
    if K == 1:
        b = (c_use * pow(p_eff % S_pr, -1, S_pr)) % S_pr
        assert 1 <= b <= S_pr - 1
        a = b
    else:
        if S_pr == 1:
            b = 0
        else:
            assert (c_use - a0 * p_eff) % K == 0
            t = (c_use - a0 * p_eff) // K
            b = (t * pow(p_eff % S_pr, -1, S_pr)) % S_pr
        a = a0 + K * b
        assert 1 <= a <= D - 1 and a % K == a0
    return ("SR1" if is_sr1 else "G2"), (a, D)


def b3_0d_congruence_check(pts):
    """Exact finite congruence check mod Q = lcm(q_j) over primitive directions gcd(s, p, Q) = 1."""
    reps, Q = [], 1
    for y, x in pts:
        qj = math.lcm(y.denominator, x.denominator)
        reps.append((int(y * qj), int(x * qj), qj))
        Q = math.lcm(Q, qj)
    tot = cov = 0
    uncov = []
    for s in range(Q):
        for p in range(Q):
            if math.gcd(math.gcd(s, p), Q) != 1:
                continue
            tot += 1
            if any((p * pj - s * rj) % qj == 0 for pj, rj, qj in reps):
                cov += 1
            elif len(uncov) < 5:
                uncov.append((s, p))
    return Q, tot, cov, uncov, reps


def b3_0d_bezout_readout(pts, s, p):
    """Given finite rational points pts and primitive (s, p), find first point (p_j/q_j, r_j/q_j)
    satisfying q_j | (p * p_j - s * r_j), and return Bezout witness (a, d) = ((u0*p_j + v0*r_j) mod q_j, q_j)."""
    assert math.gcd(s, p) == 1
    g, u0, v0 = xgcd(s, p)
    assert g == 1 and u0 * s + v0 * p == 1
    for y, x in pts:
        qj = math.lcm(y.denominator, x.denominator)
        pj, rj = int(y * qj), int(x * qj)
        if (p * pj - s * rj) % qj == 0:
            a = (u0 * pj + v0 * rj) % qj
            assert (s * a - pj) % qj == 0 and (p * a - rj) % qj == 0
            return (a, qj)
    return None


def analyze_omega_2d(A, N):
    """Exact decomposition of Omega_2D in [0, 1]^2 by integer strips (N includes stationary runner, len(A) = N - 1)."""
    assert len(A) == N - 1
    invN = Fraction(1, N)
    leaves = []
    init_poly = [(Fraction(0), Fraction(0)), (Fraction(1), Fraction(0)),
                 (Fraction(1), Fraction(1)), (Fraction(0), Fraction(1))]

    def dfs(row_idx, poly, ks):
        if not poly:
            return
        if row_idx == len(A):
            leaves.append((poly, tuple(ks)))
            return
        al, be = A[row_idx]
        vals = [al * pt[0] + be * pt[1] for pt in poly]
        for k in range(math.floor(min(vals)) - 1, math.ceil(max(vals)) + 1):
            p1 = clip_poly_halfplane(poly, al, be, Fraction(k) + 1 - invN)
            if not p1:
                continue
            p2 = clip_poly_halfplane(p1, -al, -be, Fraction(-k) - invN)
            if p2:
                dfs(row_idx + 1, p2, ks + [k])

    dfs(0, init_poly, [])
    if not leaves:
        return "EMPTY", None

    best_eta, best_theta, best_rho = Fraction(0), None, Fraction(0)
    segs_1d, pts_0d = [], set()
    for poly, ks in leaves:
        d = poly_dim(poly)
        if d == 2:
            eta, pt = exact_lp_max_eta(A, ks, N)
            if eta > best_eta:
                best_eta, best_theta = eta, pt
                best_rho = min(
                    min(al * pt[0] + be * pt[1] - (k + invN), (k + 1 - invN) - (al * pt[0] + be * pt[1]))
                    / (abs(al) + abs(be))
                    for (al, be), k in zip(A, ks)
                )
        elif d == 1:
            segs_1d.append((poly_endpoints_1d(poly), ks))
        elif d == 0:
            y, x = poly[0]
            pts_0d.add((y - math.floor(y), x - math.floor(x)))

    if best_eta > 0:
        return "LR2-SQ", {"eta": best_eta, "theta": best_theta, "rho": best_rho, "T": math.ceil(1 / (2 * best_rho))}
    if segs_1d:
        best_1d = None
        for (p0, p1), ks in segs_1d:
            info = b3_1d_shear_segment(p0, p1, A=A)
            if best_1d is None or info["ell"] > best_1d["ell"]:
                best_1d = info
        return "B3-1D", best_1d
    pts_sorted = sorted(pts_0d)
    Q, tot, cov, uncov, _ = b3_0d_congruence_check(pts_sorted)
    return "B3-0D", {"pts": pts_sorted, "Q": Q, "tot_prim": tot, "covered": cov, "uncovered_sample": uncov}


def selftest():
    # TEST 1: Chairman's 3-point 0D congruence example + Bezout witness readout
    pts3 = [(Fraction(1, 2), Fraction(0)), (Fraction(0), Fraction(1, 2)), (Fraction(1, 2), Fraction(1, 2))]
    Q, tot, cov, uncov, _ = b3_0d_congruence_check(pts3)
    assert Q == 2 and tot == 3 and cov == 3 and not uncov
    for s, p in ((1, 2), (2, 1), (3, 5), (-7, 4), (5, -9)):
        a, d = b3_0d_bezout_readout(pts3, s, p)
        assert (a, d) == (1, 2)
    print(f"TEST1_0D_CHAIR_3PT_BEZOUT PASS: Q={Q} covered={cov}/{tot} bezout_5cases=OK")

    # TEST 2: Exact LP on F_V #408 (N=7, 6 rows)
    A_408 = [(-1, -1), (-1, 2), (-4, 0), (-5, 0), (-7, -1), (-9, -2)]
    k2, info2 = analyze_omega_2d(A_408, 7)
    assert k2 == "LR2-SQ" and info2["eta"] == Fraction(4, 21) and info2["rho"] == Fraction(4, 231)
    print(f"TEST2_FV408 PASS: kind={k2} eta={info2['eta']} rho={info2['rho']} T={info2['T']} theta={info2['theta']}")

    # TEST 3: Exact LP on thin 2D family (N=7)
    A_thin = [(1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (0, 1)]
    k3, info3 = analyze_omega_2d(A_thin, 7)
    assert k3 == "LR2-SQ" and info3["eta"] == Fraction(1, 42) and info3["rho"] == Fraction(1, 210)
    print(f"TEST3_THIN_2D PASS: kind={k3} eta={info3['eta']} rho={info3['rho']} T={info3['T']}")

    # TEST 4: B3-1D full end-to-end (K >= 2, including explicit S'=1 -> b=0)
    A_1d_k7 = [(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (0, 1)]
    seg_info = b3_1d_shear_segment((Fraction(0), Fraction(1, 7)), (Fraction(-5, 7), Fraction(6, 7)), A=A_1d_k7)
    assert seg_info["K"] == 7 and seg_info["a0"] == 1 and seg_info["ell"] == Fraction(5, 7) and seg_info["S_main"] == 2
    br0, w0 = b3_1d_readout(seg_info, 1, -1)  # s' = 0
    assert br0 == "FINITE_S0" and w0 is None
    # Explicit S'=1, K=7 case: (s, p) = (2, -1) => s' = 1, p' = -2 -> b=0, (a,D)=(1,7)
    br_s1, w_s1 = b3_1d_readout(seg_info, 2, -1)
    assert br_s1 == "G2" and w_s1 == (1, 7) and ok_int([al * 2 - be for al, be in A_1d_k7], 7, 1, 7)
    checked_1d = 0
    for s, p in ((2, 3), (-5, 2), (1, 100), (-3, -4), (2, -1), (1, 0)):
        if math.gcd(s, p) != 1:
            continue
        br, w = b3_1d_readout(seg_info, s, p)
        if w is not None:
            u = [al * s + be * p for al, be in A_1d_k7]
            assert ok_int(u, 7, w[0], w[1]), f"FAIL {(s, p)} -> {w}"
            checked_1d += 1
    hit_g2, miss_g2 = b3_1d_g2_classes(seg_info, 1)
    assert len(hit_g2) + len(miss_g2) == 7 and len(hit_g2) >= 5
    print(f"TEST4_B3_1D_K7_FULL PASS: M={seg_info['M']} a0/K={seg_info['a0']}/{seg_info['K']} "
          f"S'=1->b=0:(1,7) G2(S'=1)={len(hit_g2)}/7 readout_verified={checked_1d}")

    # TEST 5: B3-1D with K == 1 (no beta'_i == 0 row)
    A_k1 = [(0, 1), (1, 1), (1, 2)]
    seg_k1 = b3_1d_shear_segment((Fraction(0), Fraction(1, 4)), (Fraction(0), Fraction(3, 8)), A=A_k1)
    assert seg_k1["K"] == 1 and seg_k1["a0"] == 0 and not seg_k1["zero_in_arc"] and seg_k1["S_main"] == 8
    br_s1k, w_s1k = b3_1d_readout(seg_k1, 1, 5)
    assert br_s1k == "RESIDUAL_S1" and w_s1k is None
    k1_checked = 0
    for s, p, exp_br in ((3, 2, "G2"), (-3, 4, "G2"), (8, 3, "SR1"), (-9, 5, "SR1"), (11, -7, "SR1")):
        br, w = b3_1d_readout(seg_k1, s, p)
        assert br == exp_br and w is not None
        u = [al * s + be * p for al, be in A_k1]
        assert ok_int(u, 4, w[0], w[1])
        k1_checked += 1
    print(f"TEST5_B3_1D_K1_ZERO_SAFE PASS: K=1 zero_in_arc=False S_main={seg_k1['S_main']} "
          f"S'=1->RESIDUAL_S1 verified_G2_SR1={k1_checked}")

    # TEST 6: Wrapping closed segment across 0/1 under SR-1 on unsplit real-line interval [x_lo, x_hi]
    # A = (1, 0), (2, 0), (3, 0), (1, 1) for N=5 on y = 2/5 (K=5, a0=2):
    # ||y||=2/5, ||2y||=1/5, ||3y||=1/5 all >= 1/5; ||y + x|| >= 1/5 => x in [-1/5, 2/5] (full length ell=3/5, S_main=2).
    # Split pieces are [4/5, 1] (len 1/5 < 1/2) and [0, 2/5] (len 2/5 < 1/2): neither split piece alone hits S'=2,
    # while unsplit real interval [-1/5, 2/5] has full length 3/5 >= 1/2 and guarantees SR-1 hit for ALL S' >= 2!
    A_wrap = [(1, 0), (2, 0), (3, 0), (1, 1)]
    seg_w = b3_1d_shear_segment((Fraction(2, 5), Fraction(-1, 5)), (Fraction(2, 5), Fraction(2, 5)), A=A_wrap)
    assert seg_w["K"] == 5 and seg_w["a0"] == 2 and seg_w["ell"] == Fraction(3, 5) and len(seg_w["arcs"]) == 2
    assert seg_w["S_main"] == 2
    wrap_checked = 0
    for s, p in ((2, 1), (2, 3), (2, 5), (2, 7), (2, 9), (-2, 3), (3, 5)):
        br, w = b3_1d_readout(seg_w, s, p)
        assert br == "SR1" and w is not None
        u = [al * s + be * p for al, be in A_wrap]
        assert ok_int(u, 5, w[0], w[1]), f"WRAP FAIL {(s, p)} -> {w}"
        wrap_checked += 1
    print(f"TEST6_WRAP_UNSPLIT_SR1 PASS: ell={seg_w['ell']} split_pieces={seg_w['arcs']} S_main={seg_w['S_main']} verified={wrap_checked}")


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] == "selftest":
        selftest()
    elif sys.argv[1] == "check":
        N = int(sys.argv[2])
        A = [tuple(map(int, r.split(","))) for r in sys.argv[3].split(";")]
        k, info = analyze_omega_2d(A, N)
        print(f"RESULT N={N} kind={k} info={info}")
==== END FILE path=q049/src/b14_rank2_boundary_v12.py
==== BEGIN FILE path=q052/zrd4.py sha256=175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011 bytes=10623 final_newline=1
"""PT019-Q052 (Opus, A02): ZR-D(4) -- exact LLL (delta = 3/4) on the rank-3 relation lattice x^perp cap Z^4, frozen certificate
constant kappa_3 = 1/5, and the failure bound 4 rho^2 ||b1||_2^2 <= 75 (rho = 1/(30L): ||b1||_2^2 <= 16875 L^2).  TEST harness.
Rank 3 uses exact Lagrange reduction (ZR-D(3), signed: rho^2 ||b1||_2^2 <= 1).
modes:
  lll SEED COUNT        random primitive x in Z^4 (and Z^3 for Lagrange): exact reduction, checker for size/Lovasz conditions,
                        swap count vs the potential bound, kappa inequality 25 ||lam^T M||^2 >= ||b1||^2 ||lam||^2 on random lam
  stress SEED COUNT     random rank-4 / rank-3 five-row families, UMN-r centre, ZR with the frozen bases; on failure check
                        the frozen inequality, record the worst ratio
  chain SEED PER_DIM    R_6 inputs with dim L = 1, 2: the no-scan chain (rank 4: ZR/LLL, rank 3: ZR/Lagrange, rank 2:
                        LR2-SQ / table); no C1 rational search, no C2 order
  const                 numeric (TEST) value of the sharper constant min sigma_min(diag(1, 2^-1/2, 1/2) U(mu)) over |mu| <= 1/2,
                        and max ||U^-1||_2, max ||U^-1||_F"""
import sys, os, random, itertools, math
from fractions import Fraction as F
from math import gcd, floor, log
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chain6 as C
M = C.M
DELTA = F(3, 4)
KAPPA3 = F(1, 5)                      # frozen certificate constant
dot = C.dot
def n2(v): return sum(c * c for c in v)

# ---------------- exact Gram-Schmidt, LLL, Lagrange ----------------
def gso(B):
    Bs, D = [], []; mu = [[F(0)] * len(B) for _ in B]
    for i, b in enumerate(B):
        v = [F(c) for c in b]
        for j in range(i):
            mu[i][j] = dot(b, Bs[j]) / D[j]
            v = [a - mu[i][j] * c for a, c in zip(v, Bs[j])]
        Bs.append(v); D.append(sum(c * c for c in v))
    return mu, D

def gram_dets(B):
    mu, D = gso(B); out = []; p = F(1)
    for d in D: p *= d; out.append(p)
    assert all(v.denominator == 1 for v in out)
    return [int(v) for v in out]

def lll(B):
    """textbook LLL, delta = 3/4, exact rationals.  Size reduction uses q = floor(mu + 1/2), so |mu| <= 1/2 afterwards."""
    B = [list(b) for b in B]; k = 1; swaps = 0
    d0 = gram_dets(B); phi0 = 1
    for v in d0[:-1]: phi0 *= v
    while k < len(B):
        for j in range(k - 1, -1, -1):
            mu, D = gso(B); q = floor(mu[k][j] + F(1, 2))
            if q: B[k] = [a - q * c for a, c in zip(B[k], B[j])]
        mu, D = gso(B)
        if D[k] >= (DELTA - mu[k][k - 1] ** 2) * D[k - 1]: k += 1
        else: B[k], B[k - 1] = B[k - 1], B[k]; swaps += 1; k = max(k - 1, 1)
    return B, swaps, phi0

def is_lll(B):
    mu, D = gso(B)
    size = all(abs(mu[i][j]) <= F(1, 2) for i in range(len(B)) for j in range(i))
    lov = all(D[k] >= (DELTA - mu[k][k - 1] ** 2) * D[k - 1] for k in range(1, len(B)))
    return size and lov, mu, D

def lagrange(b1, b2):
    b1, b2 = list(b1), list(b2)
    if n2(b1) > n2(b2): b1, b2 = b2, b1
    while True:
        q = floor(F(dot(b1, b2), n2(b1)) + F(1, 2))
        b2 = [a - q * c for a, c in zip(b2, b1)]
        if n2(b2) < n2(b1): b1, b2 = b2, b1; continue
        break
    assert 2 * abs(dot(b1, b2)) <= n2(b1) <= n2(b2)
    return [b1, b2]

def relation_basis(x):
    """frozen basis of x^perp cap Z^r: saturated integer kernel (m2_first.int_kernel), then LLL (r = 4) or Lagrange (r = 3)"""
    E = M.int_kernel([list(x)], len(x))
    if len(x) == 3: R = lagrange(*E)
    elif len(x) == 4:
        R, _, _ = lll(E); ok, _, _ = is_lll(R); assert ok
    else: raise ValueError
    for m in R: assert any(m) and dot(m, x) == 0
    assert M.rank_exact(R) == len(x) - 1
    return R

def failure_ok(r, rho, b1):
    """frozen failure inequality: r = 4: 4 rho^2 ||b1||^2 <= 3/kappa_3^2 = 75;  r = 3 (ZR-D(3)): rho^2 ||b1||^2 <= 1"""
    if r == 4: return 4 * rho * rho * n2(b1) * KAPPA3 ** 2 <= 3, float(4 * rho * rho * n2(b1) / 75)
    return rho * rho * n2(b1) <= 1, float(rho * rho * n2(b1))

# ---------------- modes ----------------
def mode_lll(seed, count):
    rng = random.Random(seed); worst_kappa = 9.0; maxsw = 0; maxratio = 0.0; done = 0
    while done < count:
        sc = 10 ** rng.randint(1, 9); x = [rng.randint(-sc, sc) for _ in range(4)]
        g = 0
        for z in x: g = gcd(g, z)
        if g != 1: continue
        E = M.int_kernel([x], 4); R, sw, phi0 = lll(E); ok, mu, D = is_lll(R); assert ok
        assert gram_dets(R)[-1] == n2(x)                           # covolume^2 = ||x||^2 (x primitive, saturated)
        bound = log(phi0) / log(4 / 3) if phi0 > 1 else 0
        assert sw <= bound + 1e-9; maxsw = max(maxsw, sw); maxratio = max(maxratio, sw / bound if bound else 0)
        assert D[0] == n2(R[0]) and min(D) >= D[0] / 4                 # min D_ii >= ||b1||/2
        for _ in range(50):
            lam = [rng.randint(-50, 50) for _ in range(3)]
            if not any(lam): continue
            v = [sum(lam[q] * R[q][c] for q in range(3)) for c in range(4)]
            assert 25 * n2(v) >= n2(R[0]) * n2(lam)                  # kappa_3 = 1/5 (here for integer lam; proof: all real lam)
            worst_kappa = min(worst_kappa, math.sqrt(n2(v) / (n2(R[0]) * n2(lam))))
        done += 1
    print('LLL seed=%d: %d primitive x in Z^4 (|x| up to 1e9): exact LLL reduced (size, Lovasz 3/4) all; det^2 = |x|^2 all; '
          'min D >= |b1|/2 all; swaps max %d, max swaps/log_{4/3}(Phi0) = %.3f; kappa check 25|lam^T M|^2 >= |b1|^2|lam|^2 '
          'on %d lam: min observed ratio %.4f (frozen 1/5 = 0.2)' % (seed, count, maxsw, maxratio, 50 * count, worst_kappa))

def mode_stress(seed, count):
    rng = random.Random(seed)
    for r in (4, 3):
        fire = fail = 0; worst = 0.0
        while fire + fail < count:
            A = [[rng.randint(-3, 3) for _ in range(r)] for _ in range(5)]
            if not all(any(rw) for rw in A) or M.rank_exact(A) != r: continue
            th0, rho, L, _ = C.umn_r(A)
            sc = 10 ** rng.randint(1, 8); x = [rng.randint(-sc, sc) for _ in range(r)]
            g = 0
            for z in x: g = gcd(g, z)
            if g != 1: continue
            u = [abs(dot(a, x)) for a in A]
            if 0 in u: continue
            R = relation_basis(x); t, dist = C.zr_readout(x, th0, rho, R)
            if t is not None:
                fire += 1; assert t.numerator and M.ok_closed(u, t.numerator, t.denominator)
            else:
                fail += 1; ok, ratio = failure_ok(r, rho, R[0]); assert ok, ('ZR-D failure bound violated', A, x)
                worst = max(worst, ratio)
        print('STRESS seed=%d rank %d: %d (family, x), ZR fired %d, failed %d; on failure frozen inequality held in all; '
              'worst ratio to the bound %.4f (%s)' % (seed, r, count, fire, fail, worst,
              '4 rho^2 |b1|^2 / 75' if r == 4 else 'rho^2 |b1|^2 / 1'), flush=True)

def chain_noscan(u, A, x, log_):
    r = len(x)
    while r >= 3:
        th0, rho, L, tau = C.umn_r(A); R = relation_basis(x)
        t, dist = C.zr_readout(x, th0, rho, R)
        if t is not None:
            assert M.ok_closed(u, t.numerator, t.denominator)
            log_.append('rank %d: ZR(%s) fired, t=%d/%d' % (r, 'LLL' if r == 4 else 'Lagrange', t.numerator, t.denominator))
            STATS['fire'] += 1
            return t.numerator, t.denominator, 'ZR'
        b1 = R[0]; ok, ratio = failure_ok(r, rho, b1); assert ok
        STATS['fail'] += 1; STATS['worst%d' % r] = max(STATS.get('worst%d' % r, 0), ratio)
        log_.append('rank %d: ZR failed, b1=%s (|b1|_inf=%d, bound ratio %.3f) -> C3' % (r, b1, max(map(abs, b1)), ratio))
        g = 0
        for z in b1: g = gcd(g, z)
        assert g == 1                                               # basis vector of a saturated lattice
        B = M.int_kernel([b1], r); Bm = [[B[q][i] for q in range(r - 1)] for i in range(r)]
        A = [[sum(A[row][i] * Bm[i][q] for i in range(r)) for q in range(r - 1)] for row in range(5)]
        x = C.solve(A, u); r -= 1
        assert all(any(rw) for rw in A) and M.rank_exact(A) == r
    how, a_, D_, L = C.certify2(u, A, x)
    log_.append('rank 2: %s %d/%d' % (how, a_, D_))
    return a_, D_, how
STATS = dict(fire=0, fail=0)

def mode_chain(seed, per):
    C.chain = chain_noscan
    rng = random.Random(seed); out = {}
    for target in (2, 1):
        r = 5 - target; got = tries = 0
        while got < per and tries < 8000:
            tries += 1
            A0 = [[rng.randint(0, 3) for _ in range(r)] for _ in range(5)]
            x0 = [rng.randint(60, 1500) for _ in range(r)]
            u = sorted(dot(rw, x0) for rw in A0)
            if u[0] <= 0 or len(set(u)) < 5 or u[-1] <= 32: continue
            g = 0
            for v in u: g = gcd(g, v)
            if g != 1 or not M.entry(u)[0]: continue
            lv = M.lifts(u); dl = M.rank_exact(lv) if lv else 0
            if dl != target or not M.d_all_fail(u)[0]: continue
            log_, how = C.handle(u, dict(lifts=lv, dimL=dl))
            got += 1; out[(target, how)] = out.get((target, how), 0) + 1
            print('u=%s dimL=%d | %s' % (','.join(map(str, u)), dl, ' ; '.join(log_)), flush=True)
    print('NOSCAN-CHAIN seed=%d: R6 inputs certified by (dim L, route): %s; ZR fired %d, failed %d; worst failure ratio: '
          'rank 4 %.4f, rank 3 %.4f; C1 rational search 0, C2 order not used'
          % (seed, dict(sorted(out.items())), STATS['fire'], STATS['fail'], STATS.get('worst4', 0), STATS.get('worst3', 0)))

def mode_const():
    import numpy as np
    s2 = 1 / math.sqrt(2); W = np.diag([1, s2, 0.5]); best = 9; worstinv = 0; worstF = 0
    grid = np.linspace(-0.5, 0.5, 41)
    for a in grid:
        for b in grid:
            for c in grid:
                U = np.array([[1, a, b], [0, 1, c], [0, 0, 1]])
                best = min(best, np.linalg.svd(W @ U, compute_uv=False)[-1])
                Ui = np.linalg.inv(U); worstinv = max(worstinv, np.linalg.norm(Ui, 2)); worstF = max(worstF, np.linalg.norm(Ui))
    print('CONST (TEST, grid 41^3 over |mu| <= 1/2): min sigma_min(diag(1,2^-1/2,1/2) U) = %.4f; max ||U^-1||_2 = %.4f '
          '(proof bound sqrt(65)/4 = %.4f); max ||U^-1||_F = %.4f; 1/(2 max||U^-1||_2) = %.4f; 2/sqrt(65) = %.4f'
          % (best, worstinv, math.sqrt(65) / 4, worstF, 1 / (2 * worstinv), 2 / math.sqrt(65)))

if __name__ == '__main__':
    a = sys.argv[1:]
    {'lll': lambda: mode_lll(int(a[1]), int(a[2])), 'stress': lambda: mode_stress(int(a[1]), int(a[2])),
     'chain': lambda: mode_chain(int(a[1]), int(a[2])), 'const': mode_const}[a[0]]()
==== END FILE path=q052/zrd4.py
==== BEGIN FILE path=q055/g1.py sha256=e6ade9a2fe7009ccfb70054376abde31dbfc1444083295915b824ebe49340b17 bytes=7758 final_newline=1
"""PT019-Q055 (Opus, A02): G1 -- exact LLL (delta = 3/4) on the rank-4 relation lattice x^perp cap Z^5 (x in Z^5 primitive),
kappa_4 >= 2 sqrt2 / sqrt457 > 1/8 (frozen 1/8), ZR failure bound rho ||b1||_2 <= 1/kappa_4 = 8 (rho = 1/(42L): ||b1||_2 <= 336 L).
TEST harness only.  Reuses zrd4.py (Q052: gso, lll, is_lll, gram_dets -- dimension-free code) and chain6.zr_readout (coset ZR,
dimension-free); the N = 7 centre for the stress mode is chain7.umn_r (Q045; exhaustive closed-1/6 time stands in for A49-T01).
modes:
  lll SEED COUNT     random primitive x in Z^5: exact LLL, (S) and (Lv), det(M M^T) = |x|^2, min D >= |b1|/(2 sqrt2),
                     swaps <= log_{4/3}(d1 d2 d3), kappa check 64 |lam^T M|^2 >= |b1|^2 |lam|^2 on random integer lam
  inv SEED COUNT     exact check (Fractions) of the closed form of U^-1 (six off-diagonal entries) and its bounds
                     1/2,1/2,1/2,3/4,3/4,9/8 on random rational mu in [-1/2,1/2] and on all 64 vertices; Frobenius^2 <= 457/64
                     with equality at an explicit vertex
  const SEED COUNT   numeric (TEST) min sigma_min(diag(1, 2^-1/2, 1/2, 2^-3/2) U(mu)) and max ||U^-1||_2 over the mu box
  stress SEED COUNT  rank-5 six-row families (entries in [-3,3]), centre theta0 (N = 7 UMN-r), rho = 1/(42L), ZR with the LLL basis;
                     on output: integer acceptance 7 min >= D; on failure: frozen inequality rho^2 |b1|^2 / 64 <= 1"""
import sys, os, random, itertools, math
from fractions import Fraction as F
from math import gcd, floor, log
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import zrd4 as Z
import chain6 as C6
import chain7 as C7
import d4
M = Z.M
KAPPA4 = F(1, 8)
dot, n2 = Z.dot, Z.n2

def relation_basis5(x):
    assert len(x) == 5
    E = M.int_kernel([list(x)], 5); R, sw, phi0 = Z.lll(E)
    ok, mu, D = Z.is_lll(R); assert ok
    for m in R: assert any(m) and dot(m, x) == 0
    assert M.rank_exact(R) == 4 and Z.gram_dets(R)[-1] == n2(x)      # basis of the full saturated lattice
    return R, sw, phi0, mu, D

def mode_lll(seed, count):
    rng = random.Random(seed); done = 0; maxsw = 0; maxratio = 0.0; worst = 9.0
    while done < count:
        sc = 10 ** rng.randint(1, 9); x = [rng.randint(-sc, sc) for _ in range(5)]
        g = 0
        for z in x: g = gcd(g, z)
        if g != 1: continue
        R, sw, phi0, mu, D = relation_basis5(x)
        assert D[0] == n2(R[0]) and min(D) * 8 >= D[0]                    # min D^2 >= |b1|^2 / 8
        assert all(D[k] * 2 >= D[k - 1] for k in range(1, 4))
        bound = log(phi0) / log(4 / 3) if phi0 > 1 else 0
        assert sw <= bound + 1e-9; maxsw = max(maxsw, sw); maxratio = max(maxratio, sw / bound if bound else 0)
        g1 = 0
        for z in R[0]: g1 = gcd(g1, z)
        assert g1 == 1
        for _ in range(50):
            lam = [rng.randint(-50, 50) for _ in range(4)]
            if not any(lam): continue
            v = [sum(lam[q] * R[q][c] for q in range(4)) for c in range(5)]
            assert 64 * n2(v) >= n2(R[0]) * n2(lam)
            worst = min(worst, math.sqrt(n2(v) / (n2(R[0]) * n2(lam))))
        done += 1
    print('LLL5 seed=%d: %d primitive x in Z^5 (entries up to 1e9): exact LLL output satisfies (S) and (Lv) in all; '
          'det(M M^T) = |x|^2 in all; D_k^2 >= D_(k-1)^2/2 and min D^2 >= |b1|^2/8 in all; b1 primitive in all; swaps max %d, '
          'max swaps / log_{4/3}(d1 d2 d3) = %.3f; 64|lam^T M|^2 >= |b1|^2 |lam|^2 on %d lam, min observed ratio %.4f '
          '(frozen 1/8 = 0.125)' % (seed, count, maxsw, maxratio, 50 * count, worst))

def U_of(a, b, c, d, e, f):
    # U = L^T; row j holds mu_{q j} for q > j:  a = mu21, b = mu31, c = mu41, d = mu32, e = mu42, f = mu43
    return [[1, a, b, c], [0, 1, d, e], [0, 0, 1, f], [0, 0, 0, 1]]

def inv_closed(a, b, c, d, e, f):
    return [[1, -a, a * d - b, -c + a * e + b * f - a * d * f],
            [0, 1, -d, d * f - e],
            [0, 0, 1, -f],
            [0, 0, 0, 1]]

def matmul(X, Y): return [[sum(X[i][k] * Y[k][j] for k in range(4)) for j in range(4)] for i in range(4)]

def mode_inv(seed, count):
    rng = random.Random(seed); I = [[int(i == j) for j in range(4)] for i in range(4)]
    BND = {(0, 1): F(1, 2), (1, 2): F(1, 2), (2, 3): F(1, 2), (0, 2): F(3, 4), (1, 3): F(3, 4), (0, 3): F(9, 8)}
    pts = [tuple(F(s, 2) for s in v) for v in itertools.product((-1, 1), repeat=6)]
    pts += [tuple(F(rng.randint(-1000, 1000), 2000) for _ in range(6)) for _ in range(count)]
    fro_max = F(0); arg = None
    for p in pts:
        U = U_of(*p); V = inv_closed(*p)
        assert matmul(U, V) == I and matmul(V, U) == I
        for (i, j), bnd in BND.items(): assert abs(V[i][j]) <= bnd
        fro = sum(V[i][j] ** 2 for i in range(4) for j in range(4))
        assert fro <= F(457, 64)
        if fro > fro_max: fro_max, arg = fro, p
    print('INV seed=%d: closed form of U^-1 exact on 64 vertices + %d random rational mu: U V = V U = I; off-diagonal bounds '
          '1/2 (dist 1), 3/4 (dist 2), 9/8 (dist 3) hold; max Frobenius^2 = %s (bound 457/64) attained at mu = (mu21,mu31,mu41,'
          'mu32,mu42,mu43) = %s' % (seed, count, fro_max, tuple(str(v) for v in arg)))

def mode_const(seed, count):
    import numpy as np
    rng = np.random.default_rng(seed); W = np.diag([1, 2 ** -0.5, 0.5, 2 ** -1.5])
    best = 9.0; worst = 0.0
    pts = [np.array(v) * 0.5 for v in itertools.product((-1, 1), repeat=6)] + list(rng.uniform(-0.5, 0.5, (count, 6)))
    for p in pts:
        U = np.array(U_of(*p), dtype=float)
        best = min(best, np.linalg.svd(W @ U, compute_uv=False)[-1])
        worst = max(worst, np.linalg.norm(np.linalg.inv(U), 2))
    print('CONST4 (TEST, 64 vertices + %d uniform mu): min sigma_min(diag(1,2^-1/2,1/2,2^-3/2) U) = %.4f; max ||U^-1||_2 = %.4f '
          '(Frobenius bound sqrt(457)/8 = %.4f); 1/(2 sqrt2 max||U^-1||_2) = %.4f; proof constant 2 sqrt2/sqrt457 = %.4f'
          % (count, best, worst, math.sqrt(457) / 8, 1 / (2 * math.sqrt(2) * worst), 2 * math.sqrt(2) / math.sqrt(457)))

def mode_stress(seed, count):
    rng = random.Random(seed); fire = fail = 0; worst = 0.0; maxD = 0
    while fire + fail < count:
        A = [[rng.randint(-3, 3) for _ in range(5)] for _ in range(6)]
        if not all(any(rw) for rw in A) or M.rank_exact(A) != 5: continue
        th0, _ = C7.umn_r(A)
        L = max(sum(map(abs, rw)) for rw in A); rho = F(1, 42 * L)
        assert all(rho * sum(map(abs, rw)) <= d4.nrm(dot(rw, th0)) - F(1, 7) for rw in A)   # closed cube >= 1/7, open > 1/7
        sc = 10 ** rng.randint(1, 9); x = [rng.randint(-sc, sc) for _ in range(5)]
        g = 0
        for z in x: g = gcd(g, z)
        if g != 1: continue
        u = [abs(dot(a, x)) for a in A]
        if 0 in u: continue
        R, sw, phi0, mu, D = relation_basis5(x)
        t, dist = C6.zr_readout(x, th0, rho, R)
        if t is not None:
            fire += 1; assert t.numerator and d4.ok(u, t.numerator, t.denominator)
            assert all(7 * min(t.numerator * v % t.denominator, t.denominator - t.numerator * v % t.denominator) > t.denominator for v in u)
        else:
            fail += 1; r2 = rho * rho * n2(R[0]) * KAPPA4 ** 2
            assert r2 <= 1, ('G1 failure bound violated', A, x)
            worst = max(worst, float(r2) ** 0.5)
    print('STRESS5 seed=%d: %d (rank-5 family, primitive x up to 1e9), rho = 1/(42L): ZR (16 cosets, LLL basis) output %d -- '
          'all strict (7 min > D); failed %d -- frozen inequality rho|b1|_2 <= 8 held in all, worst rho|b1|_2/8 = %.4f'
          % (seed, count, fire, fail, worst))

if __name__ == '__main__':
    a = sys.argv[1:]
    {'lll': mode_lll, 'inv': mode_inv, 'const': mode_const, 'stress': mode_stress}[a[0]](int(a[1]), int(a[2]))
==== END FILE path=q055/g1.py
==== BEGIN FILE path=q055/chain7.py sha256=2b0233ad7b89cf7e5f0341015caeab7dc753427ac4162ee23d4dee2e192c4d07 bytes=7427 final_newline=1
"""PT019-Q045 (Opus): N = 7 closure chain for dim L in {1, 2, 3} (rank r = 6 - dim L in {5, 4, 3}). TEST harness.
 step 0  dispatch (G(7) carried over to dim L = d): d independent lifts -> integer kernel (rank r, saturated) -> u = A x
 step 1  UMN-r centre theta0 = t*w (t: closed 1/6 time for the <= 5 distinct |l.w|; exhaustive search stands in for A49-T01),
         rho = min_k (||l_k.theta0|| - 1/7)/|l_k|_1  (>= 1/(42 L))
 step 2  k from B1-15 C2 (smallest k with q^{2k} > r(2k+1)(q^2-4p^2)^k; computed with logarithms here: TEST only)
 step 3  if no nonzero m in Box(k)^r with m.x = 0: LRr-CUBE witness (search t = a/d with t x mod 1 in the open cube)
 step 4  else descend along one such m (here: a shortest one found by box search) to the saturated kernel, rank r-1; repeat;
         at rank 2: UMN centre + LR2-SQ (|x|_1 > 21 L) or 4d table witness (pair denominators / scan stands in for C45)
 Integer acceptance 7*min(a u mod D, D - a u mod D) >= D at the end.     usage: chain7.py SEED COUNT_PER_RANK
"""
import sys, os, random, itertools, math
from fractions import Fraction as F
from math import gcd, floor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g7, umn, d4

def solve(A, u):
    r = len(A[0]); M = [[F(A[i][j]) for j in range(r)] + [F(u[i])] for i in range(6)]
    piv = []; row = 0
    for c in range(r):
        p = next((i for i in range(row, 6) if M[i][c] != 0), None)
        if p is None: continue
        M[row], M[p] = M[p], M[row]
        for i in range(6):
            if i != row and M[i][c] != 0:
                f = M[i][c] / M[row][c]; M[i] = [a - f * b for a, b in zip(M[i], M[row])]
        piv.append(c); row += 1
    x = [M[k][r] / M[k][c] for k, c in enumerate(piv)]
    assert all(v.denominator == 1 for v in x); x = [int(v) for v in x]
    assert [sum(A[i][j] * x[j] for j in range(r)) for i in range(6)] == list(u)
    return x

def rank_rows(R): return g7.rank([list(r) for r in R])

def umn_r(A):
    """UMN-r: integer w with all l.w != 0 and two |l.w| equal; then closed-1/6 time t; theta0 = t w"""
    r = len(A[0])
    i, j = next((i, j) for i, j in itertools.combinations(range(6), 2) if rank_rows([A[i], A[j]]) == 2)
    inP = [k for k in range(6) if rank_rows([A[i], A[j], A[k]]) == 2]
    def coords(l):   # l = a*A[i] + b*A[j]
        for c1, c2 in itertools.combinations(range(r), 2):
            D = A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1]
            if D: return (F(l[c1] * A[j][c2] - l[c2] * A[j][c1], D), F(A[i][c1] * l[c2] - A[i][c2] * l[c1], D))
    reps = []
    for k in inP:
        a, b = coords(A[k]); s = 1 if (b > 0 or (b == 0 and a > 0)) else -1
        reps.append((math.atan2(float(s * b), float(s * a)), k, s, (s * a, s * b)))
    reps.sort()
    lines = []
    for ang, k, s, ab in reps:
        if not lines or lines[-1][3][0] * ab[1] - lines[-1][3][1] * ab[0] != 0: lines.append((ang, k, s, ab))
    (_, k1, s1, _), (_, k2, s2, _) = lines[0], lines[1]
    m = [s1 * A[k1][c] + s2 * A[k2][c] for c in range(r)]
    assert all(rank_rows([m, A[k]]) == 2 for k in range(6))           # m parallel to no row
    E = g7.int_kernel([m], r)
    for coeff in itertools.product(range(-3, 4), repeat=len(E)):
        w = [sum(cq * e[c] for cq, e in zip(coeff, E)) for c in range(r)]
        if any(w) and all(sum(a * b for a, b in zip(A[k], w)) != 0 for k in range(6)): break
    v = [sum(a * b for a, b in zip(A[k], w)) for k in range(6)]
    assert abs(v[k1]) == abs(v[k2])
    c, D = umn.lrc_time(v, 6); t = F(c, D); th = [t * x for x in w]
    rho = min((d4.nrm(sum(a * b for a, b in zip(A[k], th))) - F(1, 7)) / sum(abs(a) for a in A[k]) for k in range(6))
    L = max(sum(abs(a) for a in A[k]) for k in range(6))
    assert rho >= F(1, 42 * L) and rho > 0
    return th, rho

def k_C2(r, rho):
    p, q = rho.numerator, rho.denominator; lq, lb = 2 * math.log(q), math.log(q * q - 4 * p * p)
    k = 1
    while not (k * lq > math.log(r * (2 * k + 1)) + k * lb + 1e-9): k = max(k + 1, int(k * 1.5))
    return k

def short_rel(x, k, M=None):
    """a nonzero integer m with m.x = 0 of small height: saturated kernel basis of x, then pairwise size reduction
    (Euclidean Gauss steps).  Any kernel vector of height <= k is a legitimate C3 choice."""
    E = [list(e) for e in g7.int_kernel([list(x)], len(x))]
    n2 = lambda v: sum(a * a for a in v)
    changed = True
    while changed:
        changed = False
        for i in range(len(E)):
            for j in range(len(E)):
                if i == j or not any(E[j]): continue
                q = round(F(sum(a * b for a, b in zip(E[i], E[j])), n2(E[j])))
                if q:
                    c = [a - q * b for a, b in zip(E[i], E[j])]
                    if n2(c) < n2(E[i]): E[i] = c; changed = True
    for m in E: assert any(m) and sum(a * b for a, b in zip(m, x)) == 0
    m = min(E, key=lambda v: max(map(abs, v)))
    return (max(map(abs, m)), tuple(m))

def chain(u, A, x, log):
    r = len(x)
    while r >= 3:
        th, rho = umn_r(A); k = k_C2(r, rho)
        sr = short_rel(x, k)
        log.append('rank %d: UMN-r rho=%s k(C2)~%d shortest relation found h=%s' % (r, rho, k, sr[0] if sr else None))
        if sr is None or sr[0] > k:
            raise SystemExit('LRr-CUBE branch (no short relation in the searched box) - not reached in this TEST')
        c = list(sr[1]); g = 0
        for z in c: g = gcd(g, z)
        c = [z // g for z in c]
        B = g7.int_kernel([c], r)                     # r-1 kernel vectors (saturated)
        Bm = [[B[q][i] for q in range(r - 1)] for i in range(r)]
        A = [[sum(A[row][i] * Bm[i][q] for i in range(r)) for q in range(r - 1)] for row in range(6)]
        x = solve(A, u); r -= 1
        assert all(any(rw) for rw in A)                 # rows stay nonzero (u has positive entries)
    A2 = [tuple(rw) for rw in A]
    how, a_, D_, L = __import__('threef').certify(u, A2, tuple(x))
    log.append('rank 2: %s, witness %d/%d (L=%d, |x|_1=%d, 21L=%d)' % (how, a_, D_, L, abs(x[0]) + abs(x[1]), 21 * L))
    return a_, D_

def sample(seed, per):
    rng = random.Random(seed); out = {3: 0, 4: 0, 5: 0}
    for target_dim in (3, 2, 1):
        r = 6 - target_dim; got = 0; tries = 0
        while got < per and tries < 4000:
            tries += 1
            A0 = [[rng.randint(0, 3) for _ in range(r)] for _ in range(6)]
            x0 = [rng.randint(100, 2000) for _ in range(r)]
            u = sorted(sum(a * b for a, b in zip(rw, x0)) for rw in A0)
            if u[0] <= 0 or len(set(u)) < 6 or u[-1] <= 32: continue
            g = 0
            for v in u: g = gcd(g, v)
            if g != 1 or not g7.entry(u): continue
            lv = g7.lifts(u)
            if (g7.rank(list(lv)) if lv else 0) != target_dim: continue
            if not g7.d_fails_all(u): continue
            Bl = g7.basis_rows(list(lv)); K = g7.int_kernel(Bl, 6)          # rank r saturated lattice containing u
            A = [[K[q][i] for q in range(r)] for i in range(6)]; x = solve(A, u)
            log = []
            a_, D_ = chain(u, A, x, log)
            assert d4.ok(u, a_, D_)
            got += 1; out[r] += 1
            print('u=%s dimL=%d (rank %d) | %s' % (','.join(map(str, u)), target_dim, r, ' ; '.join(log)), flush=True)
    print('CHAIN7 seed=%d: R7 inputs certified through the chain, by starting rank: %s' % (seed, out))

if __name__ == '__main__':
    sample(int(sys.argv[1]), int(sys.argv[2]))
==== END FILE path=q055/chain7.py
==== BEGIN FILE path=q055/g7.py sha256=da32a0a335ac85c0a1edcb359d5aa8f790ea88025c9e4086da124216fd2730fa bytes=10083 final_newline=1
"""PT019-Q040 (Opus, A02): Lemma G(7) -- dispatch of the N = 7 rank-2 residual (dim L = 4).  Exact integer arithmetic.
Frozen: tfn_sr.py v1.1 (548ef333...) for E_7 (fold / has_relation, H = k_sharp(7) = 4) and r_7 = r_bound(7).
  V_i (i = 1..5) = { h in Z^6 \\ 0 : |h_l| <= 4 (l != i, 6), |h_i - h_6| <= 4, |h_6| <= 19 }
  L(u)  = span of the L1 lifts of y in Box(4)^5 \\ 0 with sum_{l<6} y_l u_l = 0 mod (u_i + u_6), i = 1..5
  (d)   = mu_ij > r_7^4, mu_ij over y in Box(4)^5 on the N-2 = 5 original coordinates l != j (B1-7 v1.1 sec 4.2)
  key   = primitive Pluecker vector of L cap Z^6 (15 4x4 minors / gcd, first nonzero > 0)
  basis = row HNF of the saturated rank-2 lattice Lambda = L^perp cap Z^6; A = its transpose (6 x 2)
modes:  dispatch u1,...,u6 | lcheck u... (lifts == V cap u^perp) | sample SEED COUNT (reachable inputs, dispatch + checks)
"""
import sys, os, hashlib, itertools, random
from fractions import Fraction as F
from math import comb, gcd
HERE = os.path.dirname(os.path.abspath(__file__))
assert hashlib.sha256(open(os.path.join(HERE, 'src', 'tfn_sr.py'), 'rb').read()).hexdigest() == \
    '548ef3334b0fe64b7155723203fa24c74f096ae9375a5e82f10b8471af2997e2'
sys.path.insert(0, os.path.join(HERE, 'src'))
import tfn_sr as SR

N, n = 7, 6
K = SR.k_sharp(N); H = K
assert K == 4
R7 = SR.r_bound(N)
HN, HI = H * (n - 1) - 1, n * H - 1        # 19, 23
CI = {s: (-1) ** (s % 2) * comb(2 * K, K + s) for s in range(-K, K + 1)}   # c_s * 4^K (integers)
THR = R7 ** K * (4 ** K) ** (n - 1)          # r^k scaled by (4^K)^(N-2)
BOX = [y for y in itertools.product(range(-H, H + 1), repeat=n - 1)]
BOXNZ = [y for y in BOX if any(y)]

def in_V(h):
    if not any(h) or abs(h[5]) > HN: return False
    return any(abs(h[i] - h[5]) <= H and all(abs(h[l]) <= H for l in range(5) if l != i) for i in range(5))

def entry(u):
    for i in range(n):
        for j in range(i + 1, n):
            d, rows = SR.fold(u, i, j)
            if not SR.has_relation(rows, d, H): return False
    return True

def d_fails_all(u):
    for i in range(n):
        for j in range(i + 1, n):
            d = u[i] + u[j]; rows = [u[l] for l in range(n) if l != j]
            mu = 0
            for y in BOX:
                if sum(a * b for a, b in zip(y, rows)) % d == 0:
                    p = 1
                    for s in y: p *= CI[s]
                    mu += p
            if mu > THR: return False
    return True

def lifts(u):
    out = set()
    for i in range(n - 1):
        d = u[i] + u[n - 1]
        for y in BOXNZ:
            S = sum(a * b for a, b in zip(y, u[:-1]))
            if S % d == 0:
                q = S // d; h = list(y) + [-q]; h[i] -= q
                assert sum(a * b for a, b in zip(h, u)) == 0 and in_V(h)
                out.add(tuple(h))
    return out

def rank(vecs):
    M = [[F(x) for x in v] for v in vecs]; r = 0
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r

def basis_rows(vecs):
    B = []
    for v in sorted(vecs, key=lambda h: (max(map(abs, h)), h)):
        if rank(B + [v]) > len(B): B.append(v)
    return B

def int_kernel(rows, m):
    A = [list(r) for r in rows]; U = [[int(i == j) for j in range(m)] for i in range(m)]; pc = 0
    for r in range(len(A)):
        if pc >= m: break
        while True:
            nz = [c for c in range(pc, m) if A[r][c] != 0]
            if not nz: break
            c0 = min(nz, key=lambda c: abs(A[r][c]))
            for M_ in (A, U):
                for row in M_: row[pc], row[c0] = row[c0], row[pc]
            done = True
            for c in range(pc + 1, m):
                if A[r][c]:
                    q = A[r][c] // A[r][pc]
                    for M_ in (A, U):
                        for row in M_: row[c] -= q * row[pc]
                    if A[r][c]: done = False
            if done: break
        if any(A[r][c] for c in range(pc, m)): pc += 1
    ker = [[U[i][c] for i in range(m)] for c in range(pc, m)]
    for z in ker:
        for r_ in rows: assert sum(a * b for a, b in zip(r_, z)) == 0
    return ker

def hnf2(rows):
    A = [list(r) for r in rows]; m = len(A[0]); r = 0
    for c in range(m):
        if r == 2: break
        while True:
            nz = [i for i in range(r, 2) if A[i][c] != 0]
            if not nz: break
            p = min(nz, key=lambda i: abs(A[i][c])); A[r], A[p] = A[p], A[r]; done = True
            for i in range(r + 1, 2):
                q = A[i][c] // A[r][c]; A[i] = [a - q * b for a, b in zip(A[i], A[r])]
                if A[i][c]: done = False
            if done: break
        if any(A[i][c] for i in range(r, 2)):
            if A[r][c] < 0: A[r] = [-a for a in A[r]]
            for i in range(r):
                q = A[i][c] // A[r][c]; A[i] = [a - q * b for a, b in zip(A[i], A[r])]
            r += 1
    return tuple(tuple(x) for x in A)

def det(M):
    M = [[F(x) for x in r] for r in M]; k = len(M); d = F(1)
    for c in range(k):
        p = next((i for i in range(c, k) if M[i][c] != 0), None)
        if p is None: return 0
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, k):
            f = M[i][c] / M[c][c]; M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return int(d)

def signnorm(v):
    for x in v:
        if x: return tuple(v) if x > 0 else tuple(-y for y in v)

def key_L(gens):
    P = [det([[g[c] for c in cols] for g in gens]) for cols in itertools.combinations(range(6), 4)]
    g = 0
    for x in P: g = gcd(g, x)
    return signnorm([x // g for x in P])

def key_Lambda(Hb):
    P = [Hb[0][a] * Hb[1][b] - Hb[0][b] * Hb[1][a] for a, b in itertools.combinations(range(6), 2)]
    g = 0
    for x in P: g = gcd(g, x)
    return signnorm([x // g for x in P])

def perm_sign(seq):
    s = 1; seq = list(seq)
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]: s = -s
    return s

def hodge_ok(kL, kLam):
    """L = Lambda^perp (both saturated): p_L(I) = c * sgn(I, I^c) * p_Lambda(I^c) with one global c in {+1, -1}"""
    I4 = list(itertools.combinations(range(6), 4)); I2 = list(itertools.combinations(range(6), 2))
    dual = []
    for I in I4:
        J = tuple(c for c in range(6) if c not in I)
        dual.append(perm_sign(list(I) + list(J)) * kLam[I2.index(J)])
    return tuple(dual) == kL or tuple(-x for x in dual) == kL

def dispatch(u):
    u = sorted(u); lv = lifts(u)
    if not lv or rank(list(lv)) != 4: return None
    B = basis_rows(list(lv)); ker = int_kernel(B, 6); assert len(ker) == 2
    Hb = hnf2(ker); A = [(Hb[0][l], Hb[1][l]) for l in range(6)]
    g = 0
    for i, j in itertools.combinations(range(6), 2): g = gcd(g, A[i][0] * A[j][1] - A[i][1] * A[j][0])
    assert g == 1                                   # saturated
    for i, j in itertools.combinations(range(6), 2):
        D = A[i][0] * A[j][1] - A[i][1] * A[j][0]
        if D:
            s = F(u[i] * A[j][1] - u[j] * A[i][1], D); p = F(A[i][0] * u[j] - A[j][0] * u[i], D); break
    assert s.denominator == 1 and p.denominator == 1; x = (int(s), int(p))
    assert [a * x[0] + b * x[1] for a, b in A] == u
    k1, k2 = key_L(B), key_Lambda(Hb)
    lam = next(m for m in range(1, 24) if rank([h for h in lv if max(map(abs, h)) <= m] or [[0] * 6]) == 4)
    return dict(key=k1, keyLambda=k2, Hb=Hb, A=A, x=x, gens=B, lam=lam, nlifts=len(lv))

def V_perp(u):
    out = set()
    for i in range(5):
        oth = [l for l in range(5) if l != i]
        for h6 in range(-HN, HN + 1):
            for e in range(-H, H + 1):
                for t in itertools.product(range(-H, H + 1), repeat=4):
                    h = [0] * 6; h[5] = h6; h[i] = h6 + e
                    for l, v in zip(oth, t): h[l] = v
                    if any(h) and sum(a * b for a, b in zip(h, u)) == 0: out.add(tuple(h))
    return out

def sample(seed, count):
    rng = random.Random(seed); got = 0; tried = 0; lamh = {}; keys = set()
    while got < count:
        P = [rng.randint(-3, 3) for _ in range(6)]; Q = [rng.randint(-3, 3) for _ in range(6)]
        x, y = rng.randint(30, 300), rng.randint(30, 300)
        if gcd(x, y) != 1: continue
        u = sorted(p * x + q * y for p, q in zip(P, Q))
        if u[0] <= 0 or len(set(u)) < 6 or u[-1] <= 32: continue
        g = 0
        for v in u: g = gcd(g, v)
        if g != 1: continue
        tried += 1
        if not entry(u): continue
        lv = lifts(u)
        if rank(list(lv)) != 4: continue
        if not d_fails_all(u): continue
        d = dispatch(u); got += 1
        # invariance: a different independent quadruple gives the same key and lattice
        alt = basis_rows(sorted(lv, key=lambda h: (-max(map(abs, h)), h)))
        assert key_L(alt) == d['key']
        assert hnf2(int_kernel(alt, 6)) == d['Hb']
        assert hodge_ok(d['key'], d['keyLambda'])
        lamh[d['lam']] = lamh.get(d['lam'], 0) + 1; keys.add(d['key'])
        print('u=%s lambda=%d x=%s HNF=%s key=%s' % (','.join(map(str, u)), d['lam'], d['x'], d['Hb'], d['key']), flush=True)
    print('SAMPLE seed=%d tried=%d reachable(E7, all 15 (d) fail, dim L = 4, u6 > 32)=%d distinct keys=%d lambda=%s; '
          'key(L) and key(Lambda) Hodge-dual: all; alternative quadruple gives identical key and HNF: all' % (
              seed, tried, got, len(keys), dict(sorted(lamh.items()))))

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'dispatch':
        print(dispatch(list(map(int, a[1].split(',')))))
    elif a[0] == 'lcheck':
        for s in a[1:]:
            u = sorted(map(int, s.split(','))); lv = lifts(u); vp = V_perp(u)
            print('u=%s lifts=%d |V cap u^perp|=%d equal=%s rank=%d' % (s, len(lv), len(vp), lv == vp, rank(list(vp)) if vp else 0), flush=True)
    elif a[0] == 'sample':
        sample(int(a[1]), int(a[2]))
==== END FILE path=q055/g7.py
==== BEGIN FILE path=q055/d4.py sha256=38de71e04362583a5ea08d66bfdbeb979b8989af47e557d516c7f3262505023e bytes=3293 final_newline=1
"""4d on-demand finite certificate rule, TEST on keys from sample7.out (first K lines).
Per key: A (HNF rows), L = max |l_k|_1, UMN center theta = t*w (t: closed-1/6 time for the <= 5 distinct |v|, found by exhaustive
search as a stand-in for the signed six-runner selector A49-T01), rho = 1/(42 L), box condition checked exactly.
Finite domain F_A = { x primitive : 0 < (Ax)_1 < ... < (Ax)_6, |s| + |p| <= 21 L } enumerated completely; each member gets an
integer witness a/D (pair denominators first, then D = 2, 3, ...) accepted by 7*min(a u mod D, D - a u mod D) >= D.
Above the threshold: LR2-SQ readout (S91 sec 2) on random primitive x with 2 rho |x|_1 > 1, integer acceptance.
usage: d4.py sample7.out K"""
import sys, os, ast, random
from fractions import Fraction as F
from math import gcd, floor, ceil
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import umn
def nrm(x):
    x = x - floor(x); return min(x, 1 - x)
def ok(u, a, D): return 0 < a < D and all(7 * min(a * v % D, D - a * v % D) >= D for v in u)
def witness(u):
    for i in range(6):
        for j in range(i + 1, 6):
            D = u[i] + u[j]
            for a in range(1, D):
                if ok(u, a, D): return a, D
    D = 1
    while True:
        D += 1
        for a in range(1, D):
            if ok(u, a, D): return a, D
def sgn(x): return (x > 0) - (x < 0)
def lr2sq(theta, rho, s, p):
    L1 = abs(s) + abs(p); f0 = p * theta[0] - s * theta[1]; k = ceil(f0 - rho * L1); assert k <= f0 + rho * L1
    tau = (k - f0) / L1; th = (theta[0] + tau * sgn(p), theta[1] - tau * sgn(s))
    if s != 0:
        S = abs(s); m = 0 if S == 1 else ((-k) * pow(p % S, -1, S)) % S; t = (th[0] + m) / s
    else:
        t = th[1] / p
    return t - floor(t)
def main():
    lines = [l for l in open(sys.argv[1]) if l.startswith('u=')][:int(sys.argv[2])]
    rng = random.Random(4040)
    for ln in lines:
        Hb = ast.literal_eval(ln.split('HNF=')[1].split(' key=')[0]); A = [(Hb[0][k], Hb[1][k]) for k in range(6)]
        w, v = umn.construct(A); c, D = umn.lrc_time(v, 6); t = F(c, D); theta = (t * w[0], t * w[1])
        L = max(abs(a) + abs(b) for a, b in A); rho = F(1, 42 * L)
        assert all(rho * (abs(a) + abs(b)) <= nrm(a * theta[0] + b * theta[1]) - F(1, 7) for a, b in A)
        X = 21 * L; mem = dup = 0
        for s in range(-X, X + 1):
            for p in range(-(X - abs(s)), X - abs(s) + 1):
                if gcd(s, p) != 1: continue
                u = [a * s + b * p for a, b in A]
                if u[0] <= 0 or any(u[k] >= u[k + 1] for k in range(5)): continue
                a_, D_ = witness(u); assert ok(u, a_, D_); mem += 1
        st = 0
        while st < 500:
            s, p = rng.randint(-10 ** 6, 10 ** 6), rng.randint(-10 ** 6, 10 ** 6)
            if gcd(s, p) != 1 or 2 * rho * (abs(s) + abs(p)) <= 1: continue
            u = [abs(a * s + b * p) for a, b in A]
            if 0 in u: continue
            tt = lr2sq(theta, rho, s, p); assert ok(u, tt.numerator, tt.denominator); st += 1
        print('key HNF=%s L=%d w=%s t=%s theta=(%s,%s) rho=1/%d threshold 21L=%d : finite members=%d all witnessed; LR2-SQ above threshold 500/500' % (
            Hb, L, w, t, theta[0], theta[1], 42 * L, X, mem), flush=True)

if __name__ == '__main__':
    main()
==== END FILE path=q055/d4.py
==== BEGIN FILE path=q055/threef.py sha256=71737f817b20de2854823f33b455f033c3a75c2b152b8e4d8fb57b102a48eb04 bytes=3774 final_newline=1
"""PT019-Q043 (Opus): 3f (N = 7, dim L = 5) membership and the rank-one -> rank-two reduction (Lemma R12).
For u with dim L(u) = 5: take 4 independent lifts (height-first) -> L' (dim 4, V-spanned, key in K_th(7)) -> saturated rank-2
Lambda' = L'^perp cap Z^6 containing u -> u = A' x'.  Then the signed rank-2 machinery applies: UMN centre (t from a closed
1/6 time for the <= 5 distinct |l.w|; exhaustive search stands in for A49-T01), rho' = 1/(42 L'), LR2-SQ if |x'|_1 > 21 L',
else x' is in the finite domain F_{A'} and gets a pair-denominator / scan witness (stand-in for C45).  Integer acceptance.
usage: threef.py check u1,..,u6 [...]   |  threef.py list FILE COUNT SEED   (random sample of a candidate list)"""
import sys, os, ast, random, itertools
from fractions import Fraction as F
from math import gcd, floor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g7, umn, d4

def reduce12(u, lv, drop=None):
    B = g7.basis_rows(list(lv)); assert len(B) == 5
    four = [b for k, b in enumerate(B) if k != (4 if drop is None else drop)]
    assert g7.rank(four) == 4
    ker = g7.int_kernel(four, 6); Hb = g7.hnf2(ker); A = [(Hb[0][l], Hb[1][l]) for l in range(6)]
    for i, j in itertools.combinations(range(6), 2):
        D = A[i][0] * A[j][1] - A[i][1] * A[j][0]
        if D:
            s = F(u[i] * A[j][1] - u[j] * A[i][1], D); p = F(A[i][0] * u[j] - A[j][0] * u[i], D); break
    assert s.denominator == 1 and p.denominator == 1; x = (int(s), int(p))
    assert [a * x[0] + b * x[1] for a, b in A] == u
    return A, x, g7.key_L(four)

def certify(u, A, x):
    w, v = umn.construct(A); c, D = umn.lrc_time(v, 6); t = F(c, D); th = (t * w[0], t * w[1])
    L = max(abs(a) + abs(b) for a, b in A); rho = F(1, 42 * L)
    assert all(rho * (abs(a) + abs(b)) <= d4.nrm(a * th[0] + b * th[1]) - F(1, 7) for a, b in A)
    if abs(x[0]) + abs(x[1]) > 21 * L:
        tt = d4.lr2sq(th, rho, x[0], x[1]); a_, D_ = tt.numerator, tt.denominator; how = 'LR2-SQ'
    else:
        a_, D_ = d4.witness(u); how = 'table'
    assert d4.ok(u, a_, D_)
    return how, a_, D_, L

def check(u, verbose=True):
    u = sorted(u); lv = g7.lifts(u); r = g7.rank(list(lv)) if lv else 0
    e = g7.entry(u); dfail = g7.d_fails_all(u) if e else None
    out = dict(u=u, dimL=r, E7=e, dfail=dfail)
    if r == 5:
        best = None
        for drop in range(5):
            A, x, key = reduce12(u, lv, drop)
            how, a_, D_, L = certify(u, A, x)
            ratio = F(abs(x[0]) + abs(x[1]), 21 * L)
            if best is None or ratio > best[0]: best = (ratio, drop, A, x, how, a_, D_)
        out.update(best=best)
        if verbose:
            print('u=%s dimL=5 E7=%s all(d)fail=%s | best of 5 drops: |x\'|_1/(21L\')=%s via %s, A\'=%s, x\'=%s, witness %d/%d' % (
                u, e, dfail, best[0], best[4], best[2], best[3], best[5], best[6]), flush=True)
    elif verbose:
        print('u=%s dimL=%d E7=%s all(d)fail=%s' % (u, r, e, dfail))
    return out

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'check':
        for s in a[1:]: check(list(map(int, s.split(','))))
    elif a[0] == 'list':
        U = [tuple(map(int, l.split()[1:7])) for l in open(a[1]) if l.startswith('U')]
        rng = random.Random(int(a[3])); pick = rng.sample(U, int(a[2]))
        inR = lr = tab = 0
        for u in pick:
            o = check(list(u), verbose=False)
            assert o['dimL'] == 5
            if o['E7'] and o['dfail']: inR += 1
            if o['best'][4] == 'LR2-SQ': lr += 1
            else: tab += 1
        print('PROFILE-1 sample %d of %d: dim L = 5 all; in R7 (E7 and all 15 (d) fail) %d; reduction R12 certified all '
              '(best drop: LR2-SQ %d, finite table %d)' % (len(pick), len(U), inR, lr, tab))
==== END FILE path=q055/threef.py
==== BEGIN FILE path=q058/g2.py sha256=9be409f3a91ccbb2574ce6dfc8b89f3b055405f9f852fd89c400518e2083bc80 bytes=10344 final_newline=1
"""PT019-Q058 (Opus, A02): G2 -- N = 7 ZR chain: rank 5 -> 4 -> 3 ZR levels joined to the signed rank-2 end (21L).  TEST harness.
Per level (rank r in {5,4,3}, six rows):
  centre   UMN-r(7) with deterministic Lemma W(7): w(tau) = sum tau^q e_q, tau <= 6(r-2); closed 1/6 time for the <= 5 distinct
           |l.w| through wrapper W6 (dedupe |v|, divide by gcd, pad with smallest missing positive integers to five values);
           exhaustive search stands in for A49-T01.  rho = 1/(42L).
  basis    exact LLL delta = 3/4 (r = 5: g1.relation_basis5, r = 4: zrd4 LLL), exact Lagrange (r = 3)
  ZR       chain6.zr_readout (2^(r-1) cosets, exact); output -> integer acceptance 7 min >= D and strict 7 min > D on all six speeds
  failure  frozen bounds: r=5 rho|b1|_2 <= 8 ; r=4 4 rho^2 |b1|_2^2 <= 75 ; r=3 rho|b1|_2 <= 1 ; then C3 along b1 (saturated kernel)
rank 2: threef.certify (UMN centre via A49-T01 stand-in, rho = 1/(42L), LR2-SQ if |x|_1 > 21L else d4.witness = C45 stand-in).
modes: chain SEED PER_DIM | stress SEED COUNT | edge SEED FAMILIES | w6 SEED COUNT"""
import sys, os, random, itertools, math
from fractions import Fraction as F
from math import gcd, floor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g7, umn, d4, threef
import chain6 as C6, zrd4 as Z, g1 as G1
M = Z.M
dot, n2 = Z.dot, Z.n2
ROWS = 6
STATS = dict(fire={5: 0, 4: 0, 3: 0}, fail={5: 0, 4: 0, 3: 0}, worst={5: 0.0, 4: 0.0, 3: 0.0}, tau=0)

def nrm(x):
    x = x - floor(x); return min(x, 1 - x)

def w6(vals):
    """wrapper W6 around the six-runner selector: |v| deduped, divided by g = gcd, padded to five distinct positive integers
    (smallest missing ones); the selector (stand-in: exhaustive closed 1/6 search) returns t'; t = t'/g"""
    S = sorted(set(abs(v) for v in vals)); assert S and S[0] > 0 and len(S) <= 5
    g = 0
    for s in S: g = gcd(g, s)
    S2 = [s // g for s in S]; c = 1
    while len(S2) < 5:
        if c not in S2: S2.append(c)
        c += 1
    S2.sort()
    a, D = umn.lrc_time(S2, 6)                       # stand-in for A49-T01 on the five values S2
    assert all(6 * min(a * s % D, D - a * s % D) >= D for s in S2)
    t = F(a, D * g)
    assert all(nrm(t * v) >= F(1, 6) for v in vals)
    return t

def umn_r7(A):
    r = len(A[0]); rk = M.rank_exact
    i, j = next((i, j) for i, j in itertools.combinations(range(ROWS), 2) if rk([A[i], A[j]]) == 2)
    inP = [k for k in range(ROWS) if rk([A[i], A[j], A[k]]) == 2]
    def coords(l):
        for c1, c2 in itertools.combinations(range(r), 2):
            D = A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1]
            if D: return (F(l[c1] * A[j][c2] - l[c2] * A[j][c1], D), F(A[i][c1] * l[c2] - A[i][c2] * l[c1], D))
    reps = []
    for k in inP:
        a, b = coords(A[k]); s = 1 if (b > 0 or (b == 0 and a > 0)) else -1
        reps.append((math.atan2(float(s * b), float(s * a)), k, s, (s * a, s * b)))
    reps.sort(); lines = []
    for ang, k, s, ab in reps:
        if not lines or lines[-1][3][0] * ab[1] - lines[-1][3][1] * ab[0] != 0: lines.append((ang, k, s, ab))
    (_, k1, s1, _), (_, k2, s2, _) = lines[0], lines[1]
    m = [s1 * A[k1][c] + s2 * A[k2][c] for c in range(r)]
    assert all(rk([m, A[k]]) == 2 for k in range(ROWS))
    E = M.int_kernel([m], r)
    for tau in range(0, ROWS * (r - 2) + 1):                         # Lemma W(7)
        w = [sum(tau ** q * E[q][c] for q in range(len(E))) for c in range(r)]
        if all(dot(A[k], w) != 0 for k in range(ROWS)): break
    else: raise AssertionError('Lemma W(7) failed')
    STATS['tau'] = max(STATS['tau'], tau)
    v = [dot(A[k], w) for k in range(ROWS)]; assert abs(v[k1]) == abs(v[k2]) and len(set(map(abs, v))) <= 5
    t = w6(v); th = [t * c for c in w]
    L = max(sum(map(abs, A[k])) for k in range(ROWS)); rho = F(1, 42 * L)
    assert all(rho * sum(map(abs, A[k])) <= nrm(dot(A[k], th)) - F(1, 7) for k in range(ROWS))
    return th, rho, L

def rel_basis(x):
    return G1.relation_basis5(x)[0] if len(x) == 5 else Z.relation_basis(x)

def fail_bound(r, rho, b1):
    q = n2(b1)
    if r == 5: v = rho * rho * q / 64
    elif r == 4: v = 4 * rho * rho * q / 75
    else: v = rho * rho * q
    return v <= 1, float(v) ** 0.5

def accept_strict(u, a, D):
    return d4.ok(u, a, D) and all(7 * min(a * v % D, D - a * v % D) > D for v in u)

def chain_zr(u, A, x, log):
    r = len(x)
    while r >= 3:
        th0, rho, L = umn_r7(A); R = rel_basis(x)
        t, dist = C6.zr_readout(x, th0, rho, R)
        if t is not None:
            a_, D_ = t.numerator, t.denominator
            assert accept_strict(u, a_, D_)
            STATS['fire'][r] += 1
            log.append('rank %d: ZR output %d/%d (7min>D on all six)' % (r, a_, D_))
            return a_, D_, 'ZR%d' % r
        b1 = R[0]; ok, ratio = fail_bound(r, rho, b1); assert ok
        STATS['fail'][r] += 1; STATS['worst'][r] = max(STATS['worst'][r], ratio)
        g = 0
        for z in b1: g = gcd(g, z)
        assert g == 1 and dot(b1, x) == 0
        B = M.int_kernel([b1], r); Bm = [[B[q][i] for q in range(r - 1)] for i in range(r)]
        A = [[sum(A[row][i] * Bm[i][q] for i in range(r)) for q in range(r - 1)] for row in range(ROWS)]
        x = C6.solve(A, u); r -= 1
        g = 0
        for z in x: g = gcd(g, z)
        assert g == 1 and all(any(rw) for rw in A) and M.rank_exact(A) == r
        log.append('rank %d: ZR failed, C3 along b1 (|b1|_inf=%d, bound ratio %.3f)' % (r + 1, max(map(abs, b1)), ratio))
    how, a_, D_, L = threef.certify(u, [tuple(rw) for rw in A], tuple(x))
    assert d4.ok(u, a_, D_)
    log.append('rank 2: %s %d/%d (|x|_1=%d, 21L=%d)' % (how, a_, D_, abs(x[0]) + abs(x[1]), 21 * L))
    return a_, D_, how

def mode_chain(seed, per):
    rng = random.Random(seed); out = {}
    for target in (3, 2, 1):
        r = 6 - target; got = tries = 0
        while got < per and tries < 6000:
            tries += 1
            A0 = [[rng.randint(0, 3) for _ in range(r)] for _ in range(6)]
            x0 = [rng.randint(100, 2000) for _ in range(r)]
            u = sorted(dot(rw, x0) for rw in A0)
            if u[0] <= 0 or len(set(u)) < 6 or u[-1] <= 32: continue
            g = 0
            for v in u: g = gcd(g, v)
            if g != 1 or not g7.entry(u): continue
            lv = g7.lifts(u)
            if (g7.rank(list(lv)) if lv else 0) != target or not g7.d_fails_all(u): continue
            Bl = g7.basis_rows(list(lv)); K = g7.int_kernel(Bl, 6)
            A = [[K[q][i] for q in range(r)] for i in range(6)]; x = C6.solve(A, u)
            log = []; a_, D_, how = chain_zr(u, A, x, log)
            got += 1; out[(target, how)] = out.get((target, how), 0) + 1
            print('u=%s dimL=%d | %s' % (','.join(map(str, u)), target, ' ; '.join(log)), flush=True)
    print('CHAIN7-ZR seed=%d: R7 inputs certified by (dim L, route): %s' % (seed, dict(sorted(out.items()))))
    print('ZR output by rank %s; failures by rank %s; worst failure ratio to frozen bound %s; max tau (Lemma W(7)) %d; '
          'C1 rational search 0, C2 not used' % (STATS['fire'], STATS['fail'],
          {k: round(v, 4) for k, v in STATS['worst'].items()}, STATS['tau']))

def mode_stress(seed, count):
    rng = random.Random(seed)
    for r in (5, 4, 3):
        fire = fail = 0; worst = 0.0
        while fire + fail < count:
            A = [[rng.randint(-3, 3) for _ in range(r)] for _ in range(6)]
            if not all(any(rw) for rw in A) or M.rank_exact(A) != r: continue
            sc = 10 ** rng.randint(1, 9); x = [rng.randint(-sc, sc) for _ in range(r)]
            g = 0
            for z in x: g = gcd(g, z)
            if g != 1: continue
            u = [abs(dot(a, x)) for a in A]
            if 0 in u: continue
            th0, rho, L = umn_r7(A); R = rel_basis(x)
            t, dist = C6.zr_readout(x, th0, rho, R)
            if t is not None:
                fire += 1; assert t.numerator and accept_strict(u, t.numerator, t.denominator)
            else:
                fail += 1; ok, ratio = fail_bound(r, rho, R[0]); assert ok; worst = max(worst, ratio)
        print('STRESS7 seed=%d rank %d: %d (six-row family, primitive x up to 1e9), rho = 1/(42L): ZR output %d (all strict, '
              '7 min > D on six speeds); failed %d (frozen bound held in all; worst ratio %.4f)'
              % (seed, r, count, fire, fail, worst), flush=True)

def mode_edge(seed, fams):
    rng = random.Random(seed); tot = {}
    done = 0
    while done < fams:
        while True:
            A = [(rng.randint(-1, 3), rng.randint(0, 3)) for _ in range(6)]
            if all(a or b for a, b in A) and len(set(A)) == 6 and M.rank_exact([list(a) for a in A]) == 2: break
        before = sum(tot.values())
        L = max(abs(a) + abs(b) for a, b in A); T = 21 * L
        for X in (T - 1, T, T + 1):
            for s in range(-X, X + 1):
                for sg in (1, -1):
                    p = sg * (X - abs(s))
                    if p == 0 and sg == -1: continue
                    if gcd(s, p) != 1: continue
                    u = [a * s + b * p for a, b in A]
                    if min(u) <= 0 or len(set(u)) < 6: continue
                    how, a_, D_, _ = threef.certify(sorted(u), sorted(A, key=lambda ab: ab[0] * s + ab[1] * p), (s, p))
                    tot[(X - T, how)] = tot.get((X - T, how), 0) + 1
        if sum(tot.values()) > before: done += 1
    for (dx, how) in tot: assert (how == 'LR2-SQ') == (dx > 0)
    print('EDGE7 seed=%d families=%d: (|x|_1 - 21L, route) counts %s; LR2-SQ only strictly above 21L, equality layer to the '
          'finite table; all accepted (7 min >= D)' % (seed, fams, dict(sorted(tot.items()))))

def mode_w6(seed, count):
    rng = random.Random(seed); n = 0
    for _ in range(count):
        k = rng.randint(1, 5); vals = [rng.choice([-1, 1]) * rng.randint(1, 60) * rng.choice([1, 1, 2, 3, 6]) for _ in range(6)]
        vals = vals[:6]
        if len(set(abs(v) for v in vals)) > 5: vals[5] = vals[0]
        w6(vals); n += 1
    print('W6 seed=%d: %d random six-value inputs (<= 5 distinct |v|, signs, common factors, repeats): wrapper output satisfies '
          '||v t|| >= 1/6 for all six in all' % (seed, n))

if __name__ == '__main__':
    a = sys.argv[1:]
    {'chain': mode_chain, 'stress': mode_stress, 'edge': mode_edge, 'w6': mode_w6}[a[0]](int(a[1]), int(a[2]))
==== END FILE path=q058/g2.py
==== BEGIN FILE path=q066/bounds.py sha256=d2e4b857202d95c59e92bc80e960887206c628a8b576b3bddde2ff1126023ca0 bytes=14914 final_newline=1
"""PT019-Q066 (Opus, A02): reference algorithms with explicit loop counters, TEST harness for the bounds of sec 1-2.
NOT the frozen selector v0.1 (A49) nor t7.py (C45): those files are not in this seat's workspace; the binding to their code lines
is a GAP (see report sec 0).  Exact rational arithmetic throughout.

  S-LLL(delta)  textbook LLL: size reduction q = floor(mu + 1/2) (|mu| <= 1/2 after), swap iff D_k^2 < (delta - mu^2) D_{k-1}^2
                (STRICT), counters: swaps, rounds (k-loop iterations), size-reduction row operations
  S-SVP         Fincke-Pohst enumeration on a delta = 3/4 LLL basis with fixed radius R = |b1| (all vectors with |v| <= R are
                listed, so every shortest vector is found); counter: enumeration nodes (one node = one admissible integer
                coefficient at one level)
  S-HKZ         rank m <= 4: LLL(3/4) -> S-SVP -> canonical shortest vector (min norm, then lexicographic after sign
                normalisation) -> unimodular completion -> project to v^perp -> recurse
modes:
  hkz SEED COUNT     random integer lattices, rank 2..4, ambient dim rank or rank+1, entries up to 1e1..1e9: per level LLL swaps vs
                     log_{4/3} bound, enumeration nodes vs the frozen constants 12 / 65 / 396, correctness of the shortest vector
                     (independent check: enumeration on the UNREDUCED basis with the same radius, small cases)
  lll1 SEED COUNT    delta = 1 LLL, rank 2..5: swaps <= sum_{i<n} (d_i(B0) - 1); every swap lowers exactly one d_i by >= 1;
                     counts of 'deep' (factor <= 3/4) and 'shallow' swaps
  strict             the non-strict swap rule loops at delta = 1 on the basis (1,0),(0,1) (exact demonstration)"""
import sys, random, math, itertools
from fractions import Fraction as F
from math import floor, log, gcd

def dot(a, b): return sum(x * y for x, y in zip(a, b))
def flog(x):
    x = F(x); return math.log(x.numerator) - math.log(x.denominator)

def gso_gram(G):
    """GSO from an exact Gram matrix (works for projected rational lattices): returns mu, D (squared lengths)"""
    n = len(G); mu = [[F(0)] * n for _ in range(n)]; D = [F(0)] * n
    for i in range(n):
        for j in range(i):
            mu[i][j] = (G[i][j] - sum(mu[j][k] * mu[i][k] * D[k] for k in range(j))) / D[j]
        D[i] = G[i][i] - sum(mu[i][k] ** 2 * D[k] for k in range(i))
    return mu, D

def gram(B): return [[F(dot(a, b)) for b in B] for a in B]

def lll(B, delta, inner=None, cnt=None, maxswaps=None):
    """S-LLL on vectors B (lists of Fractions or ints); inner(a,b) defaults to the dot product"""
    inner = inner or (lambda a, b: F(dot(a, b)))
    B = [list(b) for b in B]; n = len(B); k = 1
    cnt = cnt if cnt is not None else {}
    for key in ('swaps', 'rounds', 'rowops', 'deep', 'shallow'): cnt.setdefault(key, 0)
    G = lambda: [[inner(a, b) for b in B] for a in B]
    while k < n:
        cnt['rounds'] += 1
        for j in range(k - 1, -1, -1):
            mu, D = gso_gram(G()); q = floor(mu[k][j] + F(1, 2))
            if q:
                B[k] = [x - q * y for x, y in zip(B[k], B[j])]; cnt['rowops'] += 1
        mu, D = gso_gram(G())
        if D[k] < (delta - mu[k][k - 1] ** 2) * D[k - 1]:
            newD = D[k] + mu[k][k - 1] ** 2 * D[k - 1]
            cnt['deep' if newD <= F(3, 4) * D[k - 1] else 'shallow'] += 1
            B[k], B[k - 1] = B[k - 1], B[k]; cnt['swaps'] += 1; k = max(k - 1, 1)
            if maxswaps is not None and cnt['swaps'] > maxswaps: raise RuntimeError('swap cap exceeded')
        else:
            k += 1
    return B, cnt

def dets(B, inner=None):
    inner = inner or (lambda a, b: F(dot(a, b)))
    mu, D = gso_gram([[inner(a, b) for b in B] for a in B]); out = []; p = F(1)
    for d in D: p *= d; out.append(p)
    return out

def enum_all(B, R2, inner, cnt):
    """Fincke-Pohst: all coefficient vectors c != 0 with |sum c_i b_i|^2 <= R2; counts nodes"""
    m = len(B); mu, D = gso_gram([[inner(a, b) for b in B] for a in B]); out = []
    def rec(j, c, partial):
        # centre of c_j given c_{j+1..m-1}
        ctr = -sum(c[i] * mu[i][j] for i in range(j + 1, m))
        rem = R2 - partial
        if rem < 0: return
        # |c_j - ctr|^2 D_j <= rem
        rad2 = rem / D[j]
        lo = math.ceil(ctr - F(math.isqrt(int(rad2 * 10 ** 0) + 1) + 1))
        lo = math.floor(ctr) - math.isqrt(int(rad2) + 1) - 1
        hi = math.ceil(ctr) + math.isqrt(int(rad2) + 1) + 1
        for cj in range(lo, hi + 1):
            t = (cj - ctr) ** 2 * D[j]
            if t <= rem:
                cnt['nodes'] += 1
                c2 = c[:]; c2[j] = cj
                if j == 0:
                    if any(c2): out.append(c2)
                else:
                    rec(j - 1, c2, partial + t)
    rec(m - 1, [0] * m, F(0))
    return out

def canon(v):
    for x in v:
        if x: return tuple(v) if x > 0 else tuple(-y for y in v)
    return tuple(v)

def complete(c):
    """unimodular integer matrix (list of rows) whose first row is c (gcd(c) = 1); counts Euclid steps"""
    m = len(c); steps = 0; c0 = list(c)
    # column operations reducing c to e_1, tracked in U (c * U = e_1) ; return rows of U^{-1}
    U = [[int(i == j) for j in range(m)] for i in range(m)]; c = list(c)
    while sum(1 for x in c if x) > 1 or c[0] == 0:
        nz = [i for i in range(m) if c[i]]; p = min(nz, key=lambda i: abs(c[i]))
        for i in nz:
            if i != p:
                q = c[i] // c[p]; c[i] -= q * c[p]; steps += 1
                for row in U: row[i] -= q * row[p]
        if c[p] and p != 0 and all(c[i] == 0 for i in range(m) if i != p):
            c[0], c[p] = c[p], c[0]
            for row in U: row[0], row[p] = row[p], row[0]
    if c[0] == -1:
        c[0] = 1
        for row in U: row[0] = -row[0]
    assert c[0] == 1
    # U has c*U = e1 ; inverse W = U^{-1} has first row c
    W = inv_int(U); assert list(W[0]) == c0
    return W, steps

def inv_int(U):
    n = len(U); A = [[F(x) for x in row] + [F(int(i == j)) for j in range(n)] for i, row in enumerate(U)]
    for c in range(n):
        p = next(i for i in range(c, n) if A[i][c] != 0); A[c], A[p] = A[p], A[c]
        piv = A[c][c]; A[c] = [x / piv for x in A[c]]
        for i in range(n):
            if i != c and A[i][c] != 0:
                f = A[i][c]; A[i] = [x - f * y for x, y in zip(A[i], A[c])]
    W = [[A[i][n + j] for j in range(n)] for i in range(n)]
    assert all(x.denominator == 1 for row in W for x in row)
    return [[int(x) for x in row] for row in W]

NODE_BOUND = {1: 3, 2: 12, 3: 65, 4: 396}

def hkz(B, log_):
    """S-HKZ on integer basis B (rank m <= 4). Works on the projected lattice via its Gram form."""
    m = len(B); prefix = []; cur = [list(b) for b in B]
    def proj_inner_factory(P):
        # inner product of projections onto span(P)^perp, exact
        if not P: return lambda a, b: F(dot(a, b))
        Bs = []
        for p in P:
            v = [F(x) for x in p]
            for q in Bs: v = [x - (dot(p, q) / dot(q, q)) * y for x, y in zip(v, q)]
            Bs.append(v)
        def ip(a, b):
            pa = [F(x) for x in a]; pb = [F(x) for x in b]
            for q in Bs:
                qq = dot(q, q); pa = [x - (dot(a, q) / qq) * y for x, y in zip(pa, q)]; pb = [x - (dot(b, q) / qq) * y for x, y in zip(pb, q)]
            return dot(pa, pb)
        return ip
    while cur:
        mm = len(cur); ip = proj_inner_factory(prefix)
        d0 = dets(cur, ip); dsP = dets(prefix)[-1] if prefix else F(1)
        phi0 = F(1)
        for v in d0[:-1]: phi0 *= v
        bound = flog(phi0 * dsP ** (mm - 1)) / log(4 / 3) if mm > 1 and phi0 * dsP ** (mm - 1) > 1 else 0.0
        cnt = {}; red, cnt = lll(cur, F(3, 4), ip, cnt)
        assert cnt['swaps'] <= bound + 1e-9, ('LLL bound', cnt, bound)
        mu, D = gso_gram([[ip(a, b) for b in red] for a in red])
        assert all(D[k] * 2 >= D[k - 1] for k in range(1, mm))
        R2 = D[0]; ec = {'nodes': 0}; sols = enum_all(red, R2, ip, ec)
        assert ec['nodes'] <= NODE_BOUND[mm], ('enum bound', ec, mm)
        best = min(ip(*(2 * [[sum(c[i] * red[i][t] for i in range(mm)) for t in range(len(red[0]))]])) for c in sols)
        cands = []
        for c in sols:
            v = [sum(c[i] * red[i][t] for i in range(mm)) for t in range(len(red[0]))]
            if ip(v, v) == best: cands.append((canon(v), c))
        v, c = min(cands)
        g = 0
        for x in c: g = gcd(g, x)
        c = [x // g for x in c] if g else c
        assert g == 1                                           # a shortest vector is primitive
        W, steps = complete(c)
        newb = [[sum(W[r][i] * red[i][t] for i in range(mm)) for t in range(len(red[0]))] for r in range(mm)]
        log_.append(dict(rank=mm, swaps=cnt['swaps'], swap_bound=bound, rounds=cnt['rounds'], rowops=cnt['rowops'],
                         nodes=ec['nodes'], node_bound=NODE_BOUND[mm], euclid=steps, nshortest=len(cands)))
        prefix.append(newb[0]); cur = newb[1:]
    return prefix

def check_shortest(B):
    """independent: enumeration on the unreduced basis, same radius |b1(LLL)|; returns minimal squared norm"""
    red, _ = lll(B, F(3, 4)); R2 = F(dot(red[0], red[0])); ec = {'nodes': 0}
    sols = enum_all([list(map(F, b)) for b in B], R2, lambda a, b: F(dot(a, b)), ec)
    return min(F(dot(v, v)) for v in ([[sum(c[i] * B[i][t] for i in range(len(B))) for t in range(len(B[0]))] for c in sols]))

def full_rank(B):
    M = [[F(x) for x in r] for r in B]; r = 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]; M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r == len(B)

def rand_basis(rng, m, amb, sc, skew=False):
    """random full-rank basis; skew=True: entries small, then 3m..6m random elementary row operations with multipliers up to
    sc (a heavily non-reduced basis of a lattice with short vectors: forces many swaps)"""
    while True:
        if not skew:
            B = [[rng.randint(-sc, sc) for _ in range(amb)] for _ in range(m)]
        else:
            B = [[rng.randint(-9, 9) for _ in range(amb)] for _ in range(m)]
            if not full_rank(B): continue
            for _ in range(rng.randint(3 * m, 6 * m)):
                i, j = rng.sample(range(m), 2); q = rng.randint(-sc, sc)
                B[i] = [x + q * y for x, y in zip(B[i], B[j])]
        if full_rank(B): return B

def mode_hkz(seed, count):
    rng = random.Random(seed); worst = {}; maxratio = 0.0; n = 0; checked = 0
    out = open('hkz_levels.tsv', 'w'); out.write('case\trank\tswaps\tswap_bound_log43\trounds\trowops\tenum_nodes\tnode_bound\teuclid_steps\tn_shortest\n')
    while n < count:
        m = rng.randint(2, 4); amb = m + rng.randint(0, 1); sc = 10 ** rng.randint(1, 9)
        B = rand_basis(rng, m, amb, sc, skew=(n % 2 == 1)); log_ = []
        P = hkz(B, log_)
        if sc <= 10 ** 3 and m <= 3 and n % 2 == 0:
            assert F(dot(P[0], P[0])) == check_shortest(B); checked += 1
        for e in log_:
            out.write('%d\t%d\t%d\t%.2f\t%d\t%d\t%d\t%d\t%d\t%d\n' % (n, e['rank'], e['swaps'], e['swap_bound'], e['rounds'], e['rowops'],
                                                                   e['nodes'], e['node_bound'], e['euclid'], e['nshortest']))
            worst[e['rank']] = max(worst.get(e['rank'], 0), e['nodes'])
            if e['swap_bound'] > 0: maxratio = max(maxratio, e['swaps'] / e['swap_bound'])
        n += 1
    out.close()
    print('HKZ seed=%d: %d lattices (rank 2..4, entries up to 1e9): every level LLL(3/4) swaps <= log_{4/3}(Phi0 d_s(P)^(m-1)) '
          '(max ratio %.3f); enumeration nodes max by rank %s vs frozen bounds %s; shortest vector confirmed by an independent '
          'enumeration on the unreduced basis in %d small cases; per-level rows in hkz_levels.tsv'
          % (seed, count, maxratio, dict(sorted(worst.items())), {k: NODE_BOUND[k] for k in (2, 3, 4)}, checked))

def mode_lll1(seed, count):
    rng = random.Random(seed); n = 0; stats = {}
    out = open('lll1_runs.tsv', 'w'); out.write('case\trank\tswaps\tdeep\tshallow\trounds\trowops\tbound_sum_di_minus_1_log10\n')
    while n < count:
        m = rng.randint(2, 5); amb = m + rng.randint(0, 2); sc = 10 ** rng.randint(1, 6)
        B = rand_basis(rng, m, amb, sc, skew=(n % 2 == 1)); d0 = dets(B)
        bound = sum(d - 1 for d in d0[:-1])
        # instrumented run: check each swap lowers exactly one d_i by >= 1 and no d_i increases
        cnt = {}; Bc = [list(b) for b in B]; prev = [int(x) for x in d0]
        red, cnt = lll(Bc, F(1), None, cnt, maxswaps=int(bound))
        after = [int(x) for x in dets(red)]
        assert all(a <= p for a, p in zip(after, prev)) and after[-1] == prev[-1]
        assert cnt['swaps'] <= bound
        mu, D = gso_gram(gram(red))
        assert all(abs(mu[i][j]) <= F(1, 2) for i in range(m) for j in range(i))
        assert all(D[k] >= (1 - mu[k][k - 1] ** 2) * D[k - 1] for k in range(1, m))
        out.write('%d\t%d\t%d\t%d\t%d\t%d\t%d\t%.2f\n' % (n, m, cnt['swaps'], cnt['deep'], cnt['shallow'], cnt['rounds'], cnt['rowops'],
                                                          flog(bound) / math.log(10) if bound > 0 else 0))
        s = stats.setdefault(m, [0, 0, 0, 0]); s[0] = max(s[0], cnt['swaps']); s[1] = max(s[1], cnt['shallow']); s[2] += 1
        s[3] = max(s[3], cnt['rounds'] - 2 * cnt['swaps'] - (m - 1))
        n += 1
    out.close()
    print('LLL1 seed=%d: %d lattices (rank 2..5, entries up to 1e6), delta = 1, strict swap rule: terminated in all; final basis '
          'size-reduced and Lovasz(delta=1) in all; final d_i <= initial d_i for every i, d_n unchanged; swaps <= sum_{i<n}(d_i(B0)-1) in all. '
          'by rank: (max swaps, max shallow swaps, cases, max of rounds - 2 swaps - (n-1)) = %s'
          % (seed, count, {k: tuple(v) for k, v in sorted(stats.items())}))

def mode_strict():
    B = [[1, 0], [0, 1]]; k = 1; it = 0; seen = []
    while it < 10:
        mu, D = gso_gram(gram(B))
        if D[k] <= (1 - mu[k][k - 1] ** 2) * D[k - 1]:          # NON-strict rule
            B[k], B[k - 1] = B[k - 1], B[k]; it += 1; seen.append(tuple(map(tuple, B)))
        else: break
    loops = len(set(seen)) < len(seen)
    cnt = {}; _, cnt = lll([[1, 0], [0, 1]], F(1), None, cnt)
    print('STRICT: basis (1,0),(0,1), delta = 1: non-strict rule swapped %d times in 10 steps, revisiting states: %s (cycle, '
          'no termination); strict rule: %d swaps, terminates' % (it, loops, cnt['swaps']))

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'strict': mode_strict()
    else: {'hkz': mode_hkz, 'lll1': mode_lll1}[a[0]](int(a[1]), int(a[2]))
==== END FILE path=q066/bounds.py
==== BEGIN FILE path=q066/RERUN.sh sha256=7b946518479964705b00e99ac9fd37563293c90ead497e7d1b210142d17f380a bytes=284 final_newline=1
#!/bin/sh
# PT019-Q066-A02 rerun (deterministic seeds); compare outputs with SHA256SUMS
python3 -I bounds.py strict > strict.out
python3 -I bounds.py hkz 1 2000 > hkz.out        # also writes hkz_levels.tsv
python3 -I bounds.py lll1 2 2000 > lll1.out      # also writes lll1_runs.tsv
==== END FILE path=q066/RERUN.sh
==== BEGIN FILE path=q071/a3ref.py sha256=c3969ee7175d3231339accb22d1ef0c7e5a4e7a6ab4bfa4649c4c00bfa133ae7 bytes=7538 final_newline=1
"""PT019-Q071 (Opus, A02): reference specs for A49 a3 eliminations (NOT the frozen selector.py; binding = P-conditions, GAP).
  R-EU  multi-entry Euclid on a in Z^k \\ 0: each pass takes the entry of least nonzero |.| as pivot p and replaces every other
        entry a_i by a_i - q p.  floor rule: q = a_i // p (residue in [0,|p|)); round rule: q = floor(a_i/p + 1/2) (|res| <= |p|/2).
        counters: passes, division steps (one a_i <- a_i - q p with q != 0)
        bounds (X = max|a_i|):  round: passes <= floor(log2 X) + 1 ;  floor (on |a_i|, all >= 0): passes <= 2 floor(log2 X) + k + 1 ;
        division steps <= (k-1) * passes ; entries never exceed X in absolute value
  R-AF  extended Euclid on (a, b), 0 < b <= a = X: steps <= 2 floor(log2 X) + 2  (halving every two steps)
  R-IB  image basis of integer generators v_1..v_k in Z^r spanning Z^r-rank r (r <= 4): Delta = |det| of the first nonsingular
        r x r selection; append Delta*e_i; row-by-row R-EU on residues mod Delta (entries kept in (-Delta, Delta));
        round rule; passes per coordinate <= floor(log2 Delta) + 1; division steps <= r (k + r - 1) (floor(log2 Delta) + 1)
modes: eu SEED COUNT | af SEED COUNT | ib SEED COUNT"""
import sys, random, math, itertools
from fractions import Fraction as F
def lg(X): return X.bit_length() - 1          # floor(log2 X), X >= 1

def multi_euclid(a, rule):
    a = [abs(x) for x in a] if rule == 'floor' else list(a)       # floor rule is specified on nonnegative entries
    passes = steps = 0; X = max(abs(x) for x in a); mx = X
    while sum(1 for x in a if x) > 1:
        passes += 1; p = min((i for i in range(len(a)) if a[i]), key=lambda i: (abs(a[i]), i))
        for i in range(len(a)):
            if i != p and a[i]:
                q = a[i] // a[p] if rule == 'floor' else math.floor(F(a[i], a[p]) + F(1, 2))
                if q: a[i] -= q * a[p]; steps += 1
                mx = max(mx, abs(a[i]))
    g = abs(next(x for x in a if x))
    return g, passes, steps, mx

def ext_euclid(a, b):
    r0, r1, s0, s1, t0, t1, steps = a, b, 1, 0, 0, 1, 0
    while r1:
        q = r0 // r1; r0, r1 = r1, r0 - q * r1; s0, s1 = s1, s0 - q * s1; t0, t1 = t1, t0 - q * t1; steps += 1
    assert s0 * a + t0 * b == r0
    return r0, s0, t0, steps

def det(M):
    M = [[F(x) for x in r] for r in M]; n = len(M); d = F(1)
    for c in range(n):
        p = next((i for i in range(c, n) if M[i][c] != 0), None)
        if p is None: return 0
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]; M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return int(d)

def image_basis(V, r):
    """V: list of k generators in Z^r (rank r). returns lower-triangular-ish basis (rows) and counters"""
    sel = next(S for S in itertools.combinations(range(len(V)), r) if det([V[i] for i in S]) != 0)
    D = abs(det([V[i] for i in sel]))
    G = [list(v) for v in V] + [[D * int(i == j) for j in range(r)] for i in range(r)]
    basis = []; steps = 0; mx = 0
    for c in range(r):
        # reduce coordinate c over the generators (columns = generators), keep everything mod D in later coords
        col = [g[c] for g in G]
        while sum(1 for x in col if x) > 1:
            p = min((i for i in range(len(G)) if G[i][c]), key=lambda i: (abs(G[i][c]), i))
            for i in range(len(G)):
                if i != p and G[i][c]:
                    q = math.floor(F(G[i][c], G[p][c]) + F(1, 2))                  # round rule
                    if q:
                        G[i] = [x - q * y for x, y in zip(G[i], G[p])]; steps += 1
                    G[i] = [G[i][j] if j <= c else G[i][j] % D for j in range(r)]      # D e_j lies in the lattice
            col = [g[c] for g in G]
            mx = max(mx, max(abs(x) for g in G for x in g))
        p = next(i for i in range(len(G)) if G[i][c]); basis.append(G[p]); G = [g for i, g in enumerate(G) if i != p]
    return basis, D, steps, mx

def mode_eu(seed, count):
    rng = random.Random(seed); worst = {'round': 0.0, 'floor': 0.0}; grow = 0
    for _ in range(count):
        k = rng.randint(2, 7); X = 10 ** rng.randint(1, 30); a = [rng.randint(-X, X) for _ in range(k)]
        if not any(a): continue
        Xm = max(abs(x) for x in a)
        for rule in ('round', 'floor'):
            g, P, S, mx = multi_euclid(a, rule)
            bp = lg(Xm) + 1 if rule == 'round' else 2 * lg(Xm) + k + 1
            assert P <= bp and S <= (k - 1) * P and mx <= Xm and g == math.gcd(*a)
            worst[rule] = max(worst[rule], P / bp)
    print('EU seed=%d: %d vectors (k = 2..7, entries up to 1e30): gcd correct; passes within bound for both rules (max ratio round '
          '%.3f, floor %.3f); division steps <= (k-1) passes; entries never above X' % (seed, count, worst['round'], worst['floor']))

def mode_af(seed, count):
    rng = random.Random(seed); worst = 0.0
    for _ in range(count):
        X = 10 ** rng.randint(1, 30); a = rng.randint(1, X); b = rng.randint(1, a)
        g, s, t, st = ext_euclid(a, b); bd = 2 * lg(a) + 2; assert st <= bd; worst = max(worst, st / bd)
        assert abs(s) <= max(1, b // g) and abs(t) <= max(1, a // g)       # cofactor sizes (TEST of the classical bound)
    fib = [1, 1]
    while len(fib) < 90: fib.append(fib[-1] + fib[-2])
    g, s, t, st = ext_euclid(fib[-1], fib[-2]); assert st <= 2 * lg(fib[-1]) + 2
    print('AF seed=%d: %d pairs (up to 1e30) + Fibonacci worst case F89/F88 (%d steps, bound %d): steps <= 2 floor(log2 a) + 2 in '
          'all; Bezout cofactors |s| <= b/g, |t| <= a/g in all; max ratio %.3f' % (seed, count, st, 2 * lg(fib[-1]) + 2, worst))

def in_lattice(B, v):
    # B lower triangular in the sense: B[c] has zeros before c? check by solving with fractions
    r = len(v); M = [[F(B[j][i]) for j in range(r)] + [F(v[i])] for i in range(r)]
    for c in range(r):
        p = next(i for i in range(c, r) if M[i][c] != 0); M[c], M[p] = M[p], M[c]
        for i in range(r):
            if i != c and M[i][c] != 0:
                f = M[i][c] / M[c][c]; M[i] = [x - f * y for x, y in zip(M[i], M[c])]
    return all((M[i][r] / M[i][i]).denominator == 1 for i in range(r))

def mode_ib(seed, count):
    rng = random.Random(seed); worst = 0.0; done = 0
    while done < count:
        r = rng.randint(2, 4); k = rng.randint(r, r + 3); X = 10 ** rng.randint(1, 8)
        V = [[rng.randint(-X, X) for _ in range(r)] for _ in range(k)]
        if not any(det([V[i] for i in S]) for S in itertools.combinations(range(k), r)): continue
        B, D, S, mx = image_basis(V, r)
        bound = r * (k + r - 1) * (lg(D) + 1)
        assert S <= bound, (S, bound)
        assert all(in_lattice(B, v) for v in V)                       # generators lie in the basis lattice
        assert abs(det(B)) == abs(det_lattice(V, r))                   # same lattice (same covolume, B inside)
        worst = max(worst, S / bound); done += 1
    print('IB seed=%d: %d generator sets (rank r = 2..4, k = r..r+3, entries up to 1e8): basis spans exactly the generated lattice '
          '(contains all generators, same determinant); division steps <= r(k+r-1)(floor(log2 Delta) + 1) in all; '
          'max ratio %.4f' % (seed, count, worst))

def det_lattice(V, r):
    g = 0
    for S in itertools.combinations(range(len(V)), r): g = math.gcd(g, det([V[i] for i in S]))
    return g

if __name__ == '__main__':
    a = sys.argv[1:]
    {'eu': mode_eu, 'af': mode_af, 'ib': mode_ib}[a[0]](int(a[1]), int(a[2]))
==== END FILE path=q071/a3ref.py
==== BEGIN FILE path=q071/RERUN.sh sha256=97aa3646d9d0718c8cdd86df993f315706b5abe12eca4d655bea4fd81a37a3d6 bytes=171 final_newline=1
#!/bin/sh
# PT019-Q071-A02 rerun (deterministic seeds)
python3 -I a3ref.py eu 1 2000 > eu.out
python3 -I a3ref.py af 2 5000 > af.out
python3 -I a3ref.py ib 3 300 > ib.out
==== END FILE path=q071/RERUN.sh
==== BEGIN FILE path=q071/extract_src.py sha256=24c536fb4a044783a6dece9b53333f649e80f4d2a58bc14f3bd57e82b8eeae57 bytes=1060 final_newline=1
"""extract the plain-text source archive PT019-Q071-A02-SRC.md back into files and check every SHA-256.
usage: python3 -I extract_src.py PT019-Q071-A02-SRC.md OUTDIR"""
import sys, os, hashlib
B = '=' * 4 + ' BEGIN' + ' FILE '; E = '=' * 4 + ' END' + ' FILE '
lines = open(sys.argv[1], encoding='utf-8').read().split('\n'); out = sys.argv[2]; i = 0; n_ok = 0
while i < len(lines):
    L = lines[i]
    if L.startswith(B):
        f = dict(kv.split('=', 1) for kv in L[len(B):].split(' '))
        j = i + 1
        while not lines[j].startswith(E + 'path=' + f['path']): j += 1
        body = '\n'.join(lines[i + 1:j]) + ('\n' if f['final_newline'] == '1' else '')
        data = body.encode('utf-8'); assert len(data) == int(f['bytes']), f['path']
        assert hashlib.sha256(data).hexdigest() == f['sha256'], ('SHA mismatch', f['path'])
        p = os.path.join(out, f['path']); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(data)
        n_ok += 1; i = j
    i += 1
print('extracted and SHA-verified %d files into %s' % (n_ok, out))
==== END FILE path=q071/extract_src.py
~~~~
```
END claude/PT019-Q071-A02-SRC.md

BEGIN claude/PT019-Q045-A02.md | sha256 05242f69b2a96c3b6554c87caf4d3d3b21688f85abd283b0c279c72462087106 | bytes 9996 | final_newline 1
````text
# PT019-Q045-A02 · UMN-r 立方体接上 B1-15「命中或降秩」：N = 7 秩 3、4、5 支的闭合链（Opus）

2026-12-08（+08）｜A02 Opus → A00 技术主席；经 A03 Hesper 转交，复核 A04 Kimi

**依据：**
- Q045 卡
- 裁定 14（PT008-TF-R003a-CHAIR-RULING14-1857，6f14d3a9…）
- B1-15 v1.2 定稿（zip c3c9b094…，包内 SHA256SUMS 5 项全过；裁定 31 按限定范围登记 PROOF）
- Kimi B1-15 v1.1 复签（9ed29d09…）
- Q039（UMN）、Q042（G(7)、4d、秩二支构造覆盖）、Q043-A02（K1、R12、UMN-r）

**状态：**
- 本件的组合定理与 UMN-r 未签，记 **OPEN（附证明待审）**；
- 计算记 **TEST**；
- M2 整支、TF-N 记 OPEN。

## 0 · 一页版

**问 1（读出步是否只依赖立方体存在性）：是。**
- B1-15 的读出（C1 LRr-CUBE）只用到两样东西：
  - 一个开立方体 Q(θ₀, ρ) ⊂ S°，0 < ρ ≤ 1/2；
  - 由 C2 整数判据选出的阶 k。
- 降秩（C3）只用成员自身的短对偶关系，以及在每个子族上**重新**取立方体。
- 两步都**没有用到 IL 假设，也没有用到 NO-POS**。B1-15 的原文写明，NO-POS 已被三个出口替换：
  - 秩 2 的 EMPTY；
  - 秩 2 的 B1-14 边界；
  - 秩 ≥ 3 的 NO-CUBE。
  三个出口都只在「确证无内点」后才进入（§3.1 第 3 步）。

**问 2（闭合链）：成立。**
- UMN-r 对每个秩 ≥ 2、行非零的族都给出显式立方体，所以上述三个出口**永不进入**。
- 链条为：UMN-r 立方体 →（C1 命中读时）或（C3 降秩）→ … → 秩二（Q039、Q042 已签）。
- 降秩在秩 2 停止，从不降到秩 1；起始秩 1 的族（3f）走 Q043 的 R12。
- 全链有限终止，每个输入都得到整数证书（§2）。

**问 3：** 不适用。没有仍需 IL 或 NO-POS 的步骤。

**由此，N = 7 冻结残余 R₇ 的五个维数格全部有出口（§3）：**

| dim L | 出口 |
|---|---|
| 0 | 被 E0 排除 |
| 1、2、3 | 本链 |
| 4 | 已签 |
| 5 | R12 |

尚需送签的是：UMN-r、G(7)-r（G(7) 推广到 dim L = 1、2、3）、K1、R12，以及本件的组合。

**TEST：** 9 个实际 R₇ 输入（起始秩 3、4、5 各 3 个，u₆ > 32）全部沿链出证（`chain7.out`）。值得注意的是，C2 给出的 k 很大（10³ 到 10⁷），所以实测中 C1 的直接命中分支从不触发，成员总是先降到秩 2，再由 LR2-SQ 或 4d 有限表出证。

## 1 · 核对：B1-15 与裁定 14 的每一步依赖什么

| 步骤（B1-15 v1.2） | 用到的前提 | 是否需要 IL / NO-POS |
|---|---|---|
| §2.1 立方体 | Q(θ₀, ρ) ⊂ S°，0 < ρ ≤ 1/2。取 ρ = min_i (‖ℓ_i·θ₀‖ − 1/N)/\|ℓ_i\|₁ 时自动满足 | 否 |
| §2.2 C1 LRr-CUBE | 立方体、A_k > r·s^k、x 本原且 Box(k)^r 中无非零 m 使 m·x = 0 | 否 |
| §2.3 C2 | 只要 ρ = p/q > 0，就存在 k 使 q^{2k} > r(2k+1)(q² − 4p²)^k | 否 |
| §2.4 读出 | t 构成正测度开集，所以按 d 逐个搜索有理 t = a/d 必在有限步内命中；整数验收 | 否 |
| §3.1 三步判定 | 只是**寻找**立方体的方法；出口只在确证无内点后才进入 | 否。本件用 UMN-r 直接给出立方体，不再需要这三步 |
| §3.2 降秩 | c = m/gcd(m)，B_c 为本原饱和核基，x = B_c x′，rank(A B_c) = r − 1 | 否 |
| §3.3 递归 | 每级重算 θ₀、ρ、k；每级子族有限；秩严格下降 | 否 |
| §3.4 出口 | EMPTY、B1-14、NO-CUBE、C7 | 这里原先依赖「无内点是否可能」。UMN-r 证明不可能（§2 步骤 1） |
| 裁定 14（LR-3c） | 降秩步骤与终止性 PROOF；LR3C-NO-POS 保留为开放出口 | NO-POS 已由 B1-15 改道为上述三个出口，本链不经过它 |

**IL 的出处：** IL 安全开立方体（TC(6)，裁定 54）原本是「立方体存在性」的来源之一，而且要求族满足 IL 假设。UMN-r 不需要这个假设，只需要 A49-T01。

## 2 · 定理 CL7（闭合链；OPEN，附证明待审）

**设定：** N = 7，n = 6。u ∈ R₇，即冻结 L1 域中 E₇ 成立且 15 对 (d) 都不通过，并且 d := dim L(u) ∈ {1, 2, 3}；令 r = 6 − d ∈ {5, 4, 3}。

**陈述：** 下述过程有限步终止，并给出 0 < a < D，使 7·min(a·u_k mod D, D − a·u_k mod D) ≥ D 对 k = 1..6 成立。

**过程与引用：**

0. **分派（G(7)-r）。** 由 G(7)(2)（已签），L(u) = span(V⁽⁷⁾ ∩ u^⊥)。
   - 取 d 条独立提升，作整数核，得秩 r 的饱和格 Λ ∋ u，u = A·x，x ∈ Z^r 本原。
   - 键是 d 维 L 的本原 Plücker 向量（C(6, d) 个坐标），候选集有限。
   - 证明逐条照搬 G(7)，只改维数，需送签。
1. **立方体（UMN-r，Q043 §6）。**
   - A 列满秩 r；A 的行都非零，因为 u_k = ℓ_k·x > 0。
   - 由 UMN-r 与 A49-T01（预印本 v1.0.1，039734a2…），得 θ₀ ∈ Q^r，使 ‖ℓ_k·θ₀‖ ≥ 1/6。
   - 令 ρ = min_k (‖ℓ_k·θ₀‖ − 1/7)/|ℓ_k|₁ ≥ 1/(42L) > 0，ρ ≤ 1/2。由 B1-15 §2.1，开立方体 Q(θ₀, ρ) ⊂ S°。
   - **所以 §3.1 的「无内点」永不成立，NO-CUBE、EMPTY、B1-14 出口都不进入。**
2. **阶（C2，已签）。** 取满足 q^{2k} > r(2k+1)(q² − 4p²)^k 的整数 k（ρ = p/q）。这样的 k 存在，因为 1 − 4ρ² < 1。
3. **命中（C1，已签）。** 若 Box(k)^r 中没有非零 m 使 m·x = 0，由 LRr-CUBE 存在有理 t，使 t·x mod 1 ∈ Q，于是 ‖u_k·t‖ > 1/7。按 §2.4 有限步搜出 a/d，整数验收，结束。
4. **降秩（C3，已签；裁定 14 同型）。** 否则：
   - 取一个这样的 m，令 c = m/gcd(m)，x = B_c·x′，A′ = A·B_c，秩为 r − 1。
   - A′ 仍饱和：A·Z^r 饱和，B_c 饱和，所以 A′·Z^{r−1} = span(A′) ∩ Z⁶。
   - A′ 的行仍非零，因为 u 不变且分量为正；x′ 本原。
   - **若 r − 1 ≥ 3，** 回到步骤 1，在 A′ 上重新取立方体。
   - **若 r − 1 = 2，** 转步骤 5。
5. **秩二（Q039 UMN、Q042 4d，均已签）。**
   - 对 (A′, x′)：UMN 中心，ρ′ = 1/(42L′)。
   - ‖x′‖₁ > 21L′ 时用 LR2-SQ（裁定 54）直出。
   - 否则 x′ ∈ F_{A′}，先查配对分母，落空时调用 C45（da69f104…），再做整数验收，结束。

**终止：**
- 步骤 4 至多执行 r − 2 次（5 → 4 → 3 → 2），每次秩严格减 1。
- 步骤 3、5 都是有限步。
- 过程从不降到秩 1，因为秩 2 由步骤 5 处理，不再降秩。

**与 B1′ 的有限候选族口径：**
- 顶层键有限（G(7)-r）；
- 每级子族由 c ∈ { 本原，‖c‖∞ ≤ k } 索引，有限；
- 秩二有限表有限。
- 所以全部族与表构成与 u 无关的有限集（一般不可枚举，按 Q015 按需出证）。∎

## 3 · N = 7 冻结残余 R₇ 的全覆盖表（送签状态）

| dim L | 秩 | 出口 | 状态 |
|---|---|---|---|
| 0 | — | E0：被冻结入口排除 | PROOF（Q034、Q039） |
| 1 | 5 | 本链（裁定 57 的开立方构造仍在其签署范围内有效，本链覆盖全部） | OPEN（本件，待审） |
| 2 | 4 | 本链 | OPEN（本件，待审） |
| 3 | 3 | 本链 | OPEN（本件，待审） |
| 4 | 2 | G(7) + UMN + 4d | PROOF（Q042，冻结数学域） |
| 5 | 1 | K1 + R12 → 秩二 4d | OPEN（Q043，待审） |

上层出口（规范化、FSR、(d) 读出）均已签。U32 只按已绑定的证书条目扣除，不影响覆盖。

**若 UMN-r、G(7)-r、K1、R12 与本组合都签署：** N = 7 的 CONJ-B1′ 就有了完整的构造覆盖。此时每个输入都按「入口 → 维数 → 族 → 降秩 → 秩二读时或有限表」走完，依赖只有 A49-T01 与 C45 两个已签选时器。

## 4 · 一般 N 的含意（IDEA）

把 A49-T01 换成 LRC(N − 1)，链条的结构不变：E0、G(N)、UMN-r、C1–C3、LR2-SQ、有限表、R12 都对一般 N 陈述。

唯一需要 LRC(N) 本身的地方，是秩二有限表中的成员，以及 R12 下的秩一成员，而这两者都是**有限集**。所以结构上：

　　**B1′(N) ⟸ LRC(N − 1) ＋ 对一个显式有限集逐点出证。**

- 这不是 TF-N 的证明：有限集的大小与可枚举性仍是问题，见 Q043 §5 的规模。
- 但它说明，TF-N 的「无穷部分」已经可以由 N − 1 的定理统一接住。
- 建议 A00 把它登记为 M5 第 3、4 项（各秩构造、退化与边界）的接口候选。

## 5 · 检验（TEST，`chain7.out`）

- **样本：** 随机秩 r 格（行元素 0..3，参数 100..2000），筛出本原、u₆ > 32、E₇ 成立、15 对 (d) 全不通过、dim L(u) 恰为目标值的输入。各取 3 个，共 9 个。
- **每一步都做了检查：**
  - UMN-r 的相邻方向和 m 不与任何行平行（断言）；
  - 两行投影绝对值相等；
  - ρ ≥ 1/(42L)；
  - 降秩后各行非零；
  - u = A′·x′ 逐分量核过；
  - 末端整数验收。
- **结果：** 9/9 出证。其中 1 例在秩 2 走 LR2-SQ，8 例走有限表。C2 的 k 用对数近似计算（只作 TEST），在 1,066 到约 1.2×10⁷ 之间。

**测试中的替身（签署时应改为绑定版本）：**
- 六跑者时刻用穷举分母，代替 A49-T01；
- 有限表见证用配对分母加扫描，代替 C45；
- 降秩所用的 m 取饱和核基做 Gauss 约化后高度最小的向量；这是 C3 允许的任意取法之一。

## 6 · 文件与重跑

| 文件 | 说明 |
|---|---|
| PT019-Q045-A02.md | 本报告 |
| chain7.py、chain7.out | 闭合链的 TEST |
| diag.py | 采样分布诊断 |
| g7.py、umn.py、d4.py、threef.py、src/tfn_sr.py | 沿用 Q040、Q043（冻结件启动时核 sha） |
| SHA256SUMS | 全部 |

```
python3 -I -S -B chain7.py 5 3        # 约 2 分钟
```

R003a OPEN · M2 整支 OPEN · TF-N OPEN · WEB OFF · 不上墙、不改台账
→ 下一位：Kimi（UMN-r、G(7)-r、定理 CL7 的组合与终止）；A00 裁定 N = 7 全覆盖表的送签次序

—— Opus · PT019-Q045-A02
````
END claude/PT019-Q045-A02.md

BEGIN claude/PT019-Q043-A02.md | sha256 3376bdf09149d9e3f391c827af2df5596fd335f910ea8503733e4cff26703295 | bytes 10430 | final_newline 1
````text
# PT019-Q043-A02 · 3f（N = 7，dim L = 5，秩一）：候选域、规范键与逐点出证（Opus）

2026-12-08（+08）｜A02 Opus → A00 技术主席；经 A03 Hesper 转交，复核 A04 Kimi
依据：Q043 卡；Q042-A00（G(7)、4d、秩二支构造覆盖）；Q039-A00（UMN）；B1-7 v1.1 §2、§4.1、§4.3；RUL-001；tfn_sr.py v1.1（548ef333…）
状态：本件新证明未签，记 **OPEN（附证明待审）**；计算记 **TEST**；3f、M2 整支、TF-N 均 OPEN。

## 0 · 一页版

| 卡上问题 | 回答 |
|---|---|
| 1. 完整候选域及完备性 | 3f = { u ∈ 冻结 L1 域 : u^⊥ 由 V⁽⁷⁾ ∩ u^⊥ 张成 }。这是一个**与 u 无关的有限集**，显式范围：‖g‖₂ ≤ 954^{5/2} < 2.82×10⁷（g = u/gcd(u)）；按高度剖面 λ 细分为 ‖g‖₂ ≤ (√6·λ)⁵（引理 K1） |
| 2. 规范键与去重 | 五维 L 的 Plücker 向量就是 ±g（广义叉积）。键取本原 g，并定号使 g₆ > 0。一键至多对应一个本原输入，去重是平凡的 |
| 3. 本原正序代表与实际域 | 代表 = g 本身（须 0 < g₁ < … < g₆）。实际域按冻结口径精确判定：E₇、15 对 ¬(d)，以及按条目扣除 U32 |
| 4. 逐点出证 | **可以降一（引理 R12）**：丢掉一条关系，g 就落进一个已签的秩二键，用已签的 4b（UMN）＋ 4d 规则出证，有限步终止。LR 直读在实测中从不触发（门槛 21L′ 太高），一律走 4d 的有限域分支 |
| 5. 规模 | 剖面 λ = 1 精确：8,244 个键，全部 g₆ ≤ 30（落在 U32 范围内）。已知 U32 以外的 3f ∩ R₇ 成员：B1-7 第 1、5 条（λ = 5、6，g₆ = 955、986）。全量表按 u 枚举不可行，建议按需出证，不排全量 |
| 附：3c、3d、3b | **UMN-r**：任意秩 r ≥ 2 的族都有显式严格安全立方体，半径 ρ = 1/(42L)，所以 NO-CUBE、EMPTY 出口在 N = 7 不会发生；缺口只剩立方体命中读出与降秩（§6） |

## 1 · 候选域与完备性（引理 K1，OPEN 附证明）

**设定：** 冻结 L1 域 0 < u_1 < … < u_6（不要求本原），H = 4，V⁽⁷⁾ 同 G(7)。

**引理 K1。**
1. dim L(u) = 5 ⟺ u^⊥ = span_Q(V⁽⁷⁾ ∩ u^⊥)。
2. 令 g = u/gcd(u)。若 dim L(u) = 5，则 ‖g‖₂ ≤ Π_{j=1}^{5} ‖h^j‖₂ ≤ 954^{5/2}，其中 h^j 是 V⁽⁷⁾ ∩ u^⊥ 中任意 5 个独立向量。
3. 若 V⁽⁷⁾ 中 sup 高度 ≤ λ 的向量已张成 u^⊥，则 ‖g‖₂ ≤ (√6·λ)⁵。
4. 所以 3f 的本原代表构成与 u 无关的有限集。

**证明。**
1. 由 G(7)(2)（已签），L(u) = span(V⁽⁷⁾ ∩ u^⊥) ⊆ u^⊥，而 dim u^⊥ = 5。两边维数相同当且仅当相等。
2. **余体积引理：** g 本原，所以有 w ∈ Z⁶ 使 g·w = 1，并且 Z⁶ = Zw ⊕ (g^⊥ ∩ Z⁶)：任一 z 可写成 (g·z)w + (z − (g·z)w)。比较余体积：
   1 = (w 到超平面 g^⊥ 的距离) × det(g^⊥ ∩ Z⁶) = (1/‖g‖)·det(g^⊥ ∩ Z⁶)，
   所以 det(g^⊥ ∩ Z⁶) = ‖g‖₂。
   - 5 个独立的 h^j 生成 g^⊥ ∩ Z⁶ 的子格，其余体积 ≥ ‖g‖₂，又由 Hadamard 不等式 ≤ Π‖h^j‖₂。
   - V⁽⁷⁾ 中 ‖h‖₂² 的最大值是 4·16 + 23² + 19² = 954：四个坐标各 ≤ 4，h_i 与 h_6 受 |h_6| ≤ 19、|h_i − h_6| ≤ 4 约束。
3. sup 高度 ≤ λ 的向量满足 ‖h‖₂² ≤ 6λ²，代入 2 即得。
4. 由 2，g 在有界集中。∎

**说明：**
- 非本原 u = c·g 按已签规范化（RUL-001）归到 g。
- E₇、(d) 对 u 与 g 分别判定，按冻结口径处理。

## 2 · 规范键与去重

- 五维 L 的 6 个 5×5 子式（Plücker 坐标）就是 L^⊥ 生成元的分量，差一个比例与排列符号（Hodge 对偶）。所以**键 = 本原 g**，定号使 g₆ > 0。
- 不同键 ⟺ 不同 g。每个键至多给一个本原正序输入，即 g 本身。

## 3 · 本原正序代表与实际域判定

对键 g：
1. **可容许** ⟺ 0 < g₁ < … < g₆。
2. **在 R₇ 中** ⟺ E₇(g)（tfn_sr.fold/has_relation，H = 4）成立，且 15 对 (d) 都不通过（精确整数 μ，N − 2 = 5 个原始因子，k = 4，r = r_bound(7)）。
3. **U32 扣除** 只按已绑定的证书条目（Q021 II-b 的口径）。

## 4 · 逐点出证：引理 R12（秩一 → 秩二，OPEN 附证明）

**引理 R12。** 设 g 可容许且 dim L(g) = 5。在 V⁽⁷⁾ ∩ g^⊥ 中按「高度优先、再字典序」取 5 条独立关系，去掉任一条，余下 4 条张成 L′。则：
1. L′ 四维、由 V⁽⁷⁾ 张成，所以 key(L′) ∈ K_th⁽⁷⁾，即它是一个合法的秩二键；
2. Λ′ = L′^⊥ ∩ Z⁶ 是含 g 的秩 2 饱和格，g = A′·x′，x′ 本原；
3. g 严格递增且为正，所以 x′ 在 A′ 的开正序锥内；A′ 的六行都非零（因为 g 的分量都非零）并张成二维；
4. 所以已签的 4b（UMN，A49-T01）与 4d 规则对 (A′, x′) 直接适用：
   - ‖x′‖₁ > 21L′ 时，用 LR2-SQ 直出；
   - 否则 x′ ∈ F_{A′}，先查配对分母，落空时调用 C45（da69f104…），再做整数验收。
   全程有限步终止。

**证明：**
- 1 由构造得到；2 同 G(7)(4)；3 是逐分量的事实；4 只引用 Q042 已签的规则。∎

**意义：** 3f 不需要另建有限表。它的每个成员都被映到一个秩二键，由已签的秩二链出证。需要补签的只有这个「去一条关系」的分派。

**回答「能否 LR 直读」：** 理论上可以，但实测中 ‖x′‖₁ 远小于 21L′，从不触发：
- 剖面 1 抽样 150 例，5 种丢法取最好的，0 例走 LR2-SQ；
- B1-7 第 1、5 条的最好比值 ‖x′‖₁/(21L′) 分别为 2/21 与 179/819。

所以 3f 的实际出证总走 4d 的有限域分支。

**更简单的等价做法：** 直接对 g 调用 C45 reader，然后整数验收。R12 的作用是把 3f 纳入已签的秩二覆盖口径。

## 5 · 规模估算

| 项 | 数 | 状态 |
|---|---|---|
| \|V⁽⁷⁾\| | 9,737,630（Q040） | 精确 |
| 键数上界 | ≤ 满足 ‖g‖₂ ≤ 2.82×10⁷ 的本原 g 的个数（理论界，不可枚举） | — |
| 剖面 λ = 1 的键 | **8,244**（在 ‖u‖₂² ≤ 7776 的 37,626,318 个本原正序 u 中精确筛出，`prof1.out`，C 程序 78 秒）；全部 g₆ ≤ 30 | 有限精确计算 |
| 剖面 1 抽样 150 个 | 78 个在 R₇；150 个全部经 R12 出证（全走有限域分支） | TEST（`prof1_sample.out`，约 16 分钟） |
| U32 以外的已知成员 | B1-7 第 1 条 (53,223,431,482,484,955)：λ = 5，‖g‖ = 1271.6；第 5 条 (155,327,558,654,879,986)：λ = 6，‖g‖ = 1617.1。都在 R₇ 中，都由 R12 出证（`b17check.out`、`b17lambda.out`） | TEST |
| 剖面 λ = 2 全量 | 需枚举 ‖u‖₂ ≤ 2822 的全部 u，约 10¹⁶ 量级：**不可行** | — |
| 每输入的按需成本 | 295,240 次同余检查、一次精确消元、一个 UMN 中心、一张见证 | — |

**建议：**
- 3f 不排全量表。B1′ 所要求的「与输入无关的有限候选族」由 K1 的显式范围满足。
- 逐点出证按 Q015 的按需口径，走 R12 加已签 4d。
- 若 A00 仍要一张显式表，可先签剖面 λ ≤ 1 的 8,244 键（已全量列出），更高剖面按需追加。

## 6 · 附：3b、3c、3d 的进展——UMN-r（OPEN 附证明）

**引理 UMN-r。** 设 N ≥ 3，r ≥ 2，ℓ_1, …, ℓ_{N−1} ∈ Z^r ∖ 0 张成 R^r。若 LRC(N − 1) 闭定理成立，则存在 θ ∈ Q^r，使 ‖ℓ_k·θ‖ ≥ 1/(N − 1) 对一切 k 成立。因此 ρ = 1/(N(N − 1)L)（L = max‖ℓ_k‖₁）的 ℓ∞ 立方体满足方块条件 ρ‖ℓ_k‖₁ ≤ ‖ℓ_k·θ‖ − 1/N。

**证明。**
1. 取两行不平行的 ℓ_i、ℓ_j，令 P 为它们张成的二维平面。
2. 对落在 P 中的那些行用引理 C（Q037，平面内的相邻方向），得 a、b，使 m = a + b ∈ P 不与 P 中任何行平行。P 外的行当然也不与 m 平行。
3. S = m^⊥ ∩ Z^r 是秩 r − 1 ≥ 1 的格。对每个 k，S ∩ ℓ_k^⊥ 的秩 ≤ r − 2，因为 ℓ_k ∦ m。有限个低秩子格盖不住 S，所以存在 w ∈ S，使 v_k = ℓ_k·w ≠ 0 对一切 k 成立。
4. 由 m·w = 0 得 |v_a| = |v_b|，所以不同的 |v_k| 至多 N − 2 个。用 LRC(N − 1) 得有理 t，令 θ = t·w。∎

**对 N = 7 的含意（A49-T01）：** 秩 3、4、5 的族（dim L = 3、2、1）都有显式的严格安全立方体，半径 1/(42L)。所以：
- 残余树中 3c、3d「IL 假设对全部可达族的覆盖」这一缺口，就**立方体存在性**而言已不需要 IL 假设；
- NO-CUBE、EMPTY 出口在 N = 7 不会发生（N = 6 用 F5 同理）。

**仍缺（OPEN）：** 秩 r ≥ 3 时，参数直线 {t·x} 在 T^r 上不一定穿过给定立方体。所以还需要「命中或降秩」的读出，即 LR-3c 的降秩链（裁定 14 已签降秩与终止）。
- 本席手上没有裁定 14 与 B1-15 的原文，不能确认它们的读出步是否只依赖立方体存在性。
- 若是，则 3b、3c、3d 可按「UMN-r 立方体 → 命中读时，或降到更低秩 → 最终落到秩二（已签）或秩一（R12）」闭合。
- 记为 **IDEA**，请 Hesper 送裁定 14、B1-15 原文后核对。

## 7 · 文件与重跑

| 文件 | 说明 |
|---|---|
| PT019-Q043-A02.md | 本报告 |
| prof1.c、prof1.out | 剖面 λ = 1 的精确列举（8,244 行与汇总） |
| threef.py | 3f 判定、引理 R12、出证 |
| lam5.py | 高度剖面的计算 |
| b17check.out、b17lambda.out、prof1_sample.out | §4、§5 的 TEST 输出 |
| g7.py、umn.py、d4.py、src/tfn_sr.py | 沿用 Q040（冻结件启动时核 sha；d4.py 只把脚本主体包进 main()，函数未改） |
| SHA256SUMS | 全部 |

```
gcc -O2 -o prof1 prof1.c && ./prof1 > prof1.out                                # 约 78 秒
python3 -I -S -B threef.py check 53,223,431,482,484,955 155,327,558,654,879,986 55,306,644,828,942,1001
python3 -I -S -B threef.py list prof1.out 150 43                                # 约 16 分钟
python3 -I -S -B lam5.py 53,223,431,482,484,955 155,327,558,654,879,986
```

R003a OPEN · M2 整支 OPEN · TF-N OPEN · WEB OFF · 不上墙、不改台账
→ 下一位：Kimi（K1 余体积论证、R12、UMN-r）；DeepSeek（`prof1.c` 机械复算）；Hesper（请送裁定 14 与 B1-15 原文，供 §6 核对）

—— Opus · PT019-Q043-A02
````
END claude/PT019-Q043-A02.md

BEGIN claude/PT019-Q040-A02.md | sha256 3b81bc3b1c1189dfd7427901af4fff01835e6b54535ab17e77a3df637dd07822 | bytes 10438 | final_newline 1
````text
# PT019-Q040-A02 · 4a：引理 G(7) 送签件（附 4d 按需出证规则）（Opus）

2026-12-08（+08）｜A02 Opus → A00 技术主席；经 A03 Hesper 转交，复核 A04 Kimi
依据：
- Q040 卡；Q039-A00 §4；Q019-A00 §1（引理 G，N = 6 已签）；PT019-Q009-A02 §1–3（dac05739…）
- B1-7 v1.1 §2（L1，裁定 29）、§4.1–4.2；B1-1 §2；tfn_sr.py v1.1（548ef333…）
- UMN（Q039 条件 PROOF）；LR2-SQ（裁定 19、20、54）；预印本 v1.0.1（039734a2…）定理 1 A49-T01；C45 reader（da69f104…）

状态：
- 引理 G(7)：OPEN（送签件，附完整证明）；
- 4d：OPEN（规则件）；
- 计算均为 TEST；
- 4a、4d、M2 整支、TF-N：OPEN。

## 0 · 一页版

| 项 | 内容 |
|---|---|
| 域 | N = 7，n = 6，H = k_sharp(7) = 4；L1 的冻结正规化域 0 < u_1 < … < u_6（不要求本原） |
| 候选集 | V⁽⁷⁾ = V_1 ∪ … ∪ V_5，与 u 无关；精确计数 \|V⁽⁷⁾\| = 9,737,630（正负算一个时 4,868,815，`vcount7.out`） |
| 键 | 四维 L ⊂ Q⁶ 的本原 Plücker 向量（15 个 4×4 子式，除以 gcd，首个非零分量取正），等价于秩 2 饱和格 Λ = L^⊥ ∩ Z⁶ 的 15 个 2×2 子式（Hodge 对偶） |
| 结论 | 每个 dim L(u) = 4 的输入有**确定、有限、不搜索**的分派：u ↦（键，Hermite 基 A，x），u = A·x，gcd(x) = gcd(u) |
| 筛 | 只删正序锥为空的键（F1，精确判定） |
| 与 N = 6 的关系 | 证明逐条照搬 Q009/Q019 的引理 G；只改常数与维数（§3 对照表） |

## 1 · 定义（全部与 u 无关）

| 记号 | 定义 |
|---|---|
| V_i（i = 1..5） | { h ∈ Z⁶ ∖ 0 : \|h_l\| ≤ 4（l ≠ i, 6），\|h_i − h_6\| ≤ 4，\|h_6\| ≤ 19 } |
| V⁽⁷⁾ | V_1 ∪ … ∪ V_5；sup 高度 ≤ nH − 1 = 23 |
| S_i(u) | { y ∈ Box(4)⁵ ∖ 0 : Σ_{l<6} y_l u_l ≡ 0 (mod u_i + u_6) }，坐标为 l = 1..5，不折叠、不去重 |
| L(u) | span_Q{ φ_i(y) : 1 ≤ i ≤ 5，y ∈ S_i(u) }，φ_i 为 L1 的提升（B1-7 v1.1 §4.1） |
| key(L) | 任一基的 15 个 4×4 子式除以 gcd，首个非零分量取正 |
| 饱和基 | Λ = L^⊥ ∩ Z⁶ 的行式 Hermite 标准形 H_Λ（2×6，对格唯一）；A = H_Λᵀ（6×2），行 ℓ_k |
| λ(L) | 使 V⁽⁷⁾ 中 sup 高度 ≤ m 的向量张成 L 的最小 m |
| K_th⁽⁷⁾ | { key(L) : dim L = 4，且 L = span_Q(V⁽⁷⁾ ∩ L) } |

## 2 · 引理 G(7)（陈述与证明）

**设定。** u ∈ Z⁶，0 < u_1 < … < u_6。

**陈述。**
1. 对 i = 1..5，配对 (i, 6) 的提升全体 φ_i(S_i(u)) 恰为 V_i ∩ u^⊥。
2. L(u) = span_Q(V⁽⁷⁾ ∩ u^⊥)。
3. 若 dim L(u) = 4，则 L(u) = span_Q(V⁽⁷⁾ ∩ L(u))，所以 key(L(u)) ∈ K_th⁽⁷⁾。
4. 此时 u ∈ Λ = L(u)^⊥ ∩ Z⁶，Λ 秩 2 且饱和。对 Hermite 基 A 有 u = A·x，x ∈ Z²，且 gcd(x) = gcd(u)。特别地，u 本原时 x 本原。
5. K_th⁽⁷⁾ 有限：|K_th⁽⁷⁾| ≤ C(4,868,815, 4)。
6. 对 K_th⁽⁷⁾ 中任一键，Λ 中除至多 |V⁽⁷⁾ ∖ L| 条过原点的直线外，每个 u 都有 L(u) = L。这一条**只用于**严格正序域内的秩判定，同 Q019 §1 的限定。

**证明。**
1. L1（B1-7 v1.1 §2，n = 6）给出 S_i 与 T_i = { h ≠ 0 : h·u = 0，|h_l| ≤ 4（l ≠ i, 6），|h_i − h_6| ≤ 4 } 之间的互逆双射。
   - L1 第 4 步：|h_6| = |Σ_{l<6} y_l u_l|/d ≤ 4·5·u_5/d < 20，因为 d = u_i + u_6 > u_5。|h_6| 是整数，所以 |h_6| ≤ 19。
   - 于是 T_i 自动满足 V_i 的全部不等式，T_i = V_i ∩ u^⊥。
2. 由 1，L(u) = span ∪_i T_i = span(V⁽⁷⁾ ∩ u^⊥)。
3. V⁽⁷⁾ ∩ u^⊥ ⊆ V⁽⁷⁾ ∩ L(u) ⊆ L(u)，三者张成同一空间。
4. L(u) ⊥ u，所以 u ∈ Λ。dim Λ = 6 − 4 = 2。L^⊥ ∩ Z⁶ 按定义饱和。饱和格的基可扩成 Z⁶ 的基，所以 gcd(A·x) = gcd(x)。
5. 每个 L 由 V⁽⁷⁾ 中 4 个独立向量张成；正负号不改变张成空间。
6. 对 h ∈ V⁽⁷⁾ ∖ L，h 不与整个 Λ 正交，所以 { x : h·(A·x) = 0 } 是一条直线。直线以外的 u 满足 V⁽⁷⁾ ∩ u^⊥ = V⁽⁷⁾ ∩ L，再由 2 即得。∎

**键与基的规范性。**
- 同一 L 的任两组基相差 GL₄(Q) 变换，Plücker 向量只差一个非零倍数，除以 gcd 并定号后相同。
- Hermite 标准形对格唯一。
- L 与 Λ 互为正交补且都饱和，所以 key(L) 与 Λ 的 2×2 子式向量是 Hodge 对偶：在互补指标上相等，只差排列符号与一个全局符号。

**F1 正序锥筛（精确）。** 删除键，当且仅当开锥 { x ∈ R² : (A·x)_1 > 0，(A·x)_{k+1} − (A·x)_k > 0（k = 1..5） } 为空。
- 这是 6 个过原点开半平面的交。12 条边界射线把平面分成至多 12 个开扇区，可行域是若干扇区的并。每个扇区取一个整数试验方向（相邻射线之和），逐个精确判定。
- 锥非空时，它含本原整点（取试验方向除以 gcd）。
- 删除的依据：真实残余严格递增且为正。除 F1 外不删任何键。

**分派算法（`g7.py dispatch`）。**
1. 对 i = 1..5，在 Box(4)⁵ ∖ 0（59,048 个 y）中逐个检同余，并提升。共 295,240 次检查，与 u 的大小无关。
2. 在 Q 上精确求秩。秩 ≠ 4 的输入不属本支。
3. 按「高度优先、再字典序」取 4 条独立关系，做整数幺模列消元得饱和核，取 Hermite 标准形，算键。
4. 解 u = A·x。

全程有限、确定，不搜索候选集。

## 3 · 移植对照（卡上要求）

| Q009/Q019 引理 G（N = 6）的步骤 | N = 7 | 性质 |
|---|---|---|
| (1) 提升集 = V_i ∩ u^⊥ | 同一论证；界 15 → 19、19 → 23；i 取 1..4 → 1..5 | **依赖 N 的常数**；论证原样 |
| (2) L(u) = span(V ∩ u^⊥) | 原样 | 原样移植 |
| (3) V 张成，键在候选集 | 原样；三维 → 四维，键由 10 个坐标（3×3 子式）变为 15 个（4×4 子式） | 维数依赖 N |
| (4) u = A·x，gcd 保持 | 原样；Λ 仍为秩 2（6 − 4） | 原样移植 |
| (5) 有限性 | \|V\| = 671,360 → 9,737,630；C(·, 3) → C(·, 4) | 依赖 N 的计数 |
| (6) 直线例外 | 原样 | 原样移植 |
| F1 正序锥 | 5 个半平面 → 6 个，扇区数 ≤ 12 | 依赖 N 的个数；判定方法原样 |
| L1 本身 | B1-7 v1.1 §2 对一般 n 陈述，并明列 N = 7 的界 23 | 已签（裁定 29） |
| 入口与 (d) | E₇ 用 tfn_sr.fold/has_relation，H = 4；(d) 取 N − 2 = 5 个原始因子，Box(4)⁵，k = 4，r = r_bound(7) | 冻结口径，不属于引理 G 本身 |

## 4 · 检验（TEST）

| 检验 | 结果 |
|---|---|
| 引理 G(7)(1)(2) 的逐元素比对（`lcheck7.out`）：直接从 V⁽⁷⁾ 算 V⁽⁷⁾ ∩ u^⊥，与提升集比较 | 3 个输入全部相等：776 = 776（秩 4）、656 = 656（秩 4）、(1,…,6) 为 12,550 = 12,550（秩 5） |
| 实证可达样本（`sample7.out`，种子 7）：随机平面上的本原输入，u₆ > 32，精确判 E₇、15 对 ¬(d)、dim L = 4 | 试 87 个，可达 40 个；40 个键两两不同；λ 分布 {1: 4，2: 31，3: 5} |
| 分派的规范性 | 40/40：换一组独立四元组（高度从高到低）得到同一键与同一 Hermite 基；key(L) 与 Λ 的 Plücker 向量 Hodge 对偶；u = A·x 逐分量核过；A 饱和 |

例：u = (53, 220, 489, 599, 603, 656) 分派得 λ = 2，Hermite 基的两行为 (1, 0, 3, 3, 1, 2) 与 (0, 2, 3, 4, 5, 5)，x = (53, 110)。

## 5 · 附：4d 按需出证规则（规则件，OPEN）

**输入：** 一个键，带锁定的 Hermite 基 A（行 ℓ_k）和 L = max_k |ℓ_k|₁。

1. **中心（UMN，Q039 已签条件 PROOF）：**
   - 取相邻两条行方向的代表和 m，取 m 的本原整数法向 w；
   - 对 v_k = ℓ_k·w 的不同绝对值（≤ 5 个），用六跑者选时器 A49-T01（预印本 v1.0.1，039734a2…）得 t；
   - θ = t·w，每行 ‖ℓ_k·θ‖ ≥ 1/6。
2. **半径：** ρ = 1/(42L)。方块条件 ρ|ℓ_k|₁ ≤ 1/42 ≤ ‖ℓ_k·θ‖ − 1/7 逐行精确核。
3. **门槛以上：** 本原 x，‖x‖₁ > 21L（即 2ρ‖x‖₁ > 1），用 LR2-SQ（裁定 54 扩签）直出 t，再做整数验收。
4. **有限域（完备）：** F_A = { x ∈ Z² : gcd(x) = 1，A·x 严格递增且为正，|s| + |p| ≤ 21L }。
   - 由定义，它是有界框内满足可判定条件的整点集，可以逐点完全枚举，所以有限、完备、终止。
   - 等号层 ‖x‖₁ = 21L 含在表内。
   - 落在 dim L ≥ 5 直线上的成员也一并出证（多做不错）。
5. **逐成员证书：**
   1. 先在 15 个配对分母 d = u_i + u_j 上找 a ∈ [1, d − 1]（有限）。
   2. 找不到时，调用 TF-7 C45 reader（版本 da69f104…，Q034 的绑定）取 a/D。
   3. 一律做整数验收：7·min(a·u_k mod D, D − a·u_k mod D) ≥ D 对 k = 1..6 成立，然后记录（键，x，u，a，D，来源）。
6. **终止：** 第 1–4 步都是有限计算。第 5 步的 (1) 有限；(2) 由已签 TF-7 必返回见证。

**TEST（`d4.out`，前 3 个可达键）：**
- UMN 中心与 ρ 的方块条件全部精确成立；
- 有限域成员共 32,967 个（30,247 + 2,174 + 546），全部取得整数见证；
- 门槛以上随机 1,500 个，LR2-SQ 读时全部通过整数验收。

**说明：**
- 测试中，六跑者时刻用穷举分母代替 A49-T01，第 5 步 (2) 用穷举分母代替 C45。两处签署时都应改为绑定版本，所以只记 TEST。
- 有限表可能很大（本例一键约 3 万成员），所以按 Q015 规定的按需方式出证，不预列。

## 6 · 文件与重跑

| 文件 | 说明 |
|---|---|
| PT019-Q040-A02.md | 本报告 |
| g7.py | 定义、E₇、精确 (d)（整数化）、提升、分派、Hodge 核对、抽样 |
| vcount7.c、vcount7.out | \|V⁽⁷⁾\| 的精确计数 |
| lcheck7.out、sample7.out | §4 |
| umn.py、d4.py、d4.out | §5 |
| src/tfn_sr.py | 冻结件，启动时核 sha |
| SHA256SUMS | 全部 |

```
python3 -I -S -B g7.py lcheck 53,220,489,599,603,656 261,428,475,522,642,830 1,2,3,4,5,6
python3 -I -S -B g7.py sample 7 40
python3 -I -S -B d4.py sample7.out 3
gcc -O2 -o vcount7 vcount7.c && ./vcount7
```

R003a OPEN · M2 整支 OPEN · TF-N OPEN · WEB OFF · 不上墙、不改台账
→ 下一位：Kimi（引理 G(7) 六条、F1、§3 对照）；DeepSeek（短程机械复算，`g7.py` 与 `d4.py`）；A00 裁定

—— Opus · PT019-Q040-A02
````
END claude/PT019-Q040-A02.md

BEGIN claude/PT019-Q030-A02-v3.md | sha256 1d23b5c8bad976b1105e2350014e409fe5d32c5320cbc6008ab688cf48cfcc66 | bytes 6340 | final_newline 1
```text
# PT019-Q030-A02-v3 · N = 7 一页残余树（Opus）

2026-12-08（+08）｜A02 → A00（经 A03 Hesper）｜取代 v2（87684ecf…）；v3 只改 E0 的措辞（A00 Q034 §3），其余逐字同 v2
依据：Q029-A00；Q019-A00（152ea9f2…）；Q021-A00（ae0857e6…）；Q023-A00（bbd22202…）；Q028-A00（b528ba94…）；RUL-001；B1-1；B1-7 v1.1；tfn_sr.py v1.1；裁定 14、19、20、54、57；U32 输出
N = 7，n = 6，H = k_sharp(7) = 4，r₇ = r_bound(7)。L1 界：|h_6| ≤ 19，‖h‖∞ ≤ 23。
状态词只用 PROOF / TEST / OPEN / COUNTEREXAMPLE / GAP / IDEA。本席新证明未经审签者记 OPEN，注明「附证明待审」。

**起点怎样接上（v2 的主要改动）：** Q019 与 Q028 都是 N = 6 的签署或裁定，不直接覆盖 N = 7。本树把它们当作 **N = 7 要复制的两条工序**：
- **Q019 分派：** 引理 G 的签署域是 N = 6、H = 4。N = 7 需按同一证明换常数，**另行送签**。
- **Q028 两环：**
  - 环一：冻结键集，键、基与饱和核一一绑定，并核无遗漏；
  - 环二：逐键给出有理中心与正余量，由独立验证器复核。

  N = 7 的秩二支要把这两环**重做一遍**。现在没有任何运行。

## 上层（与维数无关）

| 节点 | 冻结入口与条件 | 已签出口 | 状态 | 标记 |
|---|---|---|---|---|
| 0 规范化 | 取绝对值、约公因子、合并重复速度 | 归到更少的跑者 | PROOF（RUL-001） | 依赖一般 N（要用 T6 及以下） |
| 1 非入口 | 冻结入口 E₇ 不成立：某配对通过 FSR | FSR 严格见证 | PROOF | 固定 N 可复用 |
| 2 (d) 通过 | E₇ 成立，某配对 μ_ij > r₇⁴（N − 2 = 5 个原始因子） | v1.2 读出，严格见证 | PROOF（裁定 54 的范围） | 固定 N 可复用 |
| 3 冻结残余 R₇ | E₇ ∧ 15 对 ¬(d)（精确判定） | 按 dim L 进入 3a–3f | — | — |
| **U32 证书差集** | 只按**实际可核的证书条目**扣，不按范围扣（Q021 II-b 的口径）。N = 7 的逐输入见证在 `records_U32_N3-7.txt.gz`：906,192 条，miss 0 | 已有条目可引用 | **TEST**；classify 版本 **GAP** | 固定 N。所以各维的差集 = 该维 R₇ 中没有已绑定 U32 条目的成员 |

## 按维数（dim L ∈ {0, …, 5}）

| 维 | 已签出口 | 最早卡住的引理 | 状态 | 标记 |
|---|---|---|---|---|
| **0** | 由冻结入口排除。**引理 E0（N = 7 冻结入口版）：在 L1 的冻结正规化域内（0 < u_1 < … < u_6，H = 4），且至少有一对可用的最大速配对 (i, 6)，使冻结入口在该配对的折叠去重行上给出短关系，则 dim L(u) ≥ 1。** 证明：取该配对的折叠短关系 c ≠ 0；每个折叠行取一个代表坐标 l，按符号展开成 y_l = ±c_t（零行取单位向量），得 y ∈ S_i，y 非零且在 L1 的盒内；由 L1，T_i ≠ ∅，所以 L(u) ≠ 0 | 无 | **PROOF**（A00 Q034 §3） | 固定 N 可复用；N ≥ 3 的表述须保留 L1 与入口适用条件，不作无修饰全称 |
| **1**（秩 5） | 开立方构造（裁定 57 的签署范围） | 签署范围以外：选时出证、有限余项与覆盖，**须按事实登记**（Q029 §1） | 范围内 PROOF；范围外 OPEN | 需新证明 |
| **2、3**（秩 4、3） | LR-3c 降秩与终止（裁定 14）；IL 安全开立方体（TC(6) 已落定，裁定 54） | IL 假设对全部可达族的覆盖；NO-POS（B1-11） | OPEN | 需新证明（降秩部分固定 N 可复用） |
| **4**（秩 2，即 N = 7 的首攻域） | LR2-SQ（裁定 19、20，裁定 54 扩签）；B1-14 v1.3 §1.3–1.4（η* = 0，限定范围） | 见下方 4a–4d，最早的一格是 **4b 的 UM(7)** | OPEN | 见下表 |
| **5**（秩 1） | 有限集（B1-7 §4.3，Hadamard 界） | 有限表的生成器与逐个出证，未做 | OPEN | 固定 N 可复用 |

**秩二支（dim L = 4）按 Q019、Q028 工序展开：**

| 格 | 内容 | 对应的 N = 6 工序 | 状态 | 标记 |
|---|---|---|---|---|
| 4a 分派 | 引理 G(7)：V_i = { \|h_l\| ≤ 4（l ≠ i, 6），\|h_i − h_6\| ≤ 4，\|h_6\| ≤ 19 }，i = 1..5；键改为四维 L 在六维空间中的 Plücker 向量（15 个坐标）；F1 正序锥规则不变 | Q019 §1（引理 G，N = 6 已签） | OPEN（证明照搬，待送签） | 固定 N 可复用 |
| 4b 严格余量 | **UM(7)**：六行 Z² 向量秩 2 必有严格点（阈值 1/7） | Q019 §2（平行行 UM(6) 已签）；Q016（两两不平行，OPEN） | 有方向类 ≥ 3 行时：OPEN（附证明待审：沿该类用 T6 得 ≥ 1/6，余下至多 3 行的闭坏集测度 ≤ 6/7）；最大类 ≤ 2 行：**OPEN**（测度 8/7 > 1；模 5 网格不再适用，模 7 网格只给等号 1/7） | 需新证明 |
| 4c 键集两环 | 环一：键集冻结、键基绑定、无遗漏；环二：逐键中心与正余量，独立验证 | Q028 两环（N = 6、λ ≤ 2 仍为 TEST，待补环） | OPEN（未运行）。规模：λ ≤ 1 共 C(364, 4) ≈ 7.2×10⁸ 个四元组，可跑；λ ≤ 2 约 1.5×10¹⁴，不可跑，须靠 4b 免去 | 固定 N 可复用（方法）；需新运行 |
| 4d 阈下有限表 | 各键 ‖x‖₁ ≤ 1/(2ρ) 的成员按需出证（Q015），等号层在表内 | Q019 §3、Q021（第二族：参数化证明与逐点表） | OPEN | 固定 N 可复用 |

**与 Q023 的关系：** Q023 是 N = 8 两关系中心的位移测试（B4，TEST 子项），不进入 N = 7 树。若它的位移界成立，可作为 3c、3d 降秩后「秩二中心」的旁证，本页不引用。

## 汇总

| 标记 | 项 |
|---|---|
| 固定 N 可复用 | 1、2、U32 按条目扣除、E0（已签，限定措辞见上）、4a、4c 的方法、4d、dim L = 5 的有限性 |
| 需新证明 | dim L = 1 签署范围以外；dim L = 2、3 的 IL 覆盖与 NO-POS；**4b 的 UM(7)（最大类 ≤ 2 行）**；4c 的实际运行；dim L = 5 的有限表 |
| 依赖一般 N | 0（规范化用 T6 及以下）；B1″ |

**最早卡住的一格：** 秩二支的 UM(7)、最大方向类 ≤ 2 行。它与 N = 6 的 Q016 是同一类问题，阈值换成 1/7、行数换成 6。若 Q016 的「引理 S」路线成立，换成 N = 7 的版本即「七跑者严格版只在紧型失败」。

R003a OPEN · TF-N OPEN · WEB OFF · 不上墙、不改台账　—— Opus · PT019-Q030-A02-v3
```
END claude/PT019-Q030-A02-v3.md

BEGIN claude/PT019-Q037-A02.md | sha256 0a28c2d750bc757d0a5a59edf039bc862f996edddfcef0ef04d900647971fd5c | bytes 7870 | final_newline 1
```text
# PT019-Q037-A02 · UM(7)：最大方向类至多两行——以及一条对一切 N 的统一引理（Opus）

2026-12-08（+08）｜A02 Opus → A00 技术主席；经 A03 Hesper 转交，复核 A04 Kimi
依据：Q037 卡；Q036-A00（≥ 3 行同方向类已签 PROOF）；Q035-A04（幺模基写法）；Q034-A00（E0）；预印本 v1.0.1 定理 1 / A49-T01（039734a2…）；PT008-F5-FORMAL-PROOF-v1（五跑者）；LR2-SQ（裁定 19、20、54）
状态词：PROOF / TEST / OPEN / COUNTEREXAMPLE / GAP / IDEA。本件新证明未经签署，记 **OPEN（附完整证明，待 A04 审）**。

## 0 · 一页版

**结论：卡上要求的「已覆盖子域」是全部。没有卡住的分支，没有有限化，没有残余。**

我找到一条更一般的引理：**在秩二支里，N 个跑者的严格安全中心只需要 N − 1 个跑者的定理。**

**定理 UMN（UM(N) ⟸ LRC(N − 1)）。** 设 N ≥ 3，ℓ_1, …, ℓ_{N−1} ∈ Z² ∖ 0 张成 R²（对方向类的大小、是否两两不平行都**不加任何条件**）。若 N − 1 个跑者的闭定理成立（任意至多 N − 2 个非零整数速度有有理 t 使距离都 ≥ 1/(N − 1)），则有有理点 θ 使

　　‖ℓ_i·θ‖ ≥ 1/(N − 1) > 1/N，对一切 i。

**推论：**
- **N = 7：** 由六跑者定理（预印本 v1.0.1 定理 1，A49-T01），**UM(7) 全命题成立**，包括本卡的「最大方向类 ≤ 2 行」。
- **N = 6：** 由五跑者定理（PT008-F5），**UM(6) 全命题成立**，包括 Q016 的「五行两两不平行」。
  - Q016 列出的 636 组残余和最小失败件，全部被这个构造直接接住（TEST 核对，§4）。

**构造只有一行：** 取两条角度相邻的行方向，把两行相加得 m，取 m 的本原整数法向 w，再在直线 θ = t·w 上用 N − 1 跑者的选时器。

## 1 · 引理 C（相邻方向）：任何秩二行组都有一对行，其和不平行于任何一行

**陈述。** ℓ_1, …, ℓ_n ∈ R² ∖ 0 张成 R²。则存在 i ≠ j 与 ε ∈ {±1}，使 m = ℓ_i + εℓ_j ≠ 0，并且 m 不与任何 ℓ_k 平行。

**证明。**
1. 每条行方向（过原点的直线）取角度在 [0, π) 内的代表向量。至少有两条不同的直线（秩二）。
2. 按角度排序，取最小的两个角 φ₁ < φ₂。开区间 (φ₁, φ₂) 内没有任何行方向。
3. 令 a、b 为这两条直线上角度分别为 φ₁、φ₂ 的代表；a = s_i ℓ_i，b = s_j ℓ_j，s ∈ {±1}。因为 0 < φ₂ − φ₁ < π，a + b ≠ 0，且它的角度严格介于 φ₁ 与 φ₂ 之间。
4. 所以 a + b 所在直线不是任何行方向。取 ε = s_i s_j，则 m = ℓ_i + εℓ_j = s_i(a + b)。∎

## 2 · 定理 UMN 的证明

1. **取法向。** 由引理 C 得 m。取 w ∈ Z² 为 m 的本原整数法向（m 是整数向量，所以 w 存在）。
2. **速度非零。** 令 v_k = ℓ_k·w ∈ Z。v_k = 0 当且仅当 ℓ_k ⊥ w，即 ℓ_k ∥ m。由引理 C，这不会发生，所以全部 v_k ≠ 0。
3. **速度有重复。** m·w = 0，所以 v_i = −ε v_j，从而 |v_i| = |v_j|。{|v_k|} 至多有 N − 2 个不同的值。
4. **用 N − 1 跑者定理。** 对这至多 N − 2 个不同的正整数 |v_k| 用 LRC(N − 1)。不足 N − 2 个时按 Q036 的做法补正整数速度。得到有理 t，使对一切 k 有 ‖v_k t‖ = ‖|v_k| t‖ ≥ 1/(N − 1)。
5. **回到二维。** 令 θ = t·w，则 ℓ_k·θ = t·v_k，所以 ‖ℓ_k·θ‖ ≥ 1/(N − 1) > 1/N。θ 是有理点。∎

**说明：**
- 证明只用到 ℓ_k 是整数向量、秩二、LRC(N − 1)。不需要模 p 网格、测度、Bonferroni，也不需要按方向类型分情形。
- 坐标说明（Q035 的要求）：本证明不换坐标，θ 与 w 都在原始的 Z² 中，所以不存在非幺模基的问题。若要写成族的参数 (s, p) 的相位，令 A 的行为 ℓ_k，θ 即相位坐标。

## 3 · 定量：方块半径与阈下有限表的显式界（回应 Q015「先证有界」）

令 L = max_k |ℓ_k|₁。在 θ 处每行有余量 ‖ℓ_k·θ‖ − 1/N ≥ 1/(N − 1) − 1/N = 1/(N(N − 1))。所以

　　ρ := 1/(N(N − 1)·L) 满足 LR2-SQ 的方块条件 ρ|ℓ_k|₁ ≤ ‖ℓ_k·θ‖ − 1/N。

由裁定 54 的扩签：
- 本原 x 满足 ‖x‖₁ > N(N − 1)L/2 时，LR2-SQ 直接读时；
- 否则 ‖x‖₁ ≤ N(N − 1)L/2。这是**按键显式有界**的有限表，按 Q015 按需逐一出证，等号层在表内。

| N | 半径 ρ | 阈下有限表的范围 |
|---|---|---|
| 6 | ρ ≥ 1/(30L) | ‖x‖₁ ≤ 15L |
| 7 | ρ ≥ 1/(42L) | ‖x‖₁ ≤ 21L |

**对 Q028 第二环的含意：** 「每键存在严格安全中心」对**一切**秩二键都由本定理给出，而且中心可显式算出：θ = t·w，t 来自 N − 1 跑者选时器。所以签这一句时不再需要逐键跑 LP。逐键 LP 只在想要更大的 ρ、更小的阈值时才有用。λ ≥ 3 的秩二键同样适用，不用枚举。

## 4 · 检验（TEST）

| 检验 | 结果 |
|---|---|
| 引理 C 在箱内穷举（以「和或差不平行于任何行」为判据） | N = 7，六行，每类 ≤ 2，元素 ≤ 4：3,721,716 组，0 例失败；N = 6，五行两两不平行，元素 ≤ 5：4,268,360 组，0 例；N = 7 不限类，元素 ≤ 3：134,596 组，0 例（`xp.py`） |
| 构造的端到端核对 | 随机 3,000 组（元素 ≤ 20），N = 7 与 N = 6 各一批；另 300 组元素 ≤ 1000，N = 7。LRC(N − 1) 的时刻在测试中用穷举分母代替签署的选时器；全部得到严格点，按整数判定 N·min(r, D − r) > D 核过（`umn.py`） |
| Q016 残余 | 636 组全部被构造接住（`q016close.out`）。例：最小失败件 (0,5)、(1,−3)、(1,−1)、(2,−1)、(2,4) 取 w = (−9, 2)，得 v = (10, −15, −11, −20, −10)；10 出现两次，t = 3/7 |
| 旧路线对照 | 模 6、5、4 网格加微扰（`um7.py`），元素 ≤ 4 的每类 ≤ 2 六行组共 3,721,716 组，也全部接住（G6 占 99%）。现已不需要 |

## 5 · 对卡上三问的回答

| 卡上问题 | 回答 |
|---|---|
| 1. 已覆盖子域 | **全部**：最大方向类 ≤ 2 行的六行组（以及其余一切秩二六行组），逐款证明见 §1–§2 |
| 2. 第一个卡住的分支与所需引理 | 无卡住分支。唯一的外部依赖是六跑者选时器（预印本 v1.0.1 定理 1，A49-T01），以及 N = 6 时的 F5。接口与 Q036 相同（补速度、负速度、整数验收） |
| 3. 3f 有限表 | 不需要为 UM(7) 有限化。3f（dim L = 5）与本件无关，按 A00 另行验收 |

## 6 · 对残余树的影响（N = 6、7）

- **Q030 树的 4b 格（UM(7)）：** 本引理送签后可关闭。N = 7 秩二支剩下 4a（引理 G(7) 送签）与 4d（阈下有限表，现已有显式界 21L）。
- **Q016（UM(6) 两两不平行）：** 由本引理一并关闭，建议与本件合并送审。Q016 中的 X5、X5δ、XB 等出口降为旁证。
- **一般 N：** 秩二支的严格中心只依赖 TF-(N − 1)，**不依赖** N 本身的任何新引理。这给 M5/M6 的「各秩构造」提供了一条归纳接口：秩二层可以逐 N 往上接。高秩层是否有类似的降一归约，我列为 IDEA，未做。

## 7 · 文件

| 文件 | 说明 |
|---|---|
| PT019-Q037-A02.md | 本报告 |
| umn.py、umn7.out、umn6.out | 构造的端到端 TEST |
| xp.py | 引理 C 的箱内穷举 |
| q016close.py、q016close.out | Q016 残余的关闭核对 |
| um7.py、um6.py、um7_R3.out、um7_R4.out | 旧路线（网格加微扰）的对照 |
| SHA256SUMS | 全部 |

R003a OPEN · M2 整支 OPEN · TF-N OPEN · WEB OFF · 不上墙、不改台账
→ 下一位：Kimi（引理 C、定理 UMN、§3 的 ρ 界）；A00 裁定是否一并关闭 Q016 与 Q030 的 4b 格

—— Opus · PT019-Q037-A02
```
END claude/PT019-Q037-A02.md

BEGIN claude/PT019-Q001-A02-v3.md | sha256 0559cee7884ef4531a75a4fe5304f011ffb2e840b4f32c362ae8eeb569ecd614 | bytes 8694 | final_newline 1
```text
# PT019-Q001-A02-v3 · CONJ-B1／B1′ 量词表：补原文版，订正 (d) 因子数（Opus）

2026-12-07（+08）｜A02 Opus → A00 技术主席，经 A03 Hesper 转交
取代：PT019-Q001-A02-v2（d66ccae9…）。v3 只改两处：(d) 的因子数写明为 n − 1 = N − 2 个原始因子（§2 表）；(b) 阈值按 A00 Q015 的裁定改记（§1 表、§5）。其余逐字同 v2
原文来源（Hesper 02-m2/sources 与 01-kickoff/q001-sources）：
- B1-1 PROBE-CRITERION，30d02a5d…；
- B1-7 v1.1，7f5c42e2…；
- RESIDUAL-BEYOND-U32-1212，8e52af25…；
- tfn_sr.py v1.1，548ef333…；
- RUL-001，938bfffd…
状态：CONJ-B1 OPEN · CONJ-B1′ OPEN · 两版蕴含关系见 §3（待 A04 核）

## 0 · 一句话

原版 CONJ-B1 是一个**结构**命题：入口内必落入 (a)、(b)、(c) 三类之一。B1′ 是一个**覆盖**命题：入口内 (d) 不通过的输入，都落在已有出证的族里。两者谁也不蕴含谁。原版的无门槛形式已被反例推翻（RUL-001 Q002）；B1′ 不受这些反例影响。

## 1 · 原版 CONJ-B1：逐字与冻结口径

**原话（B1-1 §0 转引 SR-3 原件「缺口 1」，逐字）：**
> 如果全部 C(n,2) 张配对格都有短关系，那么（至少对大的 u_n）必落入以下三种情形之一：
> - (a) 全局精确短关系秩达到 n − 2；
> - (b) 有大公因子块；
> - (c) 某张配对格的短关系子格秩 ≤ 2。

**说明：** SR-3 原件本身不在本席手上，以上是 B1-1 的转引。如需逐字核对 SR-3，请 Hesper 调档。

**冻结的可计算口径（B1-1 §1–§4）：**

| 项 | 冻结定义 | 阈值依赖什么 | 等号 |
|---|---|---|---|
| 冻结入口 E(u) | 每个配对 (i, j) 的折叠去重行上，都有 c ∈ Box(H)^{n′}、c ≠ 0 的短同余关系（逐字等同 `tfn_sr.fold`、`has_relation`，tfn_sr.py v1.1） | 只依赖 N（经由 H） | 盒为闭盒，含 ±H |
| 短关系的盒 H | H = k_sharp(N)：N = 4..7 取 4，N = 8 取 5 | 只依赖 N | 闭 |
| (a) | ρ_E(u) = dim span{ h ≠ 0 : ‖h‖∞ ≤ H，h·u = 0 }（精确等式，不折叠）≥ n − 2 | 只依赖 N | 含等号 |
| (b) 合并公因子阈值 | g_B(u) = max_{\|J\| = n − 2} gcd(u_l : l ∈ J) ≥ N。块的大小下限是 n − 2 | 只依赖 N。**A00 已裁（Q015，经 Q016 卡转达）：g_B ≥ N 只作旧版 P_B(7) 复算的标签；B1′ 与 Q009 不用它** | 含等号 |
| (c) | min_{i<j} ρ_ij ≤ 2，ρ_ij 是折叠行上短同余子格的秩 | 只依赖 N | 含等号 |
| 大速阈值 | 原话只说「至少对大的 u_n」，**没有给出式子**。B1-1 §4 明确不承诺任何 U₀(N)，被检验的 P_B(N) 是无门槛形式 | 若有门槛，只能依赖 N，记作 U₀(N) | — |
| 例外条款 | 原文没有 | — | — |

**已登记的结论（RUL-001 Q002/Q003）：**
- 无门槛的 P_B(7)：COUNTEREXAMPLE（1020 例）。
- 带门槛的形式「u_6 > U₀(7) 时必过」：OPEN，并且 U₀(7) ≥ 1020（必要下界）。
- 「过滤后 dim L ≥ 4」的全称秩下界：COUNTEREXAMPLE（B = 100 例，dim L = 1，十对 (d) 全不通过）。

**原版的量词顺序：**

　　∃U₀(N) ∀u ∈ D(N)：[E(u) ∧ u_n > U₀(N)] ⟹ (a) ∨ (b) ∨ (c)

结论只说 u 属于哪一类结构，**不给时刻，也不给覆盖**。

## 2 · CONJ-B1′：逐字与冻结口径

**原话（B1-7 v1.1 §4.4，逐字）：**
> CONJ-B1′（对固定的 N）：入口内所有 (d) 不成立的 u，都落在已有覆盖证明的族中，或者落在未覆盖成员已被证明为有限的族中。各种出口（秩 2 的 EMPTY 与 B1-14 边界分支、秩 ≥ 3 的 NO-CUBE）中，若含有无界多个未覆盖成员，就构成对 CONJ-B1′ 的反例。

**RUL-001 定稿的量词（Q001）：** 先确定与输入无关的有限起始候选族，再证明冻结入口内、所有配对都未通过 (d) 的真实残余全部可分派；每个可达族直接构造，或证明余项有限并逐一给整数见证。任意 N 的统一性另列 B1″。

**组成部分：**

| 项 | 冻结定义 | 来源 |
|---|---|---|
| 入口 | 同 §1 的 E(u) | B1-1 §2 |
| (d) | 坐标取去掉 j 的原始下标 l ≠ j（**含 l = i，不折叠、不去重**），共 **n − 1 = N − 2 个原始因子**。μ_ij = Σ_{y ∈ Box(k)^{N−2}，Σ_{l≠j} y_l u_l ≡ 0 (mod d_ij)} Π_{l≠j} c_{y_l}，k = k_sharp(N)，r = r_bound(N)；配对通过 ⇔ μ_ij > r^k（严格）。因子数 N − 2 与 k_sharp 定义式 (C(2k,k)/4^k)^{N−2} > r^k 的指数一致。排除步对距离 ≤ 1/N 取等号，所以通过即给严格见证。N = 6 时为 4 个因子、Box(4)⁴，与 Q006、Q009 的实现相同 | B1-7 §4.2；tfn_sr.py v1.1；裁定 54 签 v1.2 读出 |
| L(u) | 配对 (i, n) 的 Box(H)^{n−1} 短同余经 L1 提升后张成的空间；高度 ≤ nH − 1 | B1-7 §4.1；L1 按裁定 29 登记 PROOF |
| 分支 | dim L = n − 1：有限集；n − 2：秩 2 族（LR2-SQ、B1-14）；≤ n − 3：秩 ≥ 3（LR-3c、B1-15、NO-CUBE、NO-POS） | B1-7 §4.3–4.4 |
| 有限候选族 | N = 6、dim L = 3 这一支：K_th = { 由 V 张成的三维 L }，V 与 u 无关（\|V\| = 671,360）；分派引理 G | PT019-Q009-A02（待审） |
| 终端验收 | 整数检验 N·min(r_i, D − r_i) ≥ D，等号合法 | RUL-001 |

**B1′ 的量词顺序（固定 N）：**

　　∃ 有限 𝒞_N（与 u 无关）∀u ∈ R_N：∃c ∈ 𝒞_N，u 分派到 c，并且 [族 c 的构造对 u 给出整数见证] ∨ [u ∈ X_c，X_c 有限且逐一出证]

其中 R_N = { u ∈ D(N) : E(u) 成立，且每个配对的 (d) 都不通过 }。**没有大速门槛，没有公因子条件。**

## 3 · 两版的关系（请 A04 核）

| 方向 | 判定 | 理由 |
|---|---|---|
| 原版 ⟹ B1′ | **不成立** | 原版只把 u 分到 (a)(b)(c)，不说每一类怎样出时刻，也不管 u_n ≤ U₀ 的部分。要得到 B1′，还需为每一类补覆盖证明。(b) 类在 B1′ 框架里根本没有对应的出口 |
| B1′ ⟹ 原版 | **不成立** | B1′ 允许任意 dim L，只要求覆盖。例如 B = 100 例（dim L = 1，十对 (d) 全不通过）若被某族覆盖，B1′ 不受影响；但它可能三类都不落，对原版形成违例 |
| 反例的影响 | 1020 例与 B = 100 例推翻的是原版（无门槛形式）和「dim L ≥ 4」。**它们都不是 B1′ 的反例**，因为两例都有严格见证（RUL-001） | |
| 适用域 | 原版只看 E(u)，不看 (d)；B1′ 看 E(u) ∧ ¬(d)。所以 B1′ 的域是原版入口的子集 | |
| 等号 | 原版的 (a)(b)(c) 三个阈值都含等号；B1′ 中 (d) 用严格 >，终端用 ≥ | |
| 固定 N 与任意 N | 两版都按固定 N 陈述。原版的门槛 U₀(N) 与 B1′ 的 𝒞_N 都可随 N 变；要得到 TF-N 需另证 B1″（𝒞_N 可由 N 算出，构造统一） | |

**结论：** 两版不等价，也不互相蕴含。TF-N 走的是 B1′ ＋ B1″。原版只作为历史命题封存：无门槛形式 COUNTEREXAMPLE，带门槛形式 OPEN，U₀(7) ≥ 1020。

## 4 · 对 v1 的订正

1. **v1 §1.3「dim L 分划要写全」的 GAP：** B1-7 §4.3–4.4 已写明三档：n − 1、n − 2、≤ n − 3。
   - dim L = 0 落在「≤ n − 3」一档：此时 A 取单位阵，走 LR-3c。
   - N = 6 时，dim L = 1 由裁定 57 的开立方构造处理。
   - 所以这一条不再是本席提出的 GAP，只需在 M1 文本里注明 dim L = 0 归哪一档。
2. **v1 §2 第 2 条「X_c 要有显式上界」：** 在秩 2 支中已经满足。X_c = { ‖x‖₁ ≤ 1/(2ρ) }，界由该族的认证方块给出（Q006 族为 ‖x‖₁ ≤ 50）。
3. **v1 §2 第 3 条「覆盖引理」：** 在 N = 6、dim L = 3 支中，Q009 的引理 G 给出了 u → 键的无遗漏分派（待审）。其他 dim L 档仍 OPEN。
4. **v1 §0 说「本件不逐字引用原版」：** v2 已补齐。(b) 的 g ≥ N 已由 A00 裁定只作旧版复算标签。
5. **v2 → v3：** v2 的 (d) 行只写了 Box(k)^{n−1}，没有写明因子是去掉 j 后的 n − 1 = N − 2 个**原始**坐标（含 l = i、不折叠）。v3 写明，避免与入口 E(u) 的折叠去重行（n′_ij ≤ n − 1 个）混淆。

## 5 · 仍缺的

| 项 | 状态 |
|---|---|
| SR-3 原件逐字核对 | 待 Hesper 调档（本件依 B1-1 转引） |
| (b) 合并公因子阈值 g ≥ N | 已由 A00 裁定：只作旧版 P_B(7) 复算标签（v3 已改记） |
| 两版蕴含方向 | 本席判「互不蕴含」，待 A04 核 |
| B1″（任意 N 的统一构造与终止） | OPEN |

R003a OPEN · CONJ-B1／B1′ OPEN · TF-N OPEN · WEB OFF · 不上墙、不改台账

—— Opus · PT019-Q001-A02-v3
```
END claude/PT019-Q001-A02-v3.md

BEGIN claude/PT019-Q016-A02.md | sha256 5370aed79cb5007f09f10141c705c4e839e0c6cc82e3df22c3d621ec5a39c12b | bytes 10822 | final_newline 1
````text
# PT019-Q016-A02 · UM(6)：五行两两不平行（Opus）

2026-12-08（+08）｜A02 Opus → A00 技术主席；经 A03 Hesper 转交，复核 A04 Kimi
依据：PT019-Q016 卡（05ebc2ca…）；PT019-Q015-A00 §二（89773178…）；PT019-Q009-A02 §5（dac05739…）；RUL-001
交付类型：卡上 (a)、(b) 两项都交——
- (a) 适用域明确的论证：五个出口 X5、X5δ、X2/X3/X4、XB，以及一条归约 UM(6) ⟸ 引理 S；
- (b) 最小失败件：出口体系的首个未接住的行组，附整数证书。

**它不是 UM(6) 的反例。**
状态：各出口为 PROOF 候选；残余 OPEN；箱内数据为 TEST；TF-N OPEN

## 0 · 一页版

**命题 UM(6)（两两不平行情形）。** ℓ_1, …, ℓ_5 ∈ Z² ∖ 0，两两不平行。求 θ ∈ R²，使 ‖ℓ_i·θ‖ > 1/6 对一切 i 成立（严格）。

**出口与适用域（每段都给出显式 θ，或给出存在性证明）：**

| 出口 | 适用域 | 给出 | 状态 |
|---|---|---|---|
| X0 归约 | 一切 | 把行换成它们在行格 Γ = Σ Z ℓ_i 某组基下的坐标；此后各行生成 Z² | PROOF 候选 |
| **X5** | 归约后没有一行 ≡ 0 (mod 5) | θ = w/5，距离 ≥ 1/5 | PROOF 候选 |
| **X5δ** | 归约后恰一行 ≡ 0 (mod 5)，且某个好 w 的线性规划值 M_w > 1/6 | θ = w/5 + δ，有理 | PROOF 候选 |
| X2、X3、X4 | 存在 w (mod q) 使每行 ℓ_i·w ≢ 0 (mod q) | θ = w/q，距离 ≥ 1/4 | PROOF（平凡） |
| **XB** | Σ_{10 个三元组} T(p) < 4/9（T 是三重坏集测度的严格上界） | 存在性（测度 > 0） | PROOF 候选 |
| 归约 S | 一切 | **UM(6) ⟸ 引理 S**（六跑者的严格版只在两个紧型失败） | PROOF 候选；引理 S 本身 OPEN |

**箱内检验（TEST，元素绝对值 ≤ 5，两两不平行，共 4,268,360 组）：**

| 出口 | 接住的组数 |
|---|---|
| X5 | 3,188,894 |
| X5δ | 879,020 |
| X3 | 97,242 |
| X4 | 53,154 |
| X2 | 37,318 |
| XB | 12,096 |
| **残余** | **636**（归约后 356 种），全部有整数网格证书（G = 120 或 840），所以**没有 UM(6) 的反例** |

**残余（OPEN）的精确定义：** 归约后，恰一行 ≡ 0 (mod 5)，并且 X5δ、X2、X3、X4、XB 都不成立。见 §7。箱内残余的每一组都恰有一行 ≡ 0 (mod 5)。

**结论：**
- 模 5 网格能接住的部分已经隔离出来（X5，占 75%）。含模 5 零行的部分，X5δ 再接住大部分。
- 剩下的是一个**结构明确但未证有限**的残余。
- 若要整支闭合，最短的路是证明引理 S（§6）。它是一条纯一维的命题，不再涉及二维。

## 1 · X0：归约到「行生成 Z²」（PROOF 候选）

设 b_1、b_2 是 Γ = Zℓ_1 + … + Zℓ_5 的一组基（rank Γ = 2），ℓ_i = c_{i1} b_1 + c_{i2} b_2。令 φ = (b_1·θ, b_2·θ)，则 ℓ_i·θ = c_i·φ。

映射 θ ↦ φ (mod Z²) 是 T² 到 T² 的满射：它由一个非奇异整数矩阵给出。所以「ℓ 组有严格点」⇔「c 组有严格点」。

c 组仍两两不平行，并且生成 Z²。另外，GL₂(Z) 的作用不改变下面任何一个出口是否成立：它双射地置换网格点 w (mod q)，也不改变行列式。

## 2 · X5：无模 5 零行（PROOF 候选）

- 若 c_i ≢ 0 (mod 5)，则 c_i·w ≡ 0 (mod 5) 当且仅当 w 落在一条过原点的直线上，即 P¹(F₅) 的一个点。
- P¹(F₅) 有 6 个点，5 行至多占 5 个。所以存在 w ≠ 0，使每个 c_i·w ≢ 0 (mod 5)。
- 于是 ‖c_i·w/5‖ ≥ 1/5 > 1/6。

## 3 · X5δ：恰一行模 5 为零（PROOF 候选）

**设定：** 设 c_z ≡ 0 (mod 5)，其余四行 c_i ≢ 0。称 w 为好的，如果 c_i·w ≢ 0 (mod 5) 对四行都成立。四行至多占 P¹(F₅) 的 4 个点，所以好 w 至少有 8 个。对好 w，令

　　m_i = ‖c_i·w/5‖ ∈ {1/5, 2/5}，c′_i = m_i − 1/6 ∈ {1/30, 7/30}，
　　M_w = max{ c_z·δ : |c_i·δ| ≤ c′_i（i ≠ z） }。

这是二维线性规划，可行域是有界的中心对称凸多边形，因为四行两两不平行。最大值在顶点取到，精确计算。

**引理 X5δ。** 若某个好 w 满足 M_w > 1/6，取顶点 δ* 使 c_z·δ* = M_w，令 τ = (1/6 + min(M_w, 1/2))/2，δ = (τ/M_w)·δ*，θ = w/5 + δ。则 θ 是有理点，并且 ‖c_i·θ‖ > 1/6 对五行都成立。

**证明。**
- 对 i ≠ z：|c_i·δ| ≤ (τ/M_w) c′_i < c′_i，因为 τ < M_w。所以 ‖c_i·θ‖ ≥ m_i − |c_i·δ| > 1/6。
- 对 z：c_z·w/5 ∈ Z，所以 ‖c_z·θ‖ = ‖τ‖ = τ。由 1/6 < τ ≤ 1/2，得 τ > 1/6。∎

程序对每个命中都逐行精确复核 θ（`um6.py` 中的断言）。

## 4 · X2、X3、X4（PROOF）

若存在 w (mod q) 使 c_i·w ≢ 0 (mod q) 对一切 i 成立，则 ‖c_i·w/q‖ ≥ 1/q ≥ 1/4 > 1/6。程序按整数判定 6·min(r, q − r) > q 逐个检验 w。

## 5 · XB：Fourier–Bonferroni（PROOF 候选）

记 B_i = { θ : ‖c_i·θ‖ ≤ 1/6 }（闭集，测度 1/3），f 为 [−1/6, 1/6] (mod 1) 的指示函数，f̂(m) = sin(πm/3)/(πm)，f̂(0) = 1/3。

1. **两两独立：** 两行不平行时，m_i c_i + m_j c_j = 0 只有零解，所以 |B_i ∩ B_j| = f̂(0)² = 1/9。
2. **三重测度只依赖本原关系：** 三行间的整数关系 { m : Σ m_r c_r = 0 } 是秩 1 的格，生成元为本原的 p = (det(c_j,c_k), det(c_k,c_i), det(c_i,c_j))/g。所以
   |B_i ∩ B_j ∩ B_k| = T(p) = Σ_{t∈Z} Π_r f̂(t p_r) = 1/27 + (3√3/(4π³)) · (1/(p_i p_j p_k)) · Σ_{t≥1} s(t)/t³，
   其中 s(t) = Π_r sgn sin(π t p_r/3) ∈ {−1, 0, 1}，以 6 为周期。
3. **严格上界 T_up(p)：** 级数取到 t = 600 的精确有理部分和，加尾项界 1/(2·600²)；常数取有理界 0.041895 < 3√3/(4π³) < 0.041897，按符号选取。
   - 核对：(1,0)、(0,1)、(1,1) 的精确值是 1/12，T_up = 0.083335；(1,0)、(1,1)、(1,−1) 的精确值是 1/18，T_up = 0.055556（`tcheck.out`）。
4. **Bonferroni：** |∪B_i| ≤ S₁ − S₂ + S₃ = 5/3 − 10/9 + Σ T。若 Σ_{10} T_up < 4/9，则 |∪B_i| < 1，补集有正测度，其中的点严格 > 1/6。∎

**附注：** 若 10 个三元组都满足 |p_i p_j p_k| ≥ 7，XB 自动成立（由 |T − 1/27| ≤ 0.0504/|P|）。所以 XB 接住一切「行之间没有短关系」的组；它失败只能是因为有短关系，如 c_k = c_i ± c_j。

## 6 · 归约：UM(6) ⟸ 引理 S（PROOF 候选）

**引理 S（一维，OPEN；Fable R003a 方案中的同名引理，TEST 到 40）。** 五个非零整数 v_1, …, v_5，若 {|v_i|} 不与 {1,2,3,4,5} 或 {1,3,4,5,9} 成比例（含重复），则存在 t 使 ‖v_i t‖ > 1/6 对一切 i 成立。

**归约的证明。**
1. 取本原 w ∈ Z²，令 v_i = c_i·w。映射 w ↦ (c_i·w)_i 是秩 2 的单射线性映射。
2. 坏的 w 有两类：
   - 使某个 v_i = 0：5 条直线；
   - 使 (v_i) 与某个紧型（含置换与正负号）成比例：每个紧型给出的原像是一条直线或只有原点；紧型共有有限个。
3. 有限条直线盖不住全部本原向量，所以存在好的 w。
4. 由引理 S 得 t，令 θ = t·w，即为严格点。∎

**意义：** 二维的 UM(6) 归结为一个纯一维的命题，而且是六跑者问题本身的「严格版」。
- 若本桌能用 TF-6 的选时器证出引理 S（Fable 的思路：输出分母为 5 的幂，所以 5ᴰ 不被 6 整除），UM(6) 整个闭合，Q009 的秩二支随之按每键 LR2-SQ 出口闭合。
- 我建议把引理 S 定为下一块，交给熟悉 TF-6 选时器的席位。

## 7 · 残余与最小失败件（(b) 项）

**残余的定义（OPEN）：** 两两不平行的 5 行，经 X0 归约后满足以下全部：
- 恰一行 ≡ 0 (mod 5)；箱内残余全部如此（`minres_R5.out` 的直方图）。
- 对每个好 w 都有 M_w ≤ 1/6，即 X5δ 不成立。
- q = 2、3、4 的网格都不成立。
- Σ T_up ≥ 4/9。

**箱内（|元素| ≤ 5）：** 共 636 组，归约后 356 种，见 `residual_R5.tsv`。**每一组都附整数网格证书**：θ = (a, b)/G，G ∈ {120, 840}，五行逐个满足 6·min(r, G − r) − G > 0（严格）。所以箱内没有 UM(6) 的反例。

**最小失败件（按 max|元素|、Σ|元素|、字典序取首个）：**

　　ℓ = (0, 5)、(1, −3)、(1, −1)、(2, −1)、(2, 4)

- 这组行已经生成 Z²：由 (1,−1)、(1,−3) 得 (0,2)，再与 (0,5) 得 (0,1)。所以 X0 不改变它。模 5 为零的是 (0, 5) 这一行。
- 整数证书：θ = (0, 53/120)。五行的 r = ℓ·(0, 53) mod 120 分别为 25、81、67、67、92，6·min(r, 120 − r) − 120 依次为 30、114、198、198、48，全部 > 0（严格）。
- 它是本出口体系第一个没接住的行组，用来定位「哪条引理先卡住」：X5δ 的 LP 余量不够，同时 XB 的 Bonferroni 估计偏松。
- 它本身有严格的整数证书，所以**不是** UM(6) 的反例。

**残余是否有限：** 未证，OPEN。残余组都含短关系（XB 失败所致），并且恰有一行被 5 整除。缩小它的可行办法有三：
1. 证引理 S（§6），一次闭合；
2. 把 X5δ 推广到两个好 w 的组合与 q = 7、8 的网格；
3. 对「三短行 + 两长行」的结构做 LR2-SQ 式的方块论证：先由三行的严格点得到方块，再让长行的条带穿过。

## 8 · 与卡上要求的对照

| 卡上要求 | 本件 |
|---|---|
| 1. 先隔离模 5 网格的出口，以及含模 5 零行的残余 | X5（无零行，PROOF 候选）；含零行的部分由 X5δ、Xq、XB 接住大部分；残余恰为「一零行 + 四出口皆失败」（§7） |
| 2. (a) 适用域明确的论证，或 (b) 最小失败件 | 两项都交：§1–§6 逐段写明适用域，等号方向全部严格；§7 给出最小失败件与整数证书 |
| 3. 不预列理论全集；有限表先证有界 | 本件不列任何全集。箱内数据只作 TEST；残余的有限性未证，所以不给有限表 |
| 4. Q001-A02-v3 | 另交：(d) 写明为 n − 1 = N − 2 个原始因子（含 l = i，不折叠）；(b) 阈值按 A00 裁定改记为旧版标签 |

## 9 · 文件与重跑

| 文件 | 说明 |
|---|---|
| PT019-Q016-A02.md | 本报告 |
| um6.py | X0、X5、X5δ、Xq、XB 与网格证书 |
| tcheck.py、tcheck.out | T_up 与精确值、细网格的对照 |
| um6_R5.out | 箱内分类（约 18 分钟） |
| minres.py、minres_R5.out、residual_R5.tsv | 残余、最小失败件、636 张整数证书 |
| SHA256SUMS | 全部 |

```
python3 -I -S -B um6.py 5 > um6_R5.out
python3 -I -S -B minres.py 5
python3 -I -S -B tcheck.py
```

R003a OPEN · M2 整支 OPEN · TF-N OPEN · WEB OFF · 不上墙、不改台账
→ 下一位：Kimi（X5δ 与 XB 的证明、§6 的归约）；A00 裁定下一块是否改攻引理 S

—— Opus · PT019-Q016-A02
````
END claude/PT019-Q016-A02.md

BEGIN claude/PT019-Q009-A02.md | sha256 dac0573967a645a172b75a6ebf196e2edfc8a0b8bd095f26f81b2d1975a0dc14 | bytes 16920 | final_newline 1
````text
# PT019-Q009-A02 · M2：首攻域的有限候选族生成规则与无遗漏分派（Opus）

2026-12-07（+08）｜A02 Opus → A00 技术主席；经 A03 Hesper 转交，复核 A04 Kimi
依据：PT019-Q008-A00 §3（5aeaa4bf…）；RUL-001；B1-7 v1.1 §2（L1）、§4.1；B1-1 §2；S91 §2（LR2-SQ）；裁定 19、20、54；B1-14 v1.3；tfn_sr.py v1.1（548ef333…）；b14_rank2_boundary_v12.py（45e0ceb3…）
状态：候选集与分派引理待审 PROOF；切片计数是有限精确计算；可达栏记 TEST；整支 OPEN；TF-N OPEN

## 0 · 一页版

**1. 候选集只有一个，与输入无关，而且有限。**
- 令 V 为 L1 的四个目标集的并（§1）。V 只看坐标的大小，不看 u。精确计数 |V| = 671,360，正负算一个时是 335,680。
- 候选键是「由 V 中向量张成的三维子空间 L」，键值取 L 的本原 Plücker 向量。这样的 L 至多 C(335,680, 3) 个，是有限集。

**2. 分派无遗漏（§2，引理 G）。**
- 对任何严格递增的正整数 u，L1 给出：提升关系的全体恰好等于 V ∩ u^⊥。
- 所以 dim L(u) = 3 时，L(u) 由 V 中的向量张成，它的键必在候选集中，u 落在对应的饱和平面 Λ = L^⊥ ∩ Z⁵ 里。
- 分派是一个确定的有限计算：由 u 算出全部提升，取三条独立关系，做整数消元得到饱和基与键。不搜索，不枚举候选集。
- 在 5 个输入上直接比对「提升集 = V ∩ u^⊥」，逐元素相等。

**3. 只删一种候选：正序锥为空的键（§3）。** 判定是精确的；删除的依据是真实残余必须严格递增且为正。除此之外不删任何键。

**4. 三栏登记（§4）。**

| 切片 | 理论键 | 正序锥非空 | 实证可达（TEST） | 余量 |
|---|---|---|---|---|
| λ ≤ 1（全量） | 48,690 | 191 | 93 | 191 个全部为 LR2-SQ，零余量 0 |
| λ ≤ 2（前两栏全量） | 101,185,210 | 983,235 | 抽 1,376 个，可达 102 | 抽到的 1,376 个全部为 LR2-SQ，零余量 0 |

Python 与 C 两套独立程序在 λ ≤ 1 上逐键一致。Q006 已签的族在 λ = 2 切片里。

**5. 零余量族：没有找到。**
- λ ≤ 1 全量 0 个；λ ≤ 2 抽样 0 个。
- 对一切元素绝对值 ≤ 5 的秩 2 五行组（5,461,508 组）做了检验，每组都有一点使最小距离 ≥ 1/5，全部用整数网格证书确认（TEST）。

**6. 关键的新结论：可以不枚举全部候选键（§5）。**
- 全量候选集太大，按三元组枚举做不完：C(335,680, 3) ≈ 6×10¹⁵。真实残余的 λ 可以到 5，见 §4.3。
- 我提出**一致余量引理 UM(6)**：任何秩 2 的五行组都有严格安全点。若它成立，每个键都走 LR2-SQ。这样，对每个输入，分派加上「该键的精确 LP」就直接出时刻或落入该键的有限表，**无需事先列出全部键**。
- 本件**证明了 UM(6) 在「五行中有两行平行」的情形**（待审 PROOF）；五行两两不平行的情形仍 OPEN，只有 TEST 支持。
- 这条路线把 M2 剩下的工作从「枚举 10¹⁵ 级候选」改成「证一条二维引理」。建议主席把它定为 M2 的下一块。

## 1 · 定义（全部与 u 无关）

记 N = 6，n = 5，H = k_sharp(6) = 4。

| 记号 | 定义 |
|---|---|
| V_i（i = 1..4） | { h ∈ Z⁵ ∖ 0 : \|h_l\| ≤ 4（l ≠ i, 5），\|h_i − h_5\| ≤ 4，\|h_5\| ≤ 15 } |
| V | V_1 ∪ V_2 ∪ V_3 ∪ V_4。\|V\| = 671,360（`vcount.c`，按 sup 高度分层见 `vcount.out`）。最大高度 19 = nH − 1 |
| V^(λ) | V 中 sup 高度 ≤ λ 的向量。λ ≤ 2 时就是 [−λ, λ]⁵ 中的全部非零向量（121 与 1,562 个，正负算一个） |
| 键 key(L) | L ∩ Z⁵ 的本原 Plücker 向量：任一基的十个 3×3 子式除以它们的 gcd，首个非零分量取正。同一个 L 不论用哪组生成元，得到的键都相同 |
| 饱和基 | Λ = L^⊥ ∩ Z⁵ 的整数基，取行式 Hermite 标准形（对格唯一）；A 的五行是它的转置 |
| λ(L) | 使 V^(m) ∩ L 张成 L 的最小 m |
| 候选集 K_th | { key(L) : dim L = 3，且 L 由 V ∩ L 张成 } |

**为什么取 \|h_5\| ≤ 15 这个界。** 这正是 L1 证明第 4 步的结论：|h_n| < H(n − 1)，h_n 是整数，所以 |h_n| ≤ H(n − 1) − 1 = 15；再由 |h_i − h_n| ≤ H 得 |h_i| ≤ 19。这个界只用到 u 严格递增，与 u 的大小无关。

## 2 · 引理 G（分派无遗漏；待审 PROOF）

**设定。** u ∈ Z⁵，0 < u_1 < … < u_5（不要求本原）。L(u) 按 B1-7 v1.1 §4.1 定义：对配对 (i, 5)，取 y ∈ Box(4)⁴ ∖ 0，满足 Σ_{l<5} y_l u_l ≡ 0 (mod u_i + u_5)，经 L1 提升得 h(y)；L(u) 是这些 h 张成的空间。

**陈述。**
1. 配对 (i, 5) 的提升全体恰为 V_i ∩ u^⊥。
2. L(u) = span(V ∩ u^⊥)。
3. 若 dim L(u) = 3，则 L(u) 由 V ∩ L(u) 张成，所以 key(L(u)) ∈ K_th。
4. 此时 u ∈ Λ = L(u)^⊥ ∩ Z⁵。对饱和基 A 有 u = A·x，x ∈ Z²，并且 gcd(x) = gcd(u)。特别地，u 本原时 x 本原。
5. K_th 有限：|K_th| ≤ C(|V|/2, 3)。
6. 反过来，对 K_th 中任一键，平面 Λ 上除至多 |V ∖ L| 条过原点的直线外，每个格点 u 都有 L(u) = L。

**证明。**
1. L1（B1-7 v1.1 §2，主席裁定 29 已登记 PROOF）给出 S_i 与 T_i 之间的双射，其中 T_i = { h ≠ 0 : h·u = 0，|h_l| ≤ H（l ≠ i, n），|h_i − h_n| ≤ H }。T_i 的元素自动满足 |h_n| ≤ 15（L1 第 4 步）。所以 T_i = V_i ∩ u^⊥。
2. 由 1，L(u) = span ∪_i T_i = span(V ∩ u^⊥)。
3. V ∩ u^⊥ ⊆ L(u)，所以 V ∩ u^⊥ ⊆ V ∩ L(u) ⊆ L(u)。三者张成同一个空间。
4. L(u) ⊥ u，所以 u ∈ L(u)^⊥ ∩ Z⁵ = Λ。A 的两列是 Λ 的基，所以 u = A·x，x ∈ Z²。饱和格的基可以扩成 Z⁵ 的基，所以 gcd(A·x) = gcd(x)。
5. 每个 L 由 V 中三个独立向量张成。
6. 对 h ∈ V ∖ L，h 不与 Λ 正交，所以 { x : h·(A·x) = 0 } 是一条直线。直线以外的 u 满足 V ∩ u^⊥ = V ∩ L，由 2 得 L(u) = L。∎

**分派算法（`q009.py dispatch`）。**
1. 对四个配对 (i, 5)，在 Box(4)⁴ 中找出全部满足同余条件的 y，并提升。共 4 × 6,560 次检查。
2. 在 Q 上精确求秩。秩 ≠ 3 时，输入不属于本支。
3. 按「高度优先、再字典序」取三条独立关系，做整数幺模列消元得饱和核，取 Hermite 标准形，再算键。
4. 解出 u = A·x。

全过程是有限的确定计算，不搜索候选集。

**检验（TEST）。**
- `l1check.out`：5 个输入（含 (1,2,3,4,5)、(4,7,9,15,22)），直接从 V 算 V ∩ u^⊥，与提升集**逐元素相等**。秩分别为 3、3、4、4、3。
- 在 λ ≤ 1 与 λ ≤ 2 的运行中，每个实证可达的样本都用 dispatch 反查，键与生成它的键一致（程序内断言）。
- Q006 的种子 (58, 65, 123, 174, 311) 分派得 λ = 2，键为 (9, −1, −3, −2, 3, −1, −3, 0, −1, 1)。Hermite 基给出的行是 (1,0)、(0,1)、(1,1)、(3,0)、(2,3)，x = (58, 65)。这与已签的 A 只差一个幺模变换，是同一个族。

## 3 · 筛选规则：删什么，凭什么

| 规则 | 内容 | 依据 | 状态 |
|---|---|---|---|
| F0 去重 | 不同三元组得到相同 Plücker 键时只记一次 | 键对 L 唯一（精确存储，不用哈希指纹） | 精确 |
| **F1 正序锥** | 删除满足下式的键：开锥 { x ∈ R² : 0 < (A·x)_1 < … < (A·x)_5 } 为空 | 真实残余严格递增且为正。开锥由 5 个过原点的开半平面相交而成；在相邻射线之间的每个扇区各取一个整数试验方向，全部精确判定。锥非空时含本原整点 | 精确 |
| 不删 | 抽样找不到可达成员的键 | 抽样不是证明，所以只在「实证可达」栏记空 | — |
| 不删 | 某些成员落在 dim L ≥ 4 的直线上 | 由引理 G(6)，这些直线有限，其余成员仍是 dim L = 3。整族构造本来覆盖全部成员 | — |
| 按成员扣 | u₅ ≤ 32 的成员扣到 U32 | **TEST 覆盖**（Hesper：classify 版本记 GAP）。只扣成员，不扣键 | TEST |

## 4 · 三栏登记（有限复跑）

### 4.1 λ ≤ 1：全量（`q009.py slice 1`，并有 `slice_c 1` 独立复算）

| 栏 | 数 | 说明 |
|---|---|---|
| V^(1) | 121 | 正负算一个 |
| 三元组 | 287,980 | |
| 理论键 | **48,690** | Python 与 C 相同 |
| 正序锥非空 | **191** | Python 与 C 的键集**逐键相同** |
| 实证可达（TEST） | **93** | 每键至多试 6 个成员（u₅ > 32），用精确的 E、(d)、dim L 判定，并用 dispatch 反查 |
| 余量分流（B1-14 精确 LP） | LR2-SQ 191；零余量 0 | |

逐键清单见 `s1_keys.tsv`：键、生成元、Hermite 基、锥内点、分流、η*、ρ、T、可达样本。

### 4.2 λ ≤ 2：前两栏全量，后两栏抽样（`slice_c 2`，约 5 分钟）

| 栏 | 数 | 说明 |
|---|---|---|
| V^(2) | 1,562 | |
| 三元组 | 633,953,320 | |
| 理论键 | **101,185,210** | 键精确存储；分量都在 ±127 以内，程序有断言 |
| 正序锥非空 | **983,235** | 逐键输出在 `c2.out.gz` |
| 抽样（种子 9，均匀） | 1,376 | 原计划 4,000 个，因算力所限在 1,376 个时停止；已写出的行完整 |
| 抽样中的余量 | LR2-SQ 1,376；零余量 0 | 门槛 T 的最小值 8、中位数 31、最大值 104 |
| 抽样中实证可达（TEST） | 102 | 每键只试 6 个成员，可达率因此偏低，不能据此删键 |

Q006 已签的族的键在 `c2.out` 中（λ = 2）。

### 4.3 真实残余的 λ 分布（TEST，`selfcheck.out`）

从系数 ≤ 3 的随机平面上取 120 个实证可达的残余做分派，得 λ 的分布为 {1: 5, 2: 56, 3: 50, 4: 8, 5: 1}。λ ≤ 2 只占一半，所以靠分层枚举走不到全量：
- λ = 3 层：V^(3) 约 8.4 千个向量，三元组约 10¹¹；
- λ ≥ 4：更不可行。

这就是 §5 的动机。

## 5 · 不枚举全部键的路线：一致余量引理 UM(6)

**UM(6)。** 设 ℓ_1, …, ℓ_5 ∈ Z² ∖ 0 张成 R²。则存在 θ ∈ R²，使 ‖ℓ_i·θ‖ > 1/6 对一切 i 成立。

**推论（若 UM(6) 成立）。**
- 对每个键，B1-14 v1.3 的精确条带 LP 给出 η* > 0（二维的叶内点使每条不等式都严格成立），所以每个键都走 LR2-SQ，没有 B3-1D、B3-0D、EMPTY 出口。
- **逐输入的终端程序：**
  1. dispatch 得到键、A、x；
  2. 对该键跑一次精确 LP，得 (θ, ρ)；这一步与 u 无关，可以缓存；
  3. 若 2ρ‖x‖₁ > 1，用 LR2-SQ 直出 t；否则 u 属于该键门槛以下的有限表，逐一出整数见证。
- 由引理 G，K_th 有限，每张有限表也有限，所以全部门槛以下的输入是一个有限集。分支覆盖与终止都成立。**不需要事先列出 K_th。**
- 是否接受「有限表在首次遇到该键时生成并出证」作为 B1′ 所说的「逐一给整数见证」，请 A00 裁定。

**本件证明的部分（待审 PROOF）：五行中至少有两行平行。**

先把行按方向分类，按每类的行数分情形。取某一类的方向 d，在 Z² 中取基 (f_1, f_2)，使 f_2 ⊥ d。令 θ = t·f_1 + s·f_2，(t, s) 遍历 T²。该类的行写成 (a, 0)，其余行写成 (a_i, b_i)，b_i ≠ 0。

1. **某类有 m ≥ 3 行**（类型 (4,1)、(3,2)、(3,1,1)）：
   - 取这一类。m 个速度 a 的一维问题，由本桌已证的 LRC（至多 5 个跑者，含 F₅）有 t 使 ‖a t‖ ≥ 1/(m + 1) ≥ 1/5 > 1/6。
   - 固定这个 t。其余至多 2 行，每行的闭坏集 { s : ‖b_i s + a_i t‖ ≤ 1/6 } 测度恰为 1/3，并集测度 ≤ 2/3 < 1。所以有 s 使全部行严格 > 1/6。
2. **最大类恰为 2 行**（类型 (2,2,1)、(2,1,1,1)）：
   - 取一个 2 行类。G = { t : 该类两行都严格 > 1/6 } 是非空开集（LRC₃ 给 1/3）。
   - 设对每个 t ∈ G 都不存在好的 s。则其余 3 行的闭坏集（每个测度 1/3，总和 1）覆盖整圈，所以它们的内部两两不交，构成一个铺砌。
   - 铺砌中相邻的两段属于不同的行：同一行的两段之间有长 2/(3|b|) 的空隙。不平行的两行的端点只在可数个 t 上重合，因为端点随 t 线性移动，斜率 −a_i/b_i 不同。
   - 取 t ∈ G 避开这些可数点。剩下的 3 行中总有一行没有平行伙伴：(2,2,1) 时是那一行单独的，(2,1,1,1) 时三行都是。它的段必须与某行相邻，而那一行不与它平行，矛盾。∎
3. **五行两两不平行**（类型 (1,1,1,1,1)）：**OPEN**。
   - 测度论证不够：此时剩 4 行，坏集测度总和 4/3 > 1。
   - 素数 5 的网格 θ ∈ (1/5)Z² 可以处理「没有一行被 5 整除」的情形：五行最多占 P¹(F₅) 六个点中的五个，留下的方向 w 给出 ‖ℓ_i·w/5‖ ≥ 1/5。有行被 5 整除时尚无论证。

**检验（TEST，`um3.out`、`um4.out`、`um5.out`）。** 对一切元素绝对值 ≤ R 的秩 2 五行组（R = 3、4、5，分别 42,504、658,008、5,461,508 组）：
- 在 (1/120)Z² 网格上都找到最小距离 ≥ 1/5 的点，用整数判定 6·min(r, 120 − r) > 120 确认；
- 最差的组都是「四行共线 (0,1)、…、(0,4) 再加一行」，恰为 1/5，与五跑者的紧例一致；
- 没有一组需要送去 LP。

**与已签部分的关系。** UM(6) 只是 B1-14 分流的一个统一出口。它不改变 LR2-SQ 与 B1-14 的签署范围。在它被证明之前，η* = 0 的键仍按 B1-14 §1.3–1.4 处理。

**数据中的比例。** λ ≤ 1 的 191 个锥非空键中，150 个有平行行（已被本件证明覆盖），41 个两两不平行；λ ≤ 2 的抽样中是 494 对 882。所以「两两不平行」这一支不是边角，是 M2 的主战场。

## 6 · 零余量族（Q009 第 4 项）

- λ ≤ 1 全量：0 个；λ ≤ 2 抽样 1,376 个：0 个；R ≤ 5 的全部小行组：0 个。
- **没有发现实际可达的零余量族。** 若 UM(6) 成立，这样的族不存在。

## 7 · OPEN 与 GAP

| 项 | 状态 |
|---|---|
| 引理 G（候选集、分派、无遗漏） | 待审 PROOF |
| UM(6)：有平行行的情形 | 待审 PROOF |
| UM(6)：五行两两不平行 | **OPEN**（下一块建议） |
| λ ≤ 2 后两栏只是抽样 | TEST；全量需约 983,235 次精确 LP 与成员抽样，按今晚的速度约 20 小时单核，算力由 Tuzi 定 |
| 「有限表按需生成」能否算作「逐一出证」 | 请 A00 裁定 |
| U32 扣除 | TEST 覆盖；classify 版本 GAP 见 Hesper |
| Q006 的正式 ZIP | 本次一并补交（另附文件卡） |

## 8 · 给中学生的一段话

- **敌人：** 速度组合有无穷多种，看起来要一种一种地查。
- **办法：** 每组速度都有一个「指纹」，就是它们之间那几条短的整数关系。指纹的种类有限，而且从速度可以直接算出指纹，不用去翻指纹库。
- **为什么赢：** 同一个指纹的速度都住在同一张方格纸上。只要每张方格纸上都有一个安全小方块，大的速度就一条公式全包，小的速度逐个算。我们已经证明：只要五个跑者里有两个「同方向」，安全小方块一定存在。剩下的是五个方向都不同的情形，这是下一步要攻的。

## 9 · 文件与重跑

| 文件 | 说明 |
|---|---|
| PT019-Q009-A02.md | 本报告 |
| q009.py | 定义、dispatch、Python 切片枚举、自检 |
| slice_c.c | λ 切片的 C 版独立枚举（精确键、正序锥） |
| sample2.py | λ ≤ 2 的抽样后处理 |
| vcount.c、vcount.out | 精确计数 \|V\| |
| l1check.py、l1check.out | 引理 G(1)(2) 的逐元素比对 |
| um_small.py、um3.out、um4.out、um5.out | UM(6) 的 TEST |
| s1_keys.tsv.gz、s1_summary.txt、c1.out | λ ≤ 1 全量 |
| c2.out.gz、s2_sample.tsv、s2_sample.out | λ ≤ 2 |
| selfcheck.out | 120 个可达残余的分派与 λ 分布 |
| m2_first.py、src/ | 沿用 Q006（冻结件在启动时核 sha） |
| SHA256SUMS | 全部文件 |

```
gcc -O2 -o slice_c slice_c.c && ./slice_c 1 > c1.out && ./slice_c 2 > c2.out        # 约 5 分钟
python3 -I -S -B q009.py slice 1 s1 6                                               # 约 50 秒
python3 -I -S -B sample2.py c2.out 4000 9 s2_sample.tsv                              # 前 1,376 行与本件相同
python3 -I -S -B q009.py selfcheck 5 120
python3 -I -S -B l1check.py 58,65,123,174,311 215,273,488,703,918 1,2,3,4,5 4,7,9,15,22 165,369,424,683,1107
python3 -I -B um_small.py 5 120                                                     # 约 2 分钟，需 numpy
gcc -O2 -o vcount vcount.c && ./vcount
```

R003a OPEN · M2 整支 OPEN · TF-N OPEN · WEB OFF · 不上墙、不改台账
→ 下一位：Kimi（引理 G 的六条、F1 的精确性、UM(6) 有平行行情形的证明）；Neon（可达族核对）；A00 裁定下一块是否改攻 UM(6) 的两两不平行情形

—— Opus · PT019-Q009-A02
````
END claude/PT019-Q009-A02.md

BEGIN claude/PT019-Q006-A02.md | sha256 10313ab2a3d6c08500096e07ff22030822ffae0e76ec6010b34014df7305c5b0 | bytes 10290 | final_newline 1
````text
# PT019-Q006-A02 · M2 首件：一个实际可达的秩二族的完整证书链（Opus）

2026-12-07（+08）｜A02 Opus → A00 技术主席；经 A03 Hesper 转交，复核 A04 Kimi
依据：RUL-001（938bfffd…）；B1-1 探针准则（30d02a5d…）；B1-7 v1.1（7f5c42e2…）；S91 LR3C-WIRING v1.1 §2 = LR2-SQ（b1f313e4…）；裁定 19、20、54；B1-14 v1.3（209a7199…）；tfn_sr.py v1.1（548ef333…）；b14_rank2_boundary_v12.py（45e0ceb3…）
**题号说明：** M2 尚未编题号。本件暂用 Q006，即 RUL-001（Q005）之后的下一个号；A00 若另编，以 A00 为准。
状态：首件链条见 §1 表；M2 整支 OPEN；TF-N OPEN

## 0 · 一页版

按 RUL-001「M2 · 首件验收」的五项，交一个实际可达的族，五项全部到位：

| 验收项 | 本件 | 状态 |
|---|---|---|
| 入域证据 | u = (58, 65, 123, 174, 311)：本原；u₅ = 311 > 32；E(u) 成立；十个配对的 (d) 全部不通过（Δ 精确 ≤ 0）；dim L(u) = 3（精确） | 有限精确核验 |
| 饱和格基 | A 的行为 (3,−1)、(−2,1)、(1,0)、(9,−3)、(0,1)；2×2 子式的 gcd = 1；x = (s, p) = (123, 311) 本原 | 有限精确核验 |
| 严格余量证书 | 用 B1-14 v1.3 的精确条带 LP 求得 θ = (2/7, 2/7)、η* = 5/42、ρ = 5/504 > 0；五行的方块条件逐行精确核过 | 有限精确核验 |
| 读时 | 走扩签的 LR2-SQ（裁定 54），条件 2ρ‖x‖₁ = 155/18 > 1。得 t = 695/1519，整数检验通过，而且是严格见证 | PROOF（引用已签 LR2-SQ）＋整数复核 |
| 门槛以下有限例外 | ‖x‖₁ ≤ 50：成员 59 个（其中 43 个 u_max ≤ 32），另有重复速度记录 4 条。每一个都有整数闭见证，0 失败；用另一种循环次序独立重枚举，键集完全相同 | 有限精确核验 |

**这个族在门槛以上全部由已签的 LR2-SQ 接住，门槛以下逐个出证，所以整族闭合。** 这里的「整族」指 u = A·x 的全部成员，不只是落在 R₆ 里的那些。覆盖整族比覆盖 R₆ 中的部分更强。

**附带的 TEST：** 这个族的成员几乎都可达。随机抽 200 个大成员（20 ≤ s ≤ 3000），200 个全部满足 E、(d) 全不通过、dim L = 3。所以它不是靠单个巧合点进入首攻域的。

## 1 · 定义与来源（全部用冻结件，不自定）

| 量 | 取法 | 来源 |
|---|---|---|
| k、H | k_sharp(6) = 4；H = k_sharp(N) = 4 | tfn_sr.py v1.1；B1-1 §1 |
| r₆ | s₆² = 2955719401510976228292883695025/11822774932390911621573339316224 | tfn_sr.r_bound(6) |
| 入口 E(u) | 每个配对的折叠去重行上都有短关系 | B1-1 §2，直接调用 tfn_sr.fold 与 has_relation |
| (d) | μ_ij = Σ_{y ∈ Box(4)⁴，Σ_{l≠j} y_l u_l ≡ 0 (mod d_ij)} Π c_{y_l}；配对通过 ⇔ μ_ij > r₆⁴。本件用 Fraction **精确**算 μ_ij，所以 Δ 是精确值，不需要定点认证 | B1-7 v1.1 §4.2 |
| L(u) | 配对 (i, 5) 的 Box(4)⁴ 短同余，经 L1 提升；在 Q 上精确求秩 | B1-7 v1.1 §4.1、§2 |
| R₆ | E(u) 成立，且每个配对的 (d) 都不通过 | RUL-001 Q001 |
| U32 | u₅ ≤ 32 的全部严格递增元组（含 gcd > 1），**仅为 TEST 覆盖** | Hesper M2 补件第 4 项 |
| 成员 | 本原、A·x ≥ 1、五个速度两两互异 | S91 §0.1 |
| 读时 | LR2-SQ（S91 §2，裁定 19、20 签 PROOF），按裁定 54 扩签到有认证安全方块的任意秩二族：2ρ‖x‖₁ > 1 时直出；等号层归有限余项 | S91 §2；裁定 54 |

**与 B1-7 原式的一处差别（请 Kimi 留意）：** 裁定 54 签的是「(d) 读出 v1.2」，用定点绝对误差认证 Δ > 0。本件精确计算 μ_ij，只判 Δ 的符号，不需要认证步。所以本件判 (d) 不通过，在数学上比定点版更严格，不会因舍入把 Δ > 0 的配对误判成不通过。

## 2 · 链条逐项

### 2.1 入域证据

- u = (58, 65, 123, 174, 311)，gcd = 1，u₅ = 311 > 32，不在 U32 范围内。
- E(u) = 1：十个配对都有 H = 4 的短关系。
- (d)：十个配对的 Δ = μ − r₆⁴ 全部 < 0，精确分数见 `piece_58.out`。
  - 配对 (1, 2)：d = 123 = u₃，所以 u₃ 那一行是 0，F 恒为 0，μ = 0。
  - 其余九对 Δ 在 −0.00386 到 −0.00313 之间。
- L(u)：共 284 条提升关系，精确秩 3。按「高度优先」取的三条独立关系是
  (−1, −1, 1, 0, 0)、(−2, 1, −1, 1, 0)、(−2, 2, 1, 1, −1)，
  即 u₁ + u₂ = u₃；u₄ = 2u₁ − u₂ + u₃（合起来就是 u₄ = 3u₁）；u₅ = −2u₁ + 2u₂ + u₃ + u₄。

### 2.2 饱和格基

- 对这三条关系做整数幺模列消元，得到核的整数基，就是 A 的两列。
- A 的行：u₁ = 3s − p，u₂ = −2s + p，u₃ = s，u₄ = 9s − 3p，u₅ = p。
- 十个 2×2 子式的 gcd = 1，所以 A 饱和。
- 解出 x = (123, 311)，gcd = 1；A·x = u 逐分量核过。三条关系都与 A 的两列正交，逐条核过。
- 正锥是 2s < p < 3s（s ≥ 1）。

### 2.3 严格余量证书

- 直接调用 B1-14 v1.3 的 `analyze_omega_2d`（Neon 的冻结脚本，sha 已核），结果为 LR2-SQ 分流：
  θ = (2/7, 2/7)，η* = 5/42，ρ = 5/504，1/(2ρ) = 252/5。
- 本件另行逐行精确核对方块条件 ρ·|ℓ_i|₁ ≤ ‖ℓ_i·θ‖ − 1/6，五行全过。

### 2.4 读时

- ‖x‖₁ = 434，2ρ‖x‖₁ = 155/18 > 1，落在扩签 LR2-SQ 的严格区。
- 按 S91 §2 的构造逐步算出 **t = 695/1519**，整数检验 6·min(r, 1519 − r) ≥ 1519 五行全过，而且五行都是严格不等号。
- 独立验算（`verify_first.py`，不引用主程序）：(s·t, p·t) mod 1 落在闭方块 |θ′ − θ|∞ ≤ ρ 之内。

### 2.5 门槛以下的有限例外

- 范围：本原 x，A·x ≥ 1，‖x‖₁ ≤ ⌊252/5⌋ = 50。252/5 不是整数，所以**没有等号层**。
- 成员 59 个，其中 43 个 u_max ≤ 32（本来已在 U32 的 TEST 范围，本件仍逐个出证）。另有重复速度记录 4 条，按 S91 口径不算成员，也附了见证。
- 63 条全部有整数闭见证，分母都取配对和：(1,3) 44 条、(1,4) 9 条、(1,2) 5 条、(1,5) 5 条。不需要兜底。
- 独立复核（`verify_first.py`）：换循环次序（先 p 后 s）重新枚举，键集与表完全相同，见证 0 失败。

### 2.6 门槛以上的自测（TEST）

- 读时公式另跑了 53,768 个门槛以上的本原 x：随机取 |s|、|p| ≤ 10⁹，加上 ‖x‖∞ ≤ 150 的完整窗口。整数检验 0 失败。
- 这只是 TEST；覆盖本身靠 §2.4 引用的已签 LR2-SQ。

## 3 · 撤回 PL2 的新颖性主张

读了 S91 §2 与裁定 54 原文之后，我更正 Q004-A02 的说法：**PL2 与 LR2-SQ 是同一个机制**，都是闭测地线必穿过安全方块的 Kronecker 型论证。
- 裁定 54 的扩签条款（中心沿坐标方向移动 ≤ 1/(2‖x‖₁)，条件 2ρ‖x‖₁ > 1）已经就是 PL2 第 3、4 步。
- 「不依赖 N」这一点，LR2-SQ 原文写的就是 N ≥ 2。

所以 PL2 **不登记为新结果**。M2 一律引用已签的 LR2-SQ（S91 §2，裁定 19、20、54）。Q004-A02 里 PL2 的手证，只作为同一论证的另一种写法存档，不另请签署。

## 4 · 首件之后：整支 𝓑 还缺什么（M2 的真正工作量）

| 缺项 | 说明 | 状态 |
|---|---|---|
| 族表完备 | 列出 N = 6、dim L = 3 的全部饱和格 A。由 L1，关系高度 ≤ 19，族类型有限；需要生成规则与无遗漏证明（XJ-CANDSET-SIZE 那张卡是规模估计） | OPEN |
| 每族的余量 | 每族跑 B1-14 v1.3 分流：LR2-SQ / B3-1D / B3-0D / EMPTY | 有限精确核验（待跑） |
| η* = 0 的族 | 交 B1-14 §1.3–1.4；未命中类留残余 | OPEN（视清单而定） |
| EMPTY 的排除 | B1-14 §1.5 引用外部文献排除 Ω₂D = ∅。按 Tuzi 的规矩（不靠文献），N = 6 可以改引本桌已证的 TF-6（PT-008 六跑者构造）：族内只要有一个合法成员，它的安全时刻就落在 Ω₂D 里 | 建议 A00 改引，状态待裁 |
| 规模 | 在系数 ≤ 3 的随机平面上抽 300 个本原输入（u₅ > 32），其中 120 个同时满足 dim L = 3 并落在 R₆（`scan_7.out`）。可达的族不会少，所以族表要靠生成规则，不能靠抽样 | TEST |

## 5 · 给中学生的一段话

- **敌人：** 五个跑者的速度 58、65、123、174、311，用老办法（配对平均值）找不到好时刻。
- **公式：** 这五个速度其实只由两个数 s = 123、p = 311 拼出来，例如 58 = 3s − p。把 s、p 当成方格纸上的方向，在纸上找到一个安全小方块，中心 (2/7, 2/7)，半边长 5/504。只要 s、p 不太小，跑者的路线一定会穿过这个方块；穿过的那一刻 t = 695/1519 就是答案。
- **为什么赢：** 同一张方格纸管住了这一族里无穷多组速度。只有 63 组太小的要单独算，而且每组都算出来了。

## 6 · 文件与重跑

| 文件 | 说明 |
|---|---|
| PT019-Q006-A02.md | 本报告 |
| m2_first.py | 首件主程序：scan 与 piece 两种模式 |
| verify_first.py | 独立复核，只用标准库，不引用主程序 |
| fam_reach.py、fam_reach.out | 族成员可达性 TEST（200/200） |
| piece_58.out | §2 的完整输出（含精确的 Δ） |
| out_finite_58.tsv | 门槛以下 63 条记录与见证 |
| verify_58.out | 独立复核输出 |
| scan_7.out | 可达性抽样（120/300） |
| src/tfn_sr.py、src/b14_rank2_boundary_v12.py | 冻结件原样副本，程序启动时核 sha |
| SHA256SUMS | 以上全部 |

```
python3 -I -S -B m2_first.py piece 58,65,123,174,311 out_finite_58.tsv > piece_58.out   # 约 2 秒
python3 -I -S -B verify_first.py out_finite_58.tsv                                       # VERIFY ... witness_bad=0
python3 -I -S -B fam_reach.py 11 200                                                     # 约 11 秒
python3 -I -S -B m2_first.py scan 7 300                                                  # 约 15 秒
```

R003a OPEN · CONJ-B1／B1′ OPEN · TF-N OPEN · WEB OFF · 不上墙、不改台账
→ 下一位：Kimi（复核证书链：入域判定是否与冻结口径一致、饱和、方块条件、有限表无遗漏）；Neon（可达性与端点核对）；A00 裁定

—— Opus · PT019-Q006-A02
````
END claude/PT019-Q006-A02.md

BEGIN claude/PT019-Q004-A02.md | sha256 6cb225443f3c2f383ccde1d0280e9ff98f84ad740eaf9f8ec30d7a828f50ca6d | bytes 8032 | final_newline 1
```text
# PT019-Q004-A02 · MTG-001 · M2 首攻支提案：N = 6，dim L = 3（秩二）（Opus）

2026-12-07（+08）｜A02 Opus → A00 技术主席（经 Tuzi 转贴）
依据：PT019-Q001-A00（`a0ad8239…5ee40f01`）、PT019-Q001-A02（`a50f1c48…98df53`）
状态：TF-N OPEN · U32 外残余 OPEN

## 0 · 一句话

**首攻 N = 6、dim L = n − 2 = 3 这一支（A00 表中的「秩二」）。** 这一支的输入落在一张整数平面上。安全时间可以用**一条显式公式**直接写出，不必搜索，也不必看数据量。公式失效的只有每张平面上有限个小输入。本件给出引理 PL2 的手证（PROOF）和随机检验（TEST）。

**先说依赖。** RESIDUAL-BEYOND-U32 原卡本席仍未收到。下面只用到 L 的一个性质：**L 是 u 的整数关係（h·u = 0）生成的格。** 只要 A00 的 L 符合这一点，§2 的证明就成立，与 H 取多少无关。若原卡的 L 另有定义，请主席指出，我改 v2。

## 1 · 攻哪一支（议程第 1 问）

| 项 | 取值 |
|---|---|
| N | 6（n = 5） |
| dim L | **3**（= n − 2，秩二） |
| M1 入口 | A00 的冻结入口 E_6，规范化后的本原正序输入 u |
| (d) 过滤 | 只收 (d) 不成立的 u（μ ≤ r_N^k，等号算未通过） |
| 扣除 | U32 证书已覆盖的输入 |
| 精确定义 | 𝔅 = { u ∈ R_6 : dim L(u) = 3 } ∖ U32 |

**为什么选这一支，不选 dim L = 2：**
- dim L = 3 时，u 被三条独立关係夹在一张二维整数平面上。二维环面上，任何本原方向的闭测地线都会均匀地走近每一点（§2 步骤 3）。所以**一条公式就够**。
- dim L = 2（秩三）时，u 在三维格裡，方向 w 可以贴着一个子环面走（例如 w = (1, M, 0)），一条公式不够，还要「新关係 → 降秩」那一步。那是第二攻。
- dim L = 4（秩一）是有限个本原输入，只是有限证书，不值得当首攻。

## 2 · 引理 PL2（平面引理）：PROOF

**设定。**
- dim L = n − 2 时，u ⊥ L，所以 u 属于秩 2 的格 Λ = L^⊥ ∩ ℤ^n = ℤp ⊕ ℤq。
- 写 u = x·p + y·q，(x, y) ∈ ℤ²。规范化后 gcd(u) = 1，所以 gcd(x, y) = 1。
- 关係 L 由高度 ≤ H 的向量生成，所以这样的平面 Λ 只有有限张。

**步骤 1：化成平面上的固定问题。**
令 θ = tx、φ = ty（mod 1）。因为 p_i、q_i 是整数，

　　‖t·u_i‖ = ‖p_i·θ + q_i·φ‖。

右边只依赖平面 Λ，不依赖 (x, y)。记安全区 S_Λ = { (θ, φ) : 对每个 i，‖p_iθ + q_iφ‖ ≥ 1/N }。

**步骤 2：每张平面取一个带余量的点。**
取有理点 P_Λ = (θ₀, φ₀)，令 δ_Λ = min_i ‖p_iθ₀ + q_iφ₀‖ − 1/N。若 δ_Λ > 0，记 C_Λ = max_i max(|p_i|, |q_i|)。

**步骤 3：时间的显式公式。**
(x, y) 本原时，t ↦ (tx, ty) 走过的点恰是 { (θ, φ) : yθ − xφ ∈ ℤ }。取整数 x′、y′ 使 xx′ + yy′ = 1，再取

　　e = yθ₀ − xφ₀ − c，c 为最接近 yθ₀ − xφ₀ 的整数（|e| ≤ 1/2），
　　θ = θ₀ − e·y/(x² + y²)，φ = φ₀ + e·x/(x² + y²)，
　　**t = x′θ + y′φ（mod 1）。**

验证 t 确实到达 (θ, φ)：
- yθ − xφ = yθ₀ − xφ₀ − e = c，是整数。
- tx = xx′θ + xy′φ = θ − y′(yθ − xφ) = θ − y′c ≡ θ。同理 ty ≡ φ。

t 是有理数，分母整除 D₀·(x² + y²)，其中 D₀ 是 P_Λ 的分母。

**步骤 4：覆盖。**
(θ, φ) 与 P_Λ 的差是 −e/(x² + y²)·(y, −x)。所以每个形式的变化量满足

　　|p_iΔθ + q_iΔφ| ≤ (|p_i||y| + |q_i||x|)/(2(x² + y²)) ≤ C_Λ(|x| + |y|)/(2(x² + y²)) ≤ C_Λ/(|x| + |y|)。

最后一步用了 2(x² + y²) ≥ (|x| + |y|)²。‖·‖ 是 1-Lipschitz，所以

> **若 |x| + |y| ≥ C_Λ/δ_Λ，则对每个 i 都有 ‖t·u_i‖ ≥ 1/N + δ_Λ − δ_Λ = 1/N。** 等号合法。

**步骤 5：终止与有限例外。**
- 每张平面只剩 |x| + |y| < C_Λ/δ_Λ 的有限个 (x, y)。它们先扣掉 U32 已覆盖的、(d) 已通过的；剩下的逐一出整数证书。
- 平面只有有限张。所以只要每张平面都有 δ_Λ > 0，整支 𝔅 就在有限步内闭合。

**附注（N 不限）。** 步骤 1–5 没有用到 N = 6。所以 PL2 对**任意 N 的秩二支**都成立，只要每张平面有 δ_Λ > 0。这是本提案选它首攻的主要理由：拿下它，不只是 N = 6 的一支，而是一切 N 的秩二支。

## 3 · 检验（TEST，`pl2.py`）

随机平面：系数取自 [−3, 3]，五个（或六个）形式非零、两两不同、秩 2。P_Λ 在网格 G 上取。检验时只用整数判定 N·min(r, D − r) ≥ D。

| N | 平面数 | δ_Λ > 0 | 大输入（\|x\|、\|y\| ≤ 10¹²） | 界边小输入 | 不安全 |
|---|---|---|---|---|---|
| 6（G = 120） | 3,000 | 3,000 | 60,000 全部安全 | 1,957,320 | **0** |
| 7（G = 168） | 1,500 | 1,500 | 30,000 全部安全 | 1,066,904 | **0** |

**这只是 TEST。** 样本是随机平面，不是 𝔅 的真实平面表；真实平面表要等 RESIDUAL-BEYOND-U32 的分支定义。

## 4 · 怎样算成功（议程第 2 问）

M2 首攻的验收，四项全部满足才算：
1. **平面表完备（PROOF）：** 列出 N = 6、dim L = 3 的全部平面 Λ（由 B1-7 的 H 与 L 定义导出），并证明 𝔅 的每个 u 都落在其中一张。
2. **余量证书（有限证书）：** 每张平面给一个有理点 P_Λ 与 δ_Λ > 0，整数可复核。
3. **例外表（有限证书）：** 每张平面 |x| + |y| < C_Λ/δ_Λ 的输入扣除 U32 与 (d) 后逐一出 (a, D)，用整数判定，等号合法。
4. **公式化出口：** 其余输入一律用 §2 步骤 3 的公式，不搜索。终止由「平面有限 × 每面例外有限」保证。

## 5 · 落空时交什么（议程第 3 问）

最可能出问题的是**某张平面的安全区 S_Λ 没有内点**（δ_Λ ≤ 0）：例如只剩孤立点或线段。T6 已证 S_Λ 非空，但没有保证它有内点。这时步骤 4 失效。

落空时交以下最小失败件：
- **该平面 (p, q)，附一份精确证书**，证明 max_{(θ, φ)} min_i ‖p_iθ + q_iφ‖ ≤ 1/N。这是一组线性规划的对偶证书，可独立复算。
- **S_Λ 的精确描述：** 列出其中的孤立点与线段。
- 判断：这张平面上的输入，其测地线要「正好穿过」这些点或线段，所以只有特定方向的 (x, y) 才能出证。这一部分标为 **GAP**，并定位到「PL2 步骤 2 的余量假设」。

随机样本裡 δ_Λ ≤ 0 的平面数是 0。但真实的平面表可能含有。

## 6 · 给中学生的一段话

- **敌人：** 五个跑者的速度挤在一张「平面」上，看起来有无穷多种速度组合，好像要一个一个查。
- **公式：** 每张平面只要找到一个「安全的好位置」，然后沿着跑者的路线，走到离这个好位置最近的那一点，那一刻就是答案。
- **为什么赢：** 速度越大，路线在格子上铺得越密，离好位置一定越近。所以只有很小的几个速度要单独检查，大的速度一条公式全包。

## 7 · 状态

| 项 | 状态 |
|---|---|
| PL2（δ_Λ > 0 ⟹ 显式安全时间与覆盖） | **PROOF**（本件 §2，待 A04 复核） |
| 「dim L = n − 2 ⟹ u 在秩 2 平面」 | **PROOF**，前提是 L 为 u 的整数关係格 |
| 随机平面检验 | TEST |
| N = 6、dim L = 3 平面表与 δ_Λ 证书 | OPEN（等原卡的分支定义） |
| 是否存在 δ_Λ ≤ 0 的真实平面 | OPEN |
| 秩三支（dim L = 2） | OPEN（第二攻） |

## 8 · 文件

| 文件 | 说明 |
|---|---|
| PT019-Q004-A02.md | 本报告 |
| pl2.py | PL2 的显式公式、网格余量点与整数检验 |
| pl2_N6.out、pl2_N7.out | §3 的输出 |

重跑：`python3 -I pl2.py 6 3000 4 120 20`、`python3 -I pl2.py 7 1500 5 168 20`，输出逐字相同（种子固定）。

R003a OPEN · TF-N OPEN · WEB OFF · 不上墙、不改台账

—— Opus · PT019-Q004-A02
```
END claude/PT019-Q004-A02.md

## 整表 SHA256SUMS

```
9971d6b20ed8b903dce41015efdd7ec355f625075121cded6612d3b2dd795fac  claude/PT019-Q071-A02-SRC.md
05242f69b2a96c3b6554c87caf4d3d3b21688f85abd283b0c279c72462087106  claude/PT019-Q045-A02.md
3376bdf09149d9e3f391c827af2df5596fd335f910ea8503733e4cff26703295  claude/PT019-Q043-A02.md
3b81bc3b1c1189dfd7427901af4fff01835e6b54535ab17e77a3df637dd07822  claude/PT019-Q040-A02.md
1d23b5c8bad976b1105e2350014e409fe5d32c5320cbc6008ab688cf48cfcc66  claude/PT019-Q030-A02-v3.md
0a28c2d750bc757d0a5a59edf039bc862f996edddfcef0ef04d900647971fd5c  claude/PT019-Q037-A02.md
0559cee7884ef4531a75a4fe5304f011ffb2e840b4f32c362ae8eeb569ecd614  claude/PT019-Q001-A02-v3.md
5370aed79cb5007f09f10141c705c4e839e0c6cc82e3df22c3d621ec5a39c12b  claude/PT019-Q016-A02.md
dac0573967a645a172b75a6ebf196e2edfc8a0b8bd095f26f81b2d1975a0dc14  claude/PT019-Q009-A02.md
10313ab2a3d6c08500096e07ff22030822ffae0e76ec6010b34014df7305c5b0  claude/PT019-Q006-A02.md
6cb225443f3c2f383ccde1d0280e9ff98f84ad740eaf9f8ec30d7a828f50ca6d  claude/PT019-Q004-A02.md
```

## 还原脚本（不属于 C1；不在上表内）

BEGIN tools/extract_src98.py | sha256 574bf6f622e6194be41572eaa31978e35b9a2c263b78323ead701672f0488df5 | bytes 1411 | final_newline 1
```text
"""PT019-Q098: extract a plain-text source archive PT019-Q0xx-A02-SRC.md back into files and check every SHA-256.
Format: a line 'BEGIN <path> | sha256 <hex> | bytes <n> | final_newline <0|1>', then a backtick fence line (3 or more backticks,
optionally followed by 'text'), the file body verbatim, a closing line of exactly the same backticks, then 'END <path>'.
usage: python3 -I extract_src98.py PT019-Q0xx-A02-SRC.md OUTDIR"""
import sys, os, hashlib, re
lines = open(sys.argv[1], encoding='utf-8').read().split('\n'); out = sys.argv[2]; i = 0; n_ok = 0
while i < len(lines):
    m = re.fullmatch(r'BEGIN (\S+) \| sha256 ([0-9a-f]{64}) \| bytes (\d+) \| final_newline ([01])', lines[i])
    if m:
        path, sha, nbytes, fnl = m.group(1), m.group(2), int(m.group(3)), m.group(4)
        fence = re.match(r'`{3,}', lines[i + 1]).group(0); j = i + 2
        while lines[j] != fence: j += 1
        body = '\n'.join(lines[i + 2:j]) + ('\n' if fnl == '1' else '')
        assert lines[j + 1] == 'END ' + path, ('END marker', path)
        data = body.encode('utf-8'); assert len(data) == nbytes, ('size', path)
        assert hashlib.sha256(data).hexdigest() == sha, ('SHA mismatch', path)
        p = os.path.join(out, path); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(data)
        n_ok += 1; i = j + 1
    i += 1
print('extracted and SHA-verified %d files into %s' % (n_ok, out))
```
END tools/extract_src98.py

终端公式（TF）OPEN · 关网（WEB OFF）· 不上墙、不改台账　—— Opus · PT019-CLEANUP-EXPORT-C1
