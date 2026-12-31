#!/usr/bin/env python3
"""
PT-019 Grey card, A08 Puck, P1 (5E-1) v2: rerun under Opus's corrected L2 formulas.

Corrected L2 (opus_artifacts/Grey.lean, grey_L2_open / grey_L2_closed):
  L = (N*a+1)/(N*u), R = (N*b-1)/(N*v), A = u*l - w*a, B = w*b - v*l
  OPEN blocking (|w t - l| < 1/N):
     |N*A - w| < u,  |N*B - w| < v,  w*(u+v) <= N*(v*A + u*B)
     single-end corollary: exists m, w <= N*g*m < w+u,  g = gcd(w,u)
                           <=>  N*g*ceil(w/(N*g)) < w + u
  CLOSED blocking (|w t - l| <= 1/N):
     |N*A - w| <= u, |N*B - w| <= v, w*(u+v) <= N*(v*A + u*B)
     single-end corollary: N*g*ceil(w/(N*g)) <= w + u

Python 3 stdlib only. Exact integers / fractions.Fraction only; no floats.
Deterministic output (for 2x bit-for-bit replay).
"""

import math
from fractions import Fraction
from itertools import combinations


def ceil_div(a, b):
    assert b > 0
    return -((-a) // b)


def gcd_list(vs):
    g = 0
    for v in vs:
        g = math.gcd(g, v)
    return g


def dist_to_int(x):
    r = x.numerator % x.denominator
    return Fraction(min(r, x.denominator - r), x.denominator)


def corr(N, w, u, closed):
    """Corrected single-end corollary. Returns (holds, g, lhs, rhs)."""
    g = math.gcd(w, u)
    lhs = N * g * ceil_div(w, N * g)
    rhs = w + u
    return ((lhs <= rhs) if closed else (lhs < rhs)), g, lhs, rhs


def corr_exists_m(N, w, u, closed):
    """Lean form: exists m, w <= N*g*m (< or <=) w+u. Checked over a safe finite range."""
    g = math.gcd(w, u)
    step = N * g
    for m in range(0, ceil_div(w + u, step) + 2):
        val = step * m
        if val >= w and ((val <= w + u) if closed else (val < w + u)):
            return True
    return False


def old_corr(N, w, u):
    g = math.gcd(w, u)
    return N * g * ceil_div(w, (N - 1) * g) < w + u


def components(N, vs):
    """Closed 1/N-safe components [L,R] of vs in [0,1], L=(N*a+1)/(N*u), R=(N*b-1)/(N*v)."""
    iv = []
    for u in vs:
        for a in range(0, u + 1):
            iv.append((Fraction(N * a - 1, N * u), Fraction(N * a + 1, N * u), u, a))
    iv.sort(key=lambda x: (x[0], -x[1], x[2], x[3]))
    merged = []
    for L, R, u, a in iv:
        if not merged or L >= merged[-1][1]:
            merged.append([L, R, u, a, u, a])
        elif R > merged[-1][1]:
            merged[-1][1] = R
            merged[-1][4] = u
            merged[-1][5] = a
    out = []
    for i in range(len(merged) - 1):
        cL, u, a = merged[i][1], merged[i][4], merged[i][5]
        cR, v, b = merged[i + 1][0], merged[i + 1][2], merged[i + 1][3]
        if cL <= cR and cL >= 0 and cR <= 1:
            assert cL == Fraction(N * a + 1, N * u)
            assert cR == Fraction(N * b - 1, N * v)
            out.append((cL, cR, u, a, v, b))
    return out


def safe_point_in(M, vs, cL, cR):
    """An exact point of [cL,cR] with ||x t|| >= 1/M for all x in vs, or None."""
    iv = []
    for x in vs:
        lo = max(0, (cL.numerator * x) // cL.denominator - 1)
        hi = min(x, (cR.numerator * x) // cR.denominator + 2)
        for a in range(lo, hi + 1):
            L = Fraction(M * a - 1, M * x)
            R = Fraction(M * a + 1, M * x)
            if R > cL and L < cR:
                iv.append((L, R))
    iv.sort()
    cur = cL
    for L, R in iv:
        if L >= cur:
            return cur
        if R > cur:
            cur = R
            if cur > cR:
                return None
    return cur if cur <= cR else None


def ell_candidates(N, w, u, a, v, b):
    """ALL integers ell that could satisfy (1) or (2), derived from exact bounds.
    (1): |N*A-w| <= u  =>  |A| <= ceil((w+u)/N), A = u*ell - w*a
         =>  u*ell in [w*a - M, w*a + M], M = ceil((w+u)/N).
    (2): |N*B-w| <= v  =>  |B| <= ceil((w+v)/N), B = w*b - v*ell
         =>  v*ell in [w*b - M', w*b + M'], M' = ceil((w+v)/N).
    The open (<) conditions are stricter, so the same window covers both."""
    M1 = ceil_div(w + u, N)
    M2 = ceil_div(w + v, N)
    lo1 = -((-(w * a - M1)) // u)
    hi1 = (w * a + M1) // u
    lo2 = -((-(w * b - M2)) // v)
    hi2 = (w * b + M2) // v
    lo = min(lo1, lo2) - 1
    hi = max(hi1, hi2) + 1
    return list(range(lo, hi + 1))


def left_ok(N, w, u, a, l, closed):
    A = u * l - w * a
    return (abs(N * A - w) <= u) if closed else (abs(N * A - w) < u)


def right_ok(N, w, v, b, l, closed):
    B = w * b - v * l
    return (abs(N * B - w) <= v) if closed else (abs(N * B - w) < v)


def common_ells(N, w, u, a, v, b, closed):
    cand = ell_candidates(N, w, u, a, v, b)
    ls = [l for l in cand if left_ok(N, w, u, a, l, closed)]
    rs = [l for l in cand if right_ok(N, w, v, b, l, closed)]
    return ls, rs, sorted(set(ls) & set(rs))


def graph(N, V, closed):
    return {w: [u for u in V if u != w and corr(N, w, u, closed)[0]] for w in V}


def s1_ok(N, V):
    return (gcd_list(V) == 1 and V[-1] > (N - 1) * V[0]
            and all(any(x % d == 0 for x in V) for d in range(1, N + 1)))


def witnesses(N, V, closed):
    out = []
    for w in V:
        rem = [x for x in V if x != w]
        for (cL, cR, u, a, v, b) in components(N, rem):
            if safe_point_in(N - 1, rem, cL, cR) is None:
                continue
            _, _, common = common_ells(N, w, u, a, v, b, closed)
            if not common:
                out.append((w, cL, cR, u, a, v, b))
    return out


def is_target(N, V, closed):
    adj = graph(N, V, closed)
    if any(len(adj[w]) == 0 for w in V):
        return None
    ws = witnesses(N, V, closed)
    return (adj, ws) if ws else None


BOUND = {3: 40, 4: 30, 5: 22, 6: 18, 7: 15}


def search(closed, need_s1):
    """Smallest by (N, sum V, V lex). Returns (N, V, adj, witnesses, count_at_min) or None."""
    for N in range(3, 8):
        hits = []
        for V in combinations(range(1, BOUND[N] + 1), N - 1):
            if gcd_list(V) != 1:
                continue
            if need_s1 and not s1_ok(N, V):
                continue
            r = is_target(N, list(V), closed)
            if r:
                hits.append((sum(V), V, r))
        if hits:
            hits.sort(key=lambda x: (x[0], x[1]))
            s, V, (adj, ws) = hits[0]
            same = sum(1 for h in hits if h[0] == s)
            return N, list(V), adj, ws, same, len(hits)
    return None


def show_formula_check():
    print("=== 0. Opus L2 formula check (source: opus_artifacts/Grey.lean) ===")
    print("  grey_L2_open   : |N*A-w| < u, |N*B-w| < v, w*(u+v) <= N*(v*A+u*B),"
          " exists m: w <= N*g*m < w+u")
    print("  grey_L2_closed : |N*A-w| <= u, |N*B-w| <= v, w*(u+v) <= N*(v*A+u*B),"
          " exists m: w <= N*g*m <= w+u")
    print("  third inequality is NON-strict (>=) in both variants; coefficient N (not N-1).")
    # Opus counterexample to the old (N-1) third inequality
    N, u, v, w, a, b, l = 3, 1, 4, 3, 0, 2, 1
    A, B = u * l - w * a, w * b - v * l
    print(f"  Opus CE to (N-1) form: N={N},u={u},v={v},w={w},a={a},b={b},l={l}: A={A},B={B}; "
          f"(N-1)(vA+uB)={(N-1)*(v*A+u*B)} < {w*(u+v)}=w(u+v); "
          f"N(vA+uB)={N*(v*A+u*B)} >= {w*(u+v)} -> {N*(v*A+u*B) >= w*(u+v)}")
    assert (N - 1) * (v * A + u * B) < w * (u + v) <= N * (v * A + u * B)
    # equivalence of the Lean exists-m form and the ceiling form
    mism = 0
    tot = 0
    for closed in (False, True):
        for N in range(3, 10):
            for w in range(1, 40):
                for u in range(1, 40):
                    tot += 1
                    if corr(N, w, u, closed)[0] != corr_exists_m(N, w, u, closed):
                        mism += 1
    print(f"  ceiling form <=> Lean exists-m form: checked {tot} (open+closed), mismatches = {mism}")
    assert mism == 0
    # identity: third inequality <=> L <= R
    bad = 0
    for N in range(3, 8):
        for u in range(1, 12):
            for v in range(1, 12):
                for a in range(0, u + 1):
                    for b in range(0, v + 1):
                        LR = Fraction(N * a + 1, N * u) <= Fraction(N * b - 1, N * v)
                        th = N * (u * b - v * a) >= u + v
                        if LR != th:
                            bad += 1
    print(f"  identity N*(vA+uB) >= w(u+v) <=> L <= R : violations = {bad}")
    assert bad == 0


def minimality_table(closed, need_s1, N, upto_sum):
    tag = ("closed" if closed else "open") + (", COMMON §1" if need_s1 else ", unrestricted")
    print(f"  [minimality scan N={N}, {tag}, sum(V) <= {upto_sum}]")
    for V in sorted(combinations(range(1, upto_sum), N - 1), key=lambda V: (sum(V), V)):
        if sum(V) > upto_sum or gcd_list(V) != 1:
            continue
        if need_s1 and not s1_ok(N, V):
            continue
        adj = graph(N, list(V), closed)
        degs = [len(adj[w]) for w in V]
        ws = witnesses(N, list(V), closed)
        print(f"    V={list(V)} sum={sum(V)}: out-degrees={degs}, #components w/o common ell={len(ws)}"
              f" -> {'TARGET' if min(degs) >= 1 and ws else 'no'}")


def detail(label, N, V, closed):
    kind = "CLOSED (<=)" if closed else "OPEN (<)"
    sym = "<=" if closed else "<"
    print(f"--- {label} [{kind}]: N={N}, V={V}, sum={sum(V)}, gcd={gcd_list(V)} ---")
    print(f"  COMMON §1: gcd=1 -> {gcd_list(V)==1}; B>(N-1)minV ({V[-1]}>{(N-1)*V[0]}) -> "
          f"{V[-1] > (N-1)*V[0]}; every 1..{N} divides some row -> "
          f"{all(any(x % d == 0 for x in V) for d in range(1, N+1))}; §1 all -> {s1_ok(N, V)}")
    adj = graph(N, V, closed)
    for w in V:
        for u in V:
            if u == w:
                continue
            ok, g, lhs, rhs = corr(N, w, u, closed)
            old = old_corr(N, w, u)
            print(f"    {w}->{u}: g={g}, ceil({w}/{N*g})={ceil_div(w, N*g)}, "
                  f"{N}*{g}*{ceil_div(w, N*g)}={lhs} {sym} {rhs} -> {'EDGE' if ok else 'no'}"
                  f"   (old (N-1) formula: {'EDGE' if old else 'no'})")
    print(f"  adjacency (corrected): {adj}; min out-degree = {min(len(x) for x in adj.values())}")
    assert min(len(x) for x in adj.values()) >= 1
    B = max(V)
    bc = [(u, B) for u in adj[B] if B in adj[u]]
    print(f"  2-cycles containing B=max(V)={B}: {bc}")
    assert bc
    for (w, cL, cR, u, a, v, b) in witnesses(N, V, closed):
        rem = [x for x in V if x != w]
        t = safe_point_in(N - 1, rem, cL, cR)
        ls, rs, common = common_ells(N, w, u, a, v, b, closed)
        lhs3 = N * w * (u * b - v * a)
        rhs3 = w * (u + v)
        print(f"  w={w}, V\\{{w}}={rem}, component [{cL}, {cR}]: u={u},a={a} (L=({N}*{a}+1)/({N}*{u})), "
              f"v={v},b={b} (R=({N}*{b}-1)/({N}*{v}))")
        print(f"    1/{N-1}-safe point for V\\{{w}} in [L,R]: t={t}; endpoints are out-neighbours: "
              f"u->{u in adj[w]}, v->{v in adj[w]}")
        print(f"    (3): N(vA+uB) = N*w*(u*b-v*a) = {lhs3} >= {rhs3} = w(u+v) -> {lhs3 >= rhs3}")
        print(f"    (1) |N*A-w| {sym} u : ell in {ls}")
        print(f"    (2) |N*B-w| {sym} v : ell in {rs}")
        print(f"    common ell for (1)&(2)&(3): {common} -> NONE")
        assert not common and lhs3 >= rhs3
        for l in ell_candidates(N, w, u, a, v, b):
            A, Bv = u * l - w * a, w * b - v * l
            print(f"      ell={l:2d}: A={A:3d}, |{N}*A-{w}|={abs(N*A-w):2d} {sym} {u} "
                  f"({'OK' if left_ok(N,w,u,a,l,closed) else 'NO'}); "
                  f"B={Bv:3d}, |{N}*B-{w}|={abs(N*Bv-w):2d} {sym} {v} "
                  f"({'OK' if right_ok(N,w,v,b,l,closed) else 'NO'})")


def cycle_checks():
    print("=== 3. Forced 2-cycle under the corrected corollary ===")
    for closed in (False, True):
        sym = "<=" if closed else "<"
        down = viol = graphs = nob = 0
        for N in range(3, 9):
            for V in combinations(range(1, 26), N - 1):
                for w in V:
                    for u in V:
                        if u < w and corr(N, w, u, closed)[0]:
                            down += 1
                            if not corr(N, u, w, closed)[0]:
                                viol += 1
                adj = graph(N, V, closed)
                if all(adj[w] for w in V):
                    graphs += 1
                    B = max(V)
                    if not any(B in adj[x] for x in adj[B]):
                        nob += 1
        print(f"  {'closed' if closed else 'open'} ({sym}): 3<=N<=8, V subset [1,25]: downward edges "
              f"w->u (u<w) checked = {down}, reverse u->w missing = {viol}; graphs with min out-degree>=1 "
              f"= {graphs}, of which without a 2-cycle through B = {nob}")
        assert viol == 0 and nob == 0
    # old formula comparison on v1 examples
    for N, V in [(3, [3, 4]), (4, [1, 4, 6])]:
        for closed in (False, True):
            adj = graph(N, V, closed)
            print(f"  v1 example N={N}, V={V}, corrected {'closed' if closed else 'open'} adjacency: {adj}")
    # explicit arithmetic illustration
    for N, w, u in [(3, 3, 1), (4, 6, 4)]:
        g = math.gcd(w, u)
        print(f"  illustration N={N}, w={w}>u={u}, g={g}: ceil(w/(Ng))={ceil_div(w,N*g)}, "
              f"ceil(u/(Ng))={ceil_div(u,N*g)}; down {N*g*ceil_div(w,N*g)} vs {w+u}; "
              f"up {N*g*ceil_div(u,N*g)} vs {u+w}")


def main():
    show_formula_check()
    results = {}
    for closed in (False, True):
        for need_s1 in (False, True):
            results[(closed, need_s1)] = search(closed, need_s1)
    print()
    print("=== 1. Smallest inputs under corrected L2 (order: N, then sum(V), then lex V) ===")
    for (closed, need_s1), r in results.items():
        N, V, adj, ws, same, total = r
        print(f"  {'closed' if closed else 'open  '} | {'COMMON §1' if need_s1 else 'unrestricted'}: "
              f"N={N}, V={V}, sum={sum(V)}, adjacency={adj}, #witness components={len(ws)}, "
              f"#targets with same N and sum={same}, #targets at this N with B<={BOUND[N]}={total}")
    print()
    print("=== 2. Minimality scans and row-by-row checks ===")
    for closed in (False, True):
        minimality_table(closed, False, 3, sum(results[(closed, False)][1]))
        detail("smallest unrestricted", results[(closed, False)][0], results[(closed, False)][1], closed)
        minimality_table(closed, True, 3, sum(results[(closed, True)][1]))
        detail("smallest COMMON §1", results[(closed, True)][0], results[(closed, True)][1], closed)
    print()
    cycle_checks()
    print()
    print("ALL EXACT INTEGER/RATIONAL ASSERTIONS PASSED.")


if __name__ == "__main__":
    main()
