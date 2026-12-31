#!/usr/bin/env python3
"""verify_q017_a01.py — PT019-Q017-A01 自包含精确复跑脚本（Neon A01，纯 stdlib）
采纳 Hesper Q010-A03 整型修正 (-1 if y % 2 else 1) 并统一 11 栏证人输出格式。
依赖冻结件：tfn_sr.py v1.1 (sha 548ef333...)、b14_rank2_boundary_v12.py (sha 45e0ceb3...)
用法：python3 -I -S -B verify_q017_a01.py --src-dir . --report PT019-Q017-A01.md --tsv q017_piece2_99.tsv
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
EXP_KEY = (3, -1, -1, -1, 2, -1, -2, 1, -1, 1)
CW = {y: (-1 if y % 2 else 1) * math.comb(8, 4 - y) for y in range(-4, 5)}
CW_LIST = [(y, CW[y]) for y in range(-4, 5)]
EXP_II_A = {(7, 12), (8, 11), (9, 10), (9, 11), (10, 11)}
EXP_II_B = {(6, 13)}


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
    """Exact Fraction mu_ij for N=6, k=4 (pure-int CW weights, 2+2 MITM)."""
    d = u[i] + u[j]
    v0, v1, v2, v3 = [u[l] for l in range(5) if l != j]
    d1, d2 = {}, {}
    for y0, w0 in CW_LIST:
        r0 = y0 * v0
        for y1, w1 in CW_LIST:
            r = (r0 + y1 * v1) % d
            d1[r] = d1.get(r, 0) + w0 * w1
    for y2, w2 in CW_LIST:
        r2 = y2 * v2
        for y3, w3 in CW_LIST:
            r = (r2 + y3 * v3) % d
            d2[r] = d2.get(r, 0) + w2 * w3
    num = sum(w * d2.get((-r) % d, 0) for r, w in d1.items())
    return Fraction(num, 256 ** 4)


def exact_phi(mults, d=None):
    """Exact Fraction Phi_{m0,m1,m2,m3}(d); if d is None, exact continuous integral (sum == 0)."""
    m0, m1, m2, m3 = mults
    d1, d2 = {}, {}
    for y0, w0 in CW_LIST:
        r0 = y0 * m0
        for y1, w1 in CW_LIST:
            r = (r0 + y1 * m1) % d if d is not None else (r0 + y1 * m1)
            d1[r] = d1.get(r, 0) + w0 * w1
    for y2, w2 in CW_LIST:
        r2 = y2 * m2
        for y3, w3 in CW_LIST:
            r = (r2 + y3 * m3) % d if d is not None else (r2 + y3 * m3)
            d2[r] = d2.get(r, 0) + w2 * w3
    if d is None:
        num = sum(w * d2.get(-r, 0) for r, w in d1.items())
    else:
        num = sum(w * d2.get((-r) % d, 0) for r, w in d1.items())
    return Fraction(num, 256 ** 4)


def lift_L_unique(u, H=4):
    """Exact B1-7 v1.1 §4.1 lifting for pairs (i, 5), i=0..3."""
    u0, u1, u2, u3, u4 = u
    ds = (u0 + u4, u1 + u4, u2 + u4, u3 + u4)
    rng = range(-H, H + 1)
    uniq = set()
    for y0 in rng:
        s0 = y0 * u0
        for y1 in rng:
            s1 = s0 + y1 * u1
            for y2 in rng:
                s2 = s1 + y2 * u2
                for y3 in rng:
                    s_val = s2 + y3 * u3
                    for i in range(4):
                        d = ds[i]
                        if s_val % d == 0:
                            q = s_val // d
                            h0, h1, h2, h3, h4 = y0, y1, y2, y3, -q
                            if i == 0:
                                h0 -= q
                            elif i == 1:
                                h1 -= q
                            elif i == 2:
                                h2 -= q
                            else:
                                h3 -= q
                            if h0 or h1 or h2 or h3 or h4:
                                uniq.add((h0, h1, h2, h3, h4))
    return sorted(uniq, key=lambda v: (max(abs(c) for c in v), v))


def rref_rank_and_basis(vecs):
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
    raw = []
    for cols in itertools.combinations(range(5), 3):
        sub = [[basis3[r][c] for c in cols] for r in range(3)]
        raw.append(det3(sub))
    g = gcd_list(raw)
    norm = [v // g for v in raw]
    if next(v for v in norm if v != 0) < 0:
        norm = [-v for v in norm]
    return tuple(norm)


def lr2_sq_readout(s, p, theta, rho):
    """Exact S91 §2 / Ruling 54 readout with safe s == 1 handling."""
    assert math.gcd(s, p) == 1
    assert 2 * rho * (abs(s) + abs(p)) > 1
    y0, x0 = theta
    f0 = p * y0 - s * x0
    fl = math.floor(f0)
    k = fl if (f0 - fl) <= Fraction(1, 2) else fl + 1
    tau = (k - f0) / (s + p)
    assert abs(tau) < rho
    ys, xs = y0 + tau, x0 - tau
    assert p * ys - s * xs == k
    m = 0 if s == 1 else (-k * pow(p, -1, s)) % s
    t = (ys + m) / s
    assert 0 < t < 1
    return t


def witness_margin(u, t, N=6):
    a, D = t.numerator, t.denominator
    assert 0 < a < D
    margins = [N * min((a * v) % D, D - (a * v) % D) - D for v in u]
    return min(margins), margins


def format_row(s, p, u, dim_l, e_ok, neg_d_ok, in_b, branch, t, mm):
    u_str = "(" + ",".join(map(str, u)) + ")"
    return "\t".join([
        str(s), str(p), u_str, str(u[4]), str(dim_l),
        "1" if e_ok else "0", "1" if neg_d_ok else "0", "1" if in_b else "0",
        branch, f"{t.numerator}/{t.denominator}", str(mm),
    ])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src-dir", default=".")
    ap.add_argument("--report", default="PT019-Q017-A01.md")
    ap.add_argument("--tsv", default="q017_piece2_99.tsv")
    args = ap.parse_args()

    src_dir = os.path.abspath(args.src_dir)
    tfn_path = os.path.join(src_dir, "tfn_sr.py")
    b14_path = os.path.join(src_dir, "b14_rank2_boundary_v12.py")
    sha_tfn = sha256_file(tfn_path)
    sha_b14 = sha256_file(b14_path)
    assert sha_tfn.startswith("548ef333"), f"tfn_sr.py sha mismatch: {sha_tfn}"
    assert sha_b14.startswith("45e0ceb3"), f"b14 sha mismatch: {sha_b14}"

    sys.path.insert(0, src_dir)
    import tfn_sr
    import b14_rank2_boundary_v12 as b14

    # 1. Re-verify LR2-SQ parameters from frozen B1-14 script
    kind, info = b14.analyze_omega_2d(A_ROWS, 6)
    assert kind == "LR2-SQ" and info["eta"] == Fraction(1, 12)
    assert info["theta"] == (Fraction(1, 4), Fraction(1, 4))
    assert info["rho"] == Fraction(1, 36) and info["T"] == 18
    theta, rho = info["theta"], info["rho"]
    print(f"[1] LR2-SQ FROZEN CHECK PASS: theta={theta}, rho={rho}, T={info['T']} (||x||_1 >= 19 strict)")

    # 2. Exact Piece-I constants & Phi table on Piece-II d-values
    k_sharp = tfn_sr.k_sharp(6)
    r6_4 = tfn_sr.r_bound(6) ** 4
    assert k_sharp == 4
    I_15 = Fraction(455, 2 ** 23)
    I_45 = Fraction(945, 2 ** 30)
    I_1235 = exact_phi((1, 2, 3, 5), d=None)
    I_1234 = exact_phi((1, 2, 3, 4), d=None)
    assert all(val < Fraction(1, 256) < r6_4 for val in (I_15, I_45, I_1235, I_1234))
    print(f"[2] PIECE-I CONSTANTS PASS (all < 1/256 < r6^4):")
    print(f"    I_15=I_24 = {I_15.numerator}/{I_15.denominator} (~{float(I_15):.6e})")
    print(f"    I_45      = {I_45.numerator}/{I_45.denominator} (~{float(I_45):.6e})")
    print(f"    I_1235    = {I_1235.numerator}/{I_1235.denominator} (~{float(I_1235):.6e})")
    print(f"    I_1234    = {I_1234.numerator}/{I_1234.denominator} (~{float(I_1234):.6e})")

    max_phi_1235 = max(exact_phi((1, 2, 3, 5), d=d) for d in range(21, 45))
    max_phi_1234 = max(exact_phi((1, 2, 3, 4), d=d) for d in (39, 40))
    assert max_phi_1235 < r6_4 and max_phi_1234 < r6_4
    print(f"    Phi_1235(21..44) max = {float(max_phi_1235):.6e} < r6^4 ; Phi_1234(39,40) max = {float(max_phi_1234):.6e} < r6^4")

    # 3. Exhaustive Piece II enumeration (dual loop order)
    enum1 = [
        (s, p)
        for s in range(1, 62)
        for p in range(max(s + 1, 19 - s), 45 - 3 * s)
        if math.gcd(s, p) == 1
    ]
    enum2 = [
        (s, p)
        for p in range(10, 42)
        for s in range(max(1, 19 - p), min(p, (44 - p) // 3 + 1))
        if math.gcd(s, p) == 1
    ]
    assert len(enum1) == 99 and set(enum1) == set(enum2)

    header = "s\tp\tu\tu5\tdimL\tE_ok\tneg_d_ok\tin_B\tbranch\ta/D\tmin_margin"
    rows_out = [header]
    cnt_iia = cnt_iib = cnt_iic = 0
    for s, p in sorted(enum1):
        u = tuple(al * s + be * p for al, be in A_ROWS)
        e_ok = all(
            tfn_sr.has_relation(*tfn_sr.fold(list(u), i, j)[::-1], k_sharp)
            for i in range(5) for j in range(i + 1, 5)
        )
        mus = {(i + 1, j + 1): exact_mu_pair(u, i, j) for i in range(5) for j in range(i + 1, 5)}
        neg_d_ok = all(mu < r6_4 for mu in mus.values())
        assert e_ok and neg_d_ok
        assert mus[(1, 2)] == 0 and mus[(1, 3)] == 0 and mus[(2, 3)] == 0
        assert mus[(1, 5)] == I_15 and mus[(2, 4)] == I_15 and mus[(4, 5)] == I_45
        assert mus[(3, 5)] == I_1234
        assert mus[(1, 4)] == exact_phi((1, 2, 3, 5), d=3 * s + p)
        assert mus[(2, 5)] == exact_phi((1, 2, 3, 5), d=s + 3 * p)
        assert mus[(3, 4)] == exact_phi((1, 2, 3, 4), d=3 * s + 2 * p)

        recs = lift_L_unique(u, H=4)
        dim_l, basis = rref_rank_and_basis(recs)
        t = lr2_sq_readout(s, p, theta, rho)
        mm, _ = witness_margin(u, t, N=6)
        assert mm > 0

        if (s, p) in EXP_II_A:
            assert dim_l == 4 and u[4] <= 32
            branch, in_b = "PIECE_IIa_DIM4_U32_LR2SQ", False
            cnt_iia += 1
        elif (s, p) in EXP_II_B:
            assert dim_l == 3 and plucker_key_3of5(basis) == EXP_KEY and u[4] == 32
            branch, in_b = "PIECE_IIb_U32EQ_LR2SQ", False
            cnt_iib += 1
        else:
            assert dim_l == 3 and plucker_key_3of5(basis) == EXP_KEY and u[4] >= 33
            branch, in_b = "PIECE_IIc_LR2SQ", True
            cnt_iic += 1
        rows_out.append(format_row(s, p, u, dim_l, e_ok, neg_d_ok, in_b, branch, t, mm))

    assert (cnt_iia, cnt_iib, cnt_iic) == (5, 1, 93)
    with open(args.tsv, "w", encoding="utf-8") as f:
        f.write("\n".join(rows_out) + "\n")
    print(f"[3] PIECE-II EXHAUSTIVE CHECK PASS: total=99 (IIa={cnt_iia}, IIb={cnt_iib}, IIc={cnt_iic}), witness_bad=0, wrote {args.tsv}")

    # 4. Piece-I boundary & all-parity spot check (s odd, s=2 mod 4, s=0 mod 4, up to s=61 and p=5003)
    piece1_samples = [
        (1, 42), (1, 43), (1, 1000),
        (2, 39), (2, 41), (2, 1001),
        (3, 37), (4, 33), (4, 35), (4, 1003),
        (5, 31), (6, 29), (8, 21), (10, 17),
        (11, 12), (12, 13), (20, 21), (31, 64), (60, 61), (61, 62), (61, 5003),
    ]
    for s, p in piece1_samples:
        assert 1 <= s < 62 and s < p and math.gcd(s, p) == 1 and s + p >= 19 and 3 * s + p >= 45
        u = tuple(al * s + be * p for al, be in A_ROWS)
        assert u[4] >= 35
        e_ok = all(
            tfn_sr.has_relation(*tfn_sr.fold(list(u), i, j)[::-1], k_sharp)
            for i in range(5) for j in range(i + 1, 5)
        )
        mus = {(i + 1, j + 1): exact_mu_pair(u, i, j) for i in range(5) for j in range(i + 1, 5)}
        assert e_ok
        assert mus[(1, 2)] == 0 and mus[(1, 3)] == 0 and mus[(2, 3)] == 0
        assert mus[(1, 5)] == I_15 and mus[(2, 4)] == I_15 and mus[(4, 5)] == I_45
        assert mus[(1, 4)] == I_1235 and mus[(2, 5)] == I_1235
        assert mus[(3, 4)] == I_1234 and mus[(3, 5)] == I_1234
        recs = lift_L_unique(u, H=4)
        dim_l, basis = rref_rank_and_basis(recs)
        assert dim_l == 3 and plucker_key_3of5(basis) == EXP_KEY
        t = lr2_sq_readout(s, p, theta, rho)
        mm, _ = witness_margin(u, t, N=6)
        assert mm > 0
    print(f"[4] PIECE-I BOUNDARY & PARITY SPOT-CHECK PASS: {len(piece1_samples)}/{len(piece1_samples)} exact constant-mu + dimL=3 + strict LR2-SQ")

    # 5. Print SHA256SUMS block
    print("\n# SHA256SUMS")
    for path in (args.report, __file__, args.tsv, tfn_path, b14_path):
        if path and os.path.exists(path):
            print(f"{sha256_file(path)}  {os.path.basename(path)}")
    print("\nALL Q017 CHECKS PASSED.")


if __name__ == "__main__":
    main()
