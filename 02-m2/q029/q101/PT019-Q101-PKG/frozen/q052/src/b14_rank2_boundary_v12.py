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
