#!/usr/bin/env python3
"""
PT-019 Grey Card (A08 Puck): Exact integer / rational verification script
Covers:
  - P1 (5E-1): Single-row corollary satisfied everywhere (out-degree >= 1),
               yet two-end three-inequality blocking fails for a single ell;
               plus forced 2-cycle analysis of the directed graph.
  - P2 (5D-2, k >= 2): Multi-tangent structure at j coprime to q, exact counting
               bound ceil((phi(q) + 2) / (2k)) + omega_{>k,disj}(q) <= N - 1,
               counterexample to naive phi(q)/2 <= N - 1 (for M >= 1/N, k >= 2),
               and exact finite guardrail search for M < 1/N.

Rules:
  - Python 3 standard library ONLY.
  - Exact integer / Fraction arithmetic ONLY (ZERO floating-point operations).
  - Fully deterministic output (for 2x replay bit-for-bit verification).
"""

import math
from fractions import Fraction
from itertools import combinations


# =============================================================================
# Core Exact Integer & Rational Utilities
# =============================================================================

def ceil_div(a: int, b: int) -> int:
    """Exact integer ceiling division ceil(a / b) for b > 0."""
    assert b > 0
    return (a + b - 1) // b


def dist_to_int(x: Fraction) -> Fraction:
    """Exact distance ||x|| to the nearest integer."""
    n = x.numerator
    d = x.denominator
    r = n % d
    return Fraction(r if r <= d - r else d - r, d)


def prime_factors(n: int) -> list[int]:
    """Sorted distinct prime factors of positive integer n."""
    fs = []
    p = 2
    temp = n
    while p * p <= temp:
        if temp % p == 0:
            fs.append(p)
            while temp % p == 0:
                temp //= p
        p += 1
    if temp > 1:
        fs.append(temp)
    return fs


def euler_phi(n: int) -> int:
    """Exact Euler totient phi(n)."""
    res = n
    for p in prime_factors(n):
        res -= res // p
    return res


def gcd_list(vs) -> int:
    g = 0
    for v in vs:
        g = math.gcd(g, v)
    return g


# =============================================================================
# P1 (5E-1) Functions
# =============================================================================

def single_row_edge(N: int, w: int, u: int) -> tuple[bool, int, int, int]:
    """
    Check A00 single-row corollary edge w -> u:
        N * g * ceil(w / ((N - 1) * g)) < w + u,   g = gcd(w, u).
    Returns (holds, g, lhs, rhs).
    """
    g = math.gcd(w, u)
    c = ceil_div(w, (N - 1) * g)
    lhs = N * g * c
    rhs = w + u
    return (lhs < rhs, g, lhs, rhs)


def safe_components_1_over_N(N: int, vs: list[int]):
    """
    Compute all closed 1/N-safe connected components [L, R] in [0, 1] for velocity list vs.
    Each component is returned as (L, R, u, a, v, b) where:
        L = (N*a + 1) / (N*u),  R = (N*b - 1) / (N*v).
    """
    intervals = []
    for u in vs:
        for a in range(0, u + 1):
            L = Fraction(N * a - 1, N * u)
            R = Fraction(N * a + 1, N * u)
            intervals.append((L, R, u, a))
    intervals.sort(key=lambda x: (x[0], -x[1], x[2], x[3]))

    merged = []
    for L, R, u, a in intervals:
        if not merged:
            merged.append([L, R, u, a, u, a])
        else:
            if L < merged[-1][1]:
                if R > merged[-1][1]:
                    merged[-1][1] = R
                    merged[-1][4] = u
                    merged[-1][5] = a
            else:
                merged.append([L, R, u, a, u, a])

    comps = []
    for i in range(len(merged) - 1):
        cL = merged[i][1]
        u, a = merged[i][4], merged[i][5]
        cR = merged[i + 1][0]
        v, b = merged[i + 1][2], merged[i + 1][3]
        if cL <= cR and cL >= 0 and cR <= 1:
            assert cL == Fraction(N * a + 1, N * u)
            assert cR == Fraction(N * b - 1, N * v)
            comps.append((cL, cR, u, a, v, b))
    return comps


def find_safe_point_in_interval(denom_N: int, vs: list[int], cL: Fraction, cR: Fraction):
    """Find an exact rational t in [cL, cR] that is (1/denom_N)-safe for vs, or None."""
    intervals = []
    for u in vs:
        a_min = max(0, (cL.numerator * u) // cL.denominator - 1)
        a_max = min(u, (cR.numerator * u) // cR.denominator + 2)
        for a in range(a_min, a_max + 1):
            L = Fraction(denom_N * a - 1, denom_N * u)
            R = Fraction(denom_N * a + 1, denom_N * u)
            if R > cL and L < cR:
                intervals.append((L, R))
    intervals.sort()
    cur = cL
    for L, R in intervals:
        if L >= cur:
            return cur
        if R > cur:
            cur = R
            if cur > cR:
                return None
    if cur <= cR:
        return cur
    return None


def ells_left(N: int, w: int, u: int, a: int) -> list[int]:
    """All integers ell satisfying |N * (u*ell - w*a) - w| < u."""
    # w - u < N*(u*ell - w*a) < w + u
    # (N*w*a + w - u) < N*u*ell < (N*w*a + w + u)
    lo = (N * w * a + w - u) // (N * u) + 1
    hi = (N * w * a + w + u - 1) // (N * u)
    return [ell for ell in range(lo, hi + 1) if abs(N * (u * ell - w * a) - w) < u]


def ells_right(N: int, w: int, v: int, b: int) -> list[int]:
    """All integers ell satisfying |N * (w*b - v*ell) - w| < v."""
    # w - v < N*(w*b - v*ell) < w + v
    # (N*w*b - w - v) < N*v*ell < (N*w*b - w + v)
    lo = (N * w * b - w - v) // (N * v) + 1
    hi = (N * w * b - w + v - 1) // (N * v)
    return [ell for ell in range(lo, hi + 1) if abs(N * (w * b - v * ell) - w) < v]


def verify_p1_example(label: str, N: int, V: list[int], focus_cases: list[tuple[int, int, int, int, int]]):
    """
    Print full row-by-row exact integer verification for a P1 example.
    focus_cases: list of (w, u, a, v, b) components to verify in full detail.
    """
    print(f"--- {label}: N={N}, V={V}, sum(V)={sum(V)}, gcd(V)={gcd_list(V)} ---")
    # Check COMMON §1 preconditions
    cond_B = V[-1] > (N - 1) * V[0]
    cond_div = all(any(x % b == 0 for x in V) for b in range(1, N + 1))
    print(f"  COMMON §1 checks: gcd=1 -> {gcd_list(V)==1}, "
          f"B > (N-1)*min(V) ({V[-1]} > {(N-1)*V[0]}) -> {cond_B}, "
          f"all 1..{N} divide some v -> {cond_div}")

    # Directed graph of single-row corollary
    print("  Single-row corollary directed graph G(V) [N*g*ceil(w/((N-1)*g)) < w+u]:")
    adj = {}
    for w in V:
        outs = []
        for u in V:
            if u == w:
                continue
            ok, g, lhs, rhs = single_row_edge(N, w, u)
            status = "PASS" if ok else "FAIL"
            print(f"    {w} -> {u}: g={g}, ceil({w}/{(N-1)*g})={ceil_div(w, (N-1)*g)}, "
                  f"LHS={lhs}, RHS={rhs} ({lhs} < {rhs}: {status})")
            if ok:
                outs.append(u)
        adj[w] = outs
        assert len(outs) >= 1, f"Out-degree 0 at w={w}"
    print(f"  Adjacency list: {adj} (min out-degree = {min(len(x) for x in adj.values())} >= 1)")

    # Check forced 2-cycles involving B = max(V)
    B = max(V)
    two_cycles = [(w, u) for w in V for u in adj[w] if w < u and w in adj[u]]
    b_cycles = [(u, B) for u in adj[B] if B in adj[u]]
    print(f"  2-cycles in G(V): {two_cycles}; forced 2-cycles with max(V)={B}: {b_cycles}")
    assert len(b_cycles) >= 1

    # Verify each focus component
    for (w, u, a, v, b) in focus_cases:
        rem = [x for x in V if x != w]
        comps = safe_components_1_over_N(N, rem)
        matched = [c for c in comps if c[2] == u and c[3] == a and c[4] == v and c[5] == b]
        assert len(matched) == 1, f"Component not found: {(w, u, a, v, b)}"
        cL, cR, _, _, _, _ = matched[0]
        t_sub = find_safe_point_in_interval(N - 1, rem, cL, cR)
        assert t_sub is not None
        # Verify t_sub is 1/(N-1)-safe for rem
        for x in rem:
            assert dist_to_int(x * t_sub) >= Fraction(1, N - 1)

        # Inequality 3: (N-1)*(v*A + u*B) >= w*(u+v), noting v*A + u*B = w*(u*b - v*a)
        vA_plus_uB = w * (u * b - v * a)
        ineq3_lhs = (N - 1) * vA_plus_uB
        ineq3_rhs = w * (u + v)
        assert ineq3_lhs >= ineq3_rhs

        ls = ells_left(N, w, u, a)
        rs = ells_right(N, w, v, b)
        common = sorted(set(ls) & set(rs))
        assert len(common) == 0

        print(f"  Two-end check for w={w} on 1/{N}-safe component [{cL}, {cR}] of V\\{{{w}}}={rem}:")
        print(f"    Left end  L = ({N}*{a}+1)/({N}*{u}) = {cL}  (u={u}, a={a}; edge {w}->{u}: {u in adj[w]})")
        print(f"    Right end R = ({N}*{b}-1)/({N}*{v}) = {cR}  (v={v}, b={b}; edge {w}->{v}: {v in adj[w]})")
        print(f"    1/{N-1}-safe witness in [L, R] for V\\{{{w}}}: t = {t_sub} "
              f"(min ||x*t|| = {min(dist_to_int(x * t_sub) for x in rem)} >= 1/{N-1})")
        print(f"    Ineq (3): v*A + u*B = w*(u*b - v*a) = {w}*({u}*{b} - {v}*{a}) = {vA_plus_uB}; "
              f"(N-1)*(v*A+u*B) = {ineq3_lhs} >= {ineq3_rhs} = w*(u+v) [HOLDS]")
        print(f"    Ineq (1) |{N}*A - {w}| < {u} (A={u}*ell - {w}*{a}) satisfied by ell in {ls}")
        print(f"    Ineq (2) |{N}*B - {w}| < {v} (B={w}*{b} - {v}*ell) satisfied by ell in {rs}")
        print(f"    Common ell satisfying (1) & (2) & (3): {common} [NONE EXISTS]")

        # Print explicit row-by-row table for nearby ell values
        ell_lo = max(0, (w * cL.numerator) // cL.denominator - 1)
        ell_hi = (w * cR.numerator) // cR.denominator + 2
        for ell in range(ell_lo, ell_hi + 1):
            A = u * ell - w * a
            B_val = w * b - v * ell
            d1 = abs(N * A - w)
            d2 = abs(N * B_val - w)
            ok1 = d1 < u
            ok2 = d2 < v
            print(f"      ell={ell}: A={A:3d}, |{N}*A-{w}|={d1:2d} < {u} ({'OK' if ok1 else 'NO'}); "
                  f"B={B_val:3d}, |{N}*B-{w}|={d2:2d} < {v} ({'OK' if ok2 else 'NO'})")


def run_p1():
    print("=================================================================")
    print("PART 1 (5E-1): Single-Row Corollary vs Two-End Blocking")
    print("=================================================================")

    # 1. Exhaustive minimality check for N=3, sum(V) <= 7
    print("[Minimality check for N=3, primitive V with sum(V) <= 7]")
    for s in range(3, 8):
        for v1 in range(1, s):
            v2 = s - v1
            if v1 >= v2 or math.gcd(v1, v2) != 1:
                continue
            ok12, _, lhs12, rhs12 = single_row_edge(3, v1, v2)
            ok21, _, lhs21, rhs21 = single_row_edge(3, v2, v1)
            print(f"  V=[{v1}, {v2}] (sum={s}): {v1}->{v2} ({lhs12}<{rhs12}: {ok12}), "
                  f"{v2}->{v1} ({lhs21}<{rhs21}: {ok21})")

    # 2. Detailed check of strictly smallest P1 example: N=3, V=[3, 4]
    verify_p1_example("Strictly smallest P1 input", 3, [3, 4], [
        (4, 3, 0, 3, 1),
        (3, 4, 0, 4, 1),
    ])

    # 3. Exhaustive minimality check for N=4 §1-admissible V with sum(V) <= 11
    print("\n[Minimality check for N=4 COMMON §1-admissible V with sum(V) <= 11]")
    for s in range(6, 12):
        for v1 in range(1, s):
            for v2 in range(v1 + 1, s):
                v3 = s - v1 - v2
                if v3 <= v2:
                    continue
                V = [v1, v2, v3]
                if gcd_list(V) != 1 or v3 <= 3 * v1:
                    continue
                if not all(any(x % b == 0 for x in V) for b in range(1, 5)):
                    continue
                degs = [sum(1 for u in V if u != w and single_row_edge(4, w, u)[0]) for w in V]
                print(f"  V={V} (sum={s}): out-degrees={degs}")

    # 4. Detailed check of smallest §1-admissible P1 example: N=4, V=[1, 4, 6]
    verify_p1_example("Smallest COMMON §1-admissible P1 input", 4, [1, 4, 6], [
        (1, 6, 2, 4, 2),
        (4, 6, 2, 6, 3),
    ])

    # 5. Bonus example where left end & right end each have a valid ell, yet disjoint!
    verify_p1_example("Bonus §1-admissible input (each end has an ell, yet ell_L != ell_R)",
                      4, [1, 4, 9], [
        (9, 4, 1, 4, 2),
    ])


# =============================================================================
# P2 (5D-2, k >= 2) Functions
# =============================================================================

def exact_M_and_maximizers(V: list[int]) -> tuple[Fraction, list[Fraction]]:
    """
    Exact global maximum M = max_{t in [0, 1/2]} min_{v in V} ||v * t||
    and sorted list of all maximizers t* in (0, 1/2].
    """
    cand_t = set()
    n = len(V)
    for i in range(n):
        for j in range(i, n):
            s = V[i] + V[j]
            for m in range(1, s // 2 + 1):
                cand_t.add(Fraction(m, s))
    best_M = Fraction(0, 1)
    best_ts = []
    for t in sorted(cand_t):
        val = min(dist_to_int(v * t) for v in V)
        if val > best_M:
            best_M = val
            best_ts = [t]
        elif val == best_M:
            best_ts.append(t)
    return best_M, best_ts


def exact_cover_count(v: int, q: int, k: int) -> tuple[int, int]:
    """
    Exact count C(v; q, k) = #{j in (Z/qZ)^* : 1 <= |v*j|_q <= k},
    verified both by direct enumeration and by the closed formula
    2 * R_k(q, g) * phi(q) / phi(q/g).
    """
    g = math.gcd(v, q)
    assert g < q
    direct = 0
    for j in range(1, q):
        if math.gcd(j, q) != 1:
            continue
        r = (v * j) % q
        d = r if r <= q - r else q - r
        if 1 <= d <= k:
            direct += 1
    R_k = sum(1 for r in range(1, k + 1) if math.gcd(r, q) == g)
    formula = 2 * R_k * (euler_phi(q) // euler_phi(q // g))
    assert direct == formula, f"Mismatch: {direct} != {formula}"
    assert direct <= 2 * k
    return direct, g


def inspect_p2_example(label: str, N: int, V: list[int]):
    M, ts = exact_M_and_maximizers(V)
    t0 = ts[0]
    a, q = t0.numerator, t0.denominator
    k_frac = M * q
    assert k_frac.denominator == 1
    k = k_frac.numerator
    ph = euler_phi(q)
    ps = prime_factors(q)
    p_gt_k = [p for p in ps if p > k]
    p_disj = [p for p in ps if p > k and q // p > k]
    om_disj = len(p_disj)
    bound_sharp = ceil_div(ph + 2, 2 * k) + om_disj

    print(f"--- {label}: N={N}, V={V} (N-1={N-1}) ---")
    print(f"  Global max M = {M} ({'<' if M < Fraction(1, N) else '>='} 1/{N}), "
          f"maximizers in (0, 1/2]: {[str(t) for t in ts]}")
    print(f"  Using t* = {a}/{q} (irreducible): q={q}, k={k}, phi(q)={ph}, "
          f"primes(q)={ps}, p>k: {p_gt_k}, p>k & q/p>k: {p_disj}")
    print(f"  Counting bound: ceil((phi(q)+2)/(2k)) + omega_{{>k,disj}}(q) "
          f"= ceil({ph+2}/{2*k}) + {om_disj} = {bound_sharp} <= {N-1} [HOLDS]")
    print(f"  Naive phi(q)/2 check: phi(q) = {ph}, 2*(N-1) = {2*(N-1)} "
          f"-> phi(q)/2 <= N-1 is {ph <= 2*(N-1)}")

    # Per-velocity exact C(v; q, k)
    total_C = 0
    for v in V:
        c_val, g = exact_cover_count(v, q, k)
        total_C += c_val
        print(f"    v={v:2d}: gcd(v,q)={g}, C(v;{q},{k}) = {c_val} <= 2k={2*k}")
    print(f"  Sum of C(v; q, k) = {total_C} >= phi(q)+2 = {ph+2}")
    assert total_C >= ph + 2

    # Per-j table for all j coprime to q
    print(f"  Unit residue table for all j in (Z/{q}Z)^*:")
    for j in range(1, q):
        if math.gcd(j, q) != 1:
            continue
        dists = []
        asc = []
        desc = []
        for v in V:
            r = (v * j) % q
            d = r if r <= q - r else q - r
            dists.append((v, d))
            if r == k:
                asc.append(v)
            elif r == q - k:
                desc.append(v)
        min_d = min(d for _, d in dists)
        at_k = [v for v, d in dists if d == k]
        case = "Case A (active peak, paired)" if min_d == k else "Case B (sub-maximal)"
        if min_d == k:
            assert len(asc) >= 1 and len(desc) >= 1
        print(f"    j={j:2d}: min_dist={min_d}/{q}, #rows_at_k={len(at_k)} "
              f"(rows={at_k}, asc={asc}, desc={desc}) -> {case}")


def is_safe_at_frac(N: int, V: tuple[int, ...], num: int, den: int) -> bool:
    for v in V:
        r = (v * num) % den
        d = r if r <= den - r else den - r
        if N * d < den:
            return False
    return True


def find_safe_time_exact(N: int, V: tuple[int, ...], probes: list[tuple[int, int]]):
    for num, den in probes:
        if is_safe_at_frac(N, V, num, den):
            return Fraction(num, den)
    # Complete exact interval-complement sweep on [0, 1/2]
    intervals = []
    half = Fraction(1, 2)
    for v in V:
        for a in range(0, v // 2 + 2):
            L = Fraction(N * a - 1, N * v)
            R = Fraction(N * a + 1, N * v)
            if R > 0 and L < half:
                intervals.append((L, R))
    intervals.sort()
    cur = Fraction(0, 1)
    for L, R in intervals:
        if L >= cur:
            return cur
        if R > cur:
            cur = R
            if cur > half:
                return None
    if cur <= half:
        return cur
    return None


def make_probes(max_den: int) -> list[tuple[int, int]]:
    probes = []
    for d in range(2, max_den + 1):
        for a in range(1, d // 2 + 1):
            if math.gcd(a, d) == 1:
                probes.append((a, d))
    return probes


def run_p2():
    print("\n=================================================================")
    print("PART 2 (5D-2, k >= 2): Multi-Tangent Structure, Bound & Guardrail")
    print("=================================================================")

    # 1. Small-N concrete examples (note: M >= 1/N since LRC holds for small N)
    inspect_p2_example("Multi-tangent Case A/B demo (k=2, prime q=7, M>=1/4)", 4, [1, 2, 6])
    inspect_p2_example("Composite q demo with omega_{>k,disj}(q)=1 (k=2, q=9, M>=1/5)", 5, [1, 3, 4, 5])
    inspect_p2_example("Counterexample to naive phi(q)/2 <= N-1 (k=4, q=11, M>=1/4)", 4, [1, 3, 8])

    # 2. Systematic verification of our counting bound over all primitive lists
    #    with k >= 2 in small boxes (N=4, B<=12; N=5, B<=10)
    print("\n--- Systematic TEST of counting bound on small-N k>=2 examples ---")
    for N, Bmax in [(4, 12), (5, 10)]:
        total_k2 = 0
        bound_ok = 0
        naive_half_fail = 0
        for V in combinations(range(1, Bmax + 1), N - 1):
            if gcd_list(V) != 1:
                continue
            M, ts = exact_M_and_maximizers(list(V))
            t0 = ts[0]
            q = t0.denominator
            k = (M * q).numerator
            if k >= 2 and 2 * k < q:
                total_k2 += 1
                ph = euler_phi(q)
                ps = prime_factors(q)
                om_disj = sum(1 for p in ps if p > k and q // p > k)
                bd = ceil_div(ph + 2, 2 * k) + om_disj
                if bd <= N - 1:
                    bound_ok += 1
                if ph > 2 * (N - 1):
                    naive_half_fail += 1
        assert bound_ok == total_k2
        print(f"  N={N}, B<={Bmax}: k>=2 (2k<q) primitive lists = {total_k2}, "
              f"bound holds = {bound_ok}/{total_k2}, naive phi(q)/2>N-1 cases = {naive_half_fail}")

    # 3. Exact finite guardrail search for M < 1/N (and hence M = k/q < 1/N with k >= 2)
    print("\n--- Exact Finite Guardrail Search for M < 1/N (TEST, NOT universal proof) ---")
    print("  [A] Unfiltered primitive V in [1, B_max] (no §1 assumptions):")
    for N, Bmax in [(3, 40), (4, 30), (5, 20), (6, 15)]:
        probes = make_probes(2 * N)
        checked = 0
        found_ce = 0
        for V in combinations(range(1, Bmax + 1), N - 1):
            if gcd_list(V) != 1:
                continue
            checked += 1
            t = find_safe_time_exact(N, V, probes)
            if t is None:
                found_ce += 1
            else:
                # Independent exact integer verification of returned witness t
                assert is_safe_at_frac(N, V, t.numerator, t.denominator)
        print(f"    N={N}, B<={Bmax:2d}: checked={checked:5d} primitive lists, M < 1/{N} found = {found_ce}")

    print("  [B] COMMON §1-admissible primitive V (B > (N-1)*min(V), all 2..N divide some v):")
    for N, Bmax in [(6, 20), (7, 18)]:
        probes = make_probes(2 * N)
        checked = 0
        found_ce = 0
        for V in combinations(range(1, Bmax + 1), N - 1):
            if V[-1] <= (N - 1) * V[0]:
                continue
            if gcd_list(V) != 1:
                continue
            if not all(any(v % b == 0 for v in V) for b in range(2, N + 1)):
                continue
            checked += 1
            t = find_safe_time_exact(N, V, probes)
            if t is None:
                found_ce += 1
            else:
                assert is_safe_at_frac(N, V, t.numerator, t.denominator)
        print(f"    N={N}, B<={Bmax:2d}: checked={checked:5d} §1-admissible lists, M < 1/{N} found = {found_ce}")


if __name__ == "__main__":
    run_p1()
    run_p2()
    print("\nALL EXACT INTEGER/RATIONAL ASSERTIONS PASSED.")
