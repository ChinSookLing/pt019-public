"""A03 hv_A: four hard tables (KEY-24 §5 / KEY-25 §4-5 / KEY-26 §6): child tables, child times,
lift times, independent h-interval by vertex enumeration vs KEY-24 (2), independent F4 check,
KEY-25 component/isolated counts. Exact Fractions."""
from hvlib import *
import json, sys

def frac(x): return x - floor(x)

def h_interval(W, s, X, N):
    """Independent: feasible set of h for exists z: -l_i <= w_i z - h s_i <= u_i.
    Vertex enumeration of the 2D polygon in (h,z); returns (hmin,hmax) with None for unbounded."""
    l = [x - F(1, N) for x in X]; u = [1 - F(1, N) - x for x in X]
    # constraints a*h + b*z <= c
    cons = []
    for i, w in enumerate(W):
        cons.append((-s[i], w, u[i]))      # w z - h s <= u
        cons.append((s[i], -w, l[i]))      # -(w z - h s) <= l
    def feas(h, z): return all(a * h + b * z <= c for a, b, c in cons)
    verts = []
    for (a1, b1, c1), (a2, b2, c2) in itertools.combinations(cons, 2):
        det = a1 * b2 - a2 * b1
        if det == 0: continue
        h = F(c1 * b2 - c2 * b1, 1) / det; z = F(a1 * c2 - a2 * c1, 1) / det
        if feas(h, z): verts.append(h)
    if not verts: return None
    # unboundedness in h: s parallel to W never (non-parallel) -> bounded
    return (min(verts), max(verts))

def key24_formula(W, s, X, N):
    l = [x - F(1, N) for x in X]; u = [1 - F(1, N) - x for x in X]
    U = L = None
    m = len(W)
    for i in range(m):
        for j in range(m):
            if i == j: continue
            A = W[j] * s[i] - W[i] * s[j]; B = W[j] * l[i] + W[i] * u[j]
            if A > 0: U = B / A if U is None else min(U, B / A)
            if A < 0: L = B / (-A) if L is None else min(L, B / (-A))
    return (-L, U)

def lift(W, s, P, R, tau, N):
    C = [R * w - P * si for w, si in zip(W, s)]
    X = [frac(c * tau) for c in C]
    iv = h_interval(W, s, X, N)
    f24 = key24_formula(W, s, X, N)
    out = {"C": C, "X": [str(x) for x in X], "hint_vertex": [str(iv[0]), str(iv[1])] if iv else None,
           "hint_key24": [str(f24[0]), str(f24[1])], "agree": iv is not None and iv == f24}
    Pt = P * tau
    cs = list(range(ceil(Pt + iv[0]), floor(Pt + iv[1]) + 1)) if iv else []
    out["c_list"] = cs
    Ts = []
    for c in cs:
        h = c - Pt
        lo = max((h * s[i] - (X[i] - F(1, N))) / W[i] for i in range(len(W)))
        hi = min((h * s[i] + (1 - F(1, N) - X[i])) / W[i] for i in range(len(W)))
        assert lo <= hi
        for z in sorted({lo, hi, (lo + hi) / 2}):
            T = frac(R * tau + z)
            Ts.append((str(T), d3(W, T, N)))
    out["lifts"] = Ts
    return out

def F4(W, s, P, R, N):
    m = len(W); mm = m  # child threshold 1/m (N-1 runners)
    C = [R * w - P * si for w, si in zip(W, s)]
    pos = [(i, j) for i in range(m) for j in range(m) if i != j and W[j] * s[i] - W[i] * s[j] > 0]
    neg = [(i, j) for i in range(m) for j in range(m) if i != j and W[j] * s[i] - W[i] * s[j] < 0]
    combos = 0; checks = 0; fails = []
    for (i, j) in pos:
        for (k, l_) in neg:
            combos += 1
            J = sorted({i, j, k, l_})
            comps = safe_components([C[v] for v in J], F(1, mm))
            for a, b in comps:
                vals = set()
                for t in {a, b, (a + b) / 2}:
                    if t <= 0 or t >= 1: continue
                    X = {v: frac(C[v] * t) for v in J}
                    def B(p, q): return W[q] * (X[p] - F(1, N)) + W[p] * (1 - F(1, N) - X[q])
                    A1 = W[j] * s[i] - W[i] * s[j]; A2 = W[l_] * s[k] - W[k] * s[l_]
                    lo = P * t - B(k, l_) / (-A2); hi = P * t + B(i, j) / A1
                    vals.add((lo, hi))
                    checks += 1
                    if ceil(lo) > floor(hi): fails.append((i, j, k, l_, str(t)))
                assert len(vals) <= 1, ("endpoint not constant", vals)
    return {"pos": len(pos), "neg": len(neg), "combos": combos, "checks": checks, "fails": fails[:5], "nfail": len(fails)}

hard = [  # W, N, s, (P,R), child tau, claimed lift
    ([1, 3, 4, 5], 5, [0, 0, 0, 1], (6, 1), F(3, 7), F(89, 200)),
    ([1, 3, 4, 5, 9], 6, [0, 0, 1, 1, 2], (2, 1), F(1, 4), F(1, 6)),
    ([2, 7, 10, 12, 13, 16], 7, [0, 0, 0, -1, 0, 0], (14, -1), F(1, 3), F(19, 28)),
    ([1, 16, 17, 19, 21, 23, 30], 8, [0, 0, 1, 1, 1, 1, 1], (14, 1), F(1, 6), F(479, 3192)),
]
res = []
for W, N, s, (P, R), tau, Tc in hard:
    m = len(W)
    C = [R * w - P * si for w, si in zip(W, s)]
    child_ok = all(fold(c * tau) >= F(1, m) for c in C)
    absC = sorted(abs(c) for c in C)
    dup = len(set(absC)) < len(absC)
    r = {"W": W, "N": N, "C": C, "abs_dup": dup, "child_tau": str(tau), "child_all_rows_ge_1/m": child_ok,
         "claimed_lift": str(Tc), "claimed_lift_D3": d3(W, Tc, N),
         "minfold*N": str(min(fold(w * Tc) for w in W) * N), "least_pass": str(min_pass(W, N))}
    r["lift"] = lift(W, s, P, R, tau, N)
    r["F4"] = F4(W, s, P, R, N)
    comps = safe_components(W, F(1, N))
    comps = [c for c in comps if not (c[0] == 0)]
    r["components_pos"] = sum(1 for a, b in comps if a < b)
    r["isolated"] = [str(a) for a, b in comps if a == b]
    res.append(r)
# KEY-24 failure example W=(1,2,3,4), s=(0,1,1,0), (P,R)=(1,1), tau=1/3; original passes at 1/5 equality
W = [1, 2, 3, 4]; s = [0, 1, 1, 0]
C = [1 * w - 1 * si for w, si in zip(W, s)]
fx = {"C": C, "child_ok": all(fold(c * F(1, 3)) >= F(1, 4) for c in C), "lift": lift(W, s, 1, 1, F(1, 3), 5),
      "orig_1/5": d3(W, F(1, 5), 5), "minfold_1/5": str(min(fold(w * F(1, 5)) for w in W))}
# KEY-23 §4 example
W = [1, 3, 6]; s = [0, 1, 2]; a = F(1, 3)
e = [a * w - si for w, si in zip(W, s)]
P, R = 4, 1; tau = F(1, 3)
C = [R * w - P * si for w, si in zip(W, s)]
ex23 = {"e": [str(x) for x in e], "C": C, "child_ok": all(fold(c * tau) >= F(1, 3) for c in C)}
for c in (1, 2):
    h = c - P * tau; T = frac(R * tau + a * h)
    ex23[f"c={c}"] = (str(T), d3(W, T, 4), [str(fold(w * T)) for w in W])
# KEY-22-S1 §5 example (1,4,16) alpha=1/15 s=(0,0,1)
W = [1, 4, 16]; a = F(1, 15); s = [0, 0, 1]
e = [a * w - si for w, si in zip(W, s)]
srt = sorted((abs(x) for x in e), reverse=True)
ex22 = {"e": [str(x) for x in e], "top2": str(srt[0] + srt[1]), "2/Q": str(F(2, 6)), "ok": srt[0] + srt[1] <= F(1, 3)}
out = {"hard": res, "key24_fail_example": fx, "key23_example": ex23, "key22s1_example": ex22}
json.dump(out, open("hv_A.json", "w"), indent=1, default=str)
for r in res:
    print(r["W"], "child", r["child_all_rows_ge_1/m"], "dup", r["abs_dup"], "claimedD3", r["claimed_lift_D3"], r["minfold*N"],
          "least", r["least_pass"], "agree", r["lift"]["agree"], "c", r["lift"]["c_list"], "liftsD3", all(x[1] for x in r["lift"]["lifts"]),
          "F4", r["F4"]["combos"], r["F4"]["checks"], "fail", r["F4"]["nfail"], "comp", r["components_pos"], "iso", r["isolated"])
print("fail-ex", fx["child_ok"], fx["lift"]["c_list"], fx["lift"]["agree"], fx["orig_1/5"], fx["minfold_1/5"])
print("ex23", ex23); print("ex22", ex22)
