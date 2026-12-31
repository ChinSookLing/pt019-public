#!/usr/bin/env python3
"""verify_q010_a01.py — PT019-Q010-A01 自包含精确复跑脚本（Neon A01，纯 stdlib）
依赖冻结件：tfn_sr.py v1.1 (sha 548ef333...)、b14_rank2_boundary_v12.py (sha 45e0ceb3...)
用法：python3 -I -S -B verify_q010_a01.py [--src-dir DIR] [--report PT019-Q010-A01.md]
"""
import argparse
import functools
import hashlib
import itertools
import math
import os
import sys
from fractions import Fraction

A_ROWS = [(1, 0), (0, 1), (1, 1), (2, 1), (1, 2)]
SEED_X = (67, 101)
SEED_U = (67, 101, 168, 235, 269)
Q006_KEY = (9, -1, -3, -2, 3, -1, -3, 0, -1, 1)
EXP_KEY = (3, -1, -1, -1, 2, -1, -2, 1, -1, 1)


def sha256_file(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def gcd_list(vals):
    return functools.reduce(math.gcd, (abs(v) for v in vals), 0)


def det3(m):
    return (
        m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
        - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
        + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0])
    )


def exact_mu_pair(u, i, j):
    """Exact Fraction mu_ij for N=6, k=4 (4 original factors l != j) via 2+2 MITM."""
    d = u[i] + u[j]
    vs = [u[l] for l in range(len(u)) if l != j]
    assert len(vs) == 4
    cw = {y: (-1 if y % 2 else 1) * math.comb(8, 4 - y) for y in range(-4, 5)}
    d1, d2 = {}, {}
    for y0 in range(-4, 5):
        w0 = cw[y0]
        r0 = y0 * vs[0]
        for y1 in range(-4, 5):
            r = (r0 + y1 * vs[1]) % d
            d1[r] = d1.get(r, 0) + w0 * cw[y1]
    for y2 in range(-4, 5):
        w2 = cw[y2]
        r2 = y2 * vs[2]
        for y3 in range(-4, 5):
            r = (r2 + y3 * vs[3]) % d
            d2[r] = d2.get(r, 0) + w2 * cw[y3]
    num = sum(w1 * d2.get((-r1) % d, 0) for r1, w1 in d1.items())
    return Fraction(num, 256 ** 4)


def find_short_witness(rows, d, k=4):
    """Explicit nonzero h in [-k, k]^len(rows) with h.rows == 0 (mod d)."""
    if 0 in rows:
        return tuple(1 if r == 0 else 0 for r in rows)
    n = len(rows)
    for lim in (1, 2, k):
        for h in itertools.product(range(-lim, lim + 1), repeat=n):
            if any(h) and sum(c * r for c, r in zip(h, rows)) % d == 0:
                return h
    return None


def lift_L_vectors(u, H=4):
    """Exact B1-7 v1.1 §4.1 lifting for pairs (i, 5), i=0..3."""
    all_recs = []
    per_pair = []
    for i in range(4):
        d = u[i] + u[4]
        cnt = 0
        for y in itertools.product(range(-H, H + 1), repeat=4):
            s_val = y[0] * u[0] + y[1] * u[1] + y[2] * u[2] + y[3] * u[3]
            if s_val % d != 0:
                continue
            q = s_val // d
            h = [y[0], y[1], y[2], y[3], -q]
            h[i] -= q
            if any(h):
                assert sum(a * b for a, b in zip(h, u)) == 0
                all_recs.append(tuple(h))
                cnt += 1
        per_pair.append((i + 1, 5, cnt))
    return per_pair, all_recs


def rref_basis_and_rank(vecs, dim=5):
    """Exact rational Gaussian elimination; returns (rank, independent_orig_rows)."""
    pivots = []
    basis_orig = []
    for v in vecs:
        row = [Fraction(c) for c in v]
        for pcol, prow in pivots:
            fac = row[pcol]
            if fac != 0:
                row = [a - fac * b for a, b in zip(row, prow)]
        pcol = next((idx for idx, val in enumerate(row) if val != 0), None)
        if pcol is not None:
            inv = Fraction(1) / row[pcol]
            row = [val * inv for val in row]
            pivots.append((pcol, row))
            basis_orig.append(v)
    return len(basis_orig), basis_orig


def plucker_key_3of5(basis3):
    assert len(basis3) == 3
    raw = []
    for cols in itertools.combinations(range(5), 3):
        sub = [[basis3[r][c] for c in cols] for r in range(3)]
        raw.append(det3(sub))
    g = gcd_list(raw)
    assert g > 0
    norm = [v // g for v in raw]
    first_nz = next(v for v in norm if v != 0)
    if first_nz < 0:
        norm = [-v for v in norm]
    return tuple(norm)


def lr2_sq_readout(s, p, theta, rho):
    """Exact S91 §2 / Ruling 54 readout."""
    assert math.gcd(s, p) == 1
    assert 2 * rho * (abs(s) + abs(p)) > 1
    y0, x0 = theta
    f0 = p * y0 - s * x0
    fl = math.floor(f0)
    k = fl if (f0 - fl) <= Fraction(1, 2) else fl + 1
    tau = (k - f0) / (s + p)
    assert abs(tau) <= rho
    ys, xs = y0 + tau, x0 - tau
    assert p * ys - s * xs == k
    m = (-k * pow(p, -1, s)) % s
    t = (ys + m) / s
    return k, tau, (ys, xs), m, t


def ok_closed(u, N, a, D):
    if not (0 < a < D):
        return False, -D
    margins = [N * min((a * v) % D, D - (a * v) % D) - D for v in u]
    return min(margins) >= 0, min(margins)


def find_closed_witness(u, N=6):
    # First try pair sums (matching Q006/Q007 style), then small D fallback
    for i in range(len(u)):
        for j in range(i + 1, len(u)):
            D = u[i] + u[j]
            for a in range(1, D):
                ok, mm = ok_closed(u, N, a, D)
                if ok:
                    return (a, D), mm, f"pair({i+1},{j+1})"
    for D in range(2, 200):
        for a in range(1, D):
            ok, mm = ok_closed(u, N, a, D)
            if ok:
                return (a, D), mm, "small_D"
    return None, None, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src-dir", default=".")
    ap.add_argument("--report", default=None)
    args = ap.parse_args()

    src_dir = os.path.abspath(args.src_dir)
    tfn_path = os.path.join(src_dir, "tfn_sr.py")
    b14_path = os.path.join(src_dir, "b14_rank2_boundary_v12.py")
    sha_tfn = sha256_file(tfn_path)
    sha_b14 = sha256_file(b14_path)
    print(f"SHA256 tfn_sr.py                 = {sha_tfn}")
    print(f"SHA256 b14_rank2_boundary_v12.py = {sha_b14}")
    print(f"SHA256 verify_q010_a01.py        = {sha256_file(__file__)}")
    if args.report and os.path.exists(args.report):
        print(f"SHA256 {os.path.basename(args.report):25s} = {sha256_file(args.report)}")
    assert sha_tfn.startswith("548ef333"), f"unexpected tfn_sr.py sha: {sha_tfn}"
    assert sha_b14.startswith("45e0ceb3"), f"unexpected b14 sha: {sha_b14}"

    sys.path.insert(0, src_dir)
    import tfn_sr
    import b14_rank2_boundary_v12 as b14

    # 1. Basis saturation, pairwise non-parallel, seed check
    minors2 = [
        A_ROWS[i][0] * A_ROWS[j][1] - A_ROWS[i][1] * A_ROWS[j][0]
        for i, j in itertools.combinations(range(5), 2)
    ]
    assert all(m != 0 for m in minors2), "parallel rows found!"
    assert gcd_list(minors2) == 1, "basis not saturated!"
    u_calc = tuple(a * SEED_X[0] + b * SEED_X[1] for a, b in A_ROWS)
    assert u_calc == SEED_U
    assert all(SEED_U[i] < SEED_U[i + 1] for i in range(4))
    assert gcd_list(SEED_U) == 1 and SEED_U[4] > 32
    print(f"\n[1] BASIS & SEED PASS: u={SEED_U}, gcd=1, u5={SEED_U[4]}>32, pairwise_nonparallel=True, minors2={minors2}")

    # 2. Ten pairs E(u) and exact (d)
    k_sharp = tfn_sr.k_sharp(6)
    r6 = tfn_sr.r_bound(6)
    r6_4 = r6 ** 4
    assert k_sharp == 4
    print(f"\n[2] E(u) & EXACT (d) (k_sharp={k_sharp}, r6^4 ~= {float(r6_4):.10f}):")
    mus = {}
    for i in range(5):
        for j in range(i + 1, 5):
            d, rows = tfn_sr.fold(list(SEED_U), i, j)
            has_rel = tfn_sr.has_relation(rows, d, k_sharp)
            wit = find_short_witness(rows, d, k_sharp)
            assert has_rel and wit is not None
            mu = exact_mu_pair(SEED_U, i, j)
            mus[(i + 1, j + 1)] = mu
            assert mu < r6_4, f"(d) passed on pair ({i+1},{j+1})!"
            print(
                f"  pair=({i+1},{j+1}) d={d:3d} rows={rows} h={wit} "
                f"mu={mu.numerator}/{mu.denominator} (~{float(mu):.3e}) delta<0=True"
            )
    assert mus[(1, 2)] == 0 and mus[(1, 3)] == 0 and mus[(2, 3)] == 0
    assert mus[(1, 5)] == Fraction(455, 2 ** 23) and mus[(2, 4)] == Fraction(455, 2 ** 23)
    assert mus[(4, 5)] == Fraction(945, 2 ** 30)
    assert mus[(1, 4)] == mus[(2, 5)] and mus[(3, 4)] == mus[(3, 5)]
    print("  ALL 10 PAIRS E(u)=PASS, ALL 10 PAIRS (d)=FAIL (exact analytical predictions MATCH)")

    # 3. Exact dim L(u) = 3 and Plucker key
    per_pair, all_recs = lift_L_vectors(SEED_U, H=4)
    uniq_recs = sorted(set(all_recs), key=lambda v: (max(abs(c) for c in v), v))
    rank, basis3 = rref_basis_and_rank(uniq_recs, dim=5)
    max_h = max(max(abs(c) for c in v) for v in uniq_recs)
    assert rank == 3 and max_h <= 19
    for h in uniq_recs:
        assert sum(h[r] * A_ROWS[r][0] for r in range(5)) == 0
        assert sum(h[r] * A_ROWS[r][1] for r in range(5)) == 0
    key = plucker_key_3of5(basis3)
    assert key == EXP_KEY and key != Q006_KEY
    print(
        f"\n[3] DIM L & KEY PASS: per_pair={per_pair} total_recs={len(all_recs)} "
        f"unique={len(uniq_recs)} max_height={max_h} rank={rank} key={key} (!= Q006)"
    )

    # 4. Exact 2D margin via frozen b14_rank2_boundary_v12.py
    kind, info = b14.analyze_omega_2d(A_ROWS, 6)
    assert kind == "LR2-SQ"
    assert info["eta"] == Fraction(1, 12)
    assert info["theta"] == (Fraction(1, 4), Fraction(1, 4))
    assert info["rho"] == Fraction(1, 36)
    assert info["T"] == 18
    theta, rho = info["theta"], info["rho"]
    for al, be in A_ROWS:
        val = al * theta[0] + be * theta[1]
        frac = val - math.floor(val)
        dist = min(frac, 1 - frac)
        assert rho * (abs(al) + abs(be)) <= dist - Fraction(1, 6)
    print(f"\n[4] MARGIN PASS: kind={kind} eta={info['eta']} theta={theta} rho={rho} T={info['T']}")

    # 5. LR2-SQ readout on seed
    k_val, tau, th_s, m_val, t_val = lr2_sq_readout(SEED_X[0], SEED_X[1], theta, rho)
    assert t_val == Fraction(257, 336)
    a, D = t_val.numerator, t_val.denominator
    margins = [6 * min((a * v) % D, D - (a * v) % D) - D for v in SEED_U]
    assert all(mg > 0 for mg in margins) and margins == [162, 174, 672, 174, 162]
    print(
        f"\n[5] READOUT PASS: k={k_val} tau={tau} theta*={th_s} m={m_val} "
        f"t={a}/{D} margins={margins} min_margin={min(margins)}"
    )

    # 6. Complete below-threshold finite exception set ||x||_1 <= 18 (dual loop order)
    T_lim = info["T"]
    enum1 = []
    for s in range(1, T_lim):
        for p in range(1, T_lim - s + 1):
            if math.gcd(s, p) == 1:
                enum1.append((s, p))
    enum2 = []
    for p in range(1, T_lim):
        for s in range(1, T_lim - p + 1):
            if math.gcd(s, p) == 1:
                enum2.append((s, p))
    assert set(enum1) == set(enum2)

    formal, dup, u32_in, u32_out = [], [], 0, []
    for s, p in enum1:
        u_cur = tuple(sorted(al * s + be * p for al, be in A_ROWS))
        wit, mm, src = find_closed_witness(u_cur, N=6)
        assert wit is not None and mm >= 0, f"NO WITNESS for {(s, p)} -> {u_cur}"
        rec = (s, p, u_cur, wit, mm, src)
        if len(set(u_cur)) == 5:
            formal.append(rec)
            if u_cur[-1] <= 32:
                u32_in += 1
            else:
                u32_out.append(rec)
        else:
            dup.append(rec)

    uniq_formal_u = sorted({r[2] for r in formal})
    assert len(formal) == 100 and len(dup) == 1 and len(uniq_formal_u) == 50
    print(
        f"\n[6] FINITE TABLE PASS (||x||_1 <= {T_lim}): total_prim={len(enum1)} "
        f"formal={len(formal)} (unique_sorted={len(uniq_formal_u)}, u5<=32_formal={u32_in}, "
        f"u5>32_formal={len(u32_out)}) dup={len(dup)} witness_bad=0"
    )
    print("  U32-outside finite formal members:")
    for r in u32_out:
        print(f"    x=({r[0]},{r[1]}) u={r[2]} t={r[3][0]}/{r[3][1]} min_margin={r[4]} ({r[5]})")
    print(f"  Duplicate-speed record: x=({dup[0][0]},{dup[0][1]}) u={dup[0][2]} t={dup[0][3][0]}/{dup[0][3][1]} min_margin={dup[0][4]}")

    # 7. Family reachability TEST (first 30 coprime pairs with 62 <= s < p <= 120)
    tested = reached = 0
    for s in range(62, 120):
        for p in range(s + 1, 121):
            if math.gcd(s, p) != 1:
                continue
            u_t = tuple(al * s + be * p for al, be in A_ROWS)
            e_ok = all(
                tfn_sr.has_relation(*tfn_sr.fold(list(u_t), i, j)[::-1], k_sharp)
                for i in range(5) for j in range(i + 1, 5)
            )
            d_fail = all(exact_mu_pair(u_t, i, j) <= r6_4 for i in range(5) for j in range(i + 1, 5))
            _, recs_t = lift_L_vectors(u_t, H=4)
            rk_t, _ = rref_basis_and_rank(sorted(set(recs_t)), dim=5)
            tested += 1
            if e_ok and d_fail and rk_t == 3:
                reached += 1
            if tested >= 30:
                break
        if tested >= 30:
            break
    print(f"\n[7] REACHABILITY TEST (62<=s<p<=120): {reached}/{tested} in B (E & neg(d) & dim L=3 & u5>32)")
    print("\nALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
