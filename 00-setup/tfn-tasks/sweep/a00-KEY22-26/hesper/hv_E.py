"""A03 hv_E: KEY-25. (i) own exhaustive search for tables whose D3 safe set has no positive-length
component (isolated-only); (ii) §1 criterion: a passing point is isolated iff it touches both thresholds;
(iii) for isolated-only tables, every KEY-23 approximation (pairwise |e_i|+|e_j|<=2/Q) and every merge/child
solution: check KEY-25 predictions ({P tau}=1/2, max|e|=1/Q, four contact types, m|2P, Q|den(alpha),
some e_i=0)."""
from hvlib import *
from hv_B import find_pair_approx, merges, child_solutions
import sys, json, time

def frac(x): return x - floor(x)

def scan(N, Mmax):
    m = N - 1; iso_only = []; crit_bad = 0; pts = 0
    for W in itertools.combinations(range(1, Mmax + 1), m):
        if reduce(gcd, W) != 1: continue
        comps = [c for c in safe_components(list(W), F(1, N)) if c[0] > 0]
        for a, b in comps:
            for t in ({a, b}):
                pts += 1
                Jp = any(frac(w * t) == F(1, N) for w in W); Jm = any(frac(w * t) == 1 - F(1, N) for w in W)
                if (a == b) != (Jp and Jm): crit_bad += 1
        if comps and all(a == b for a, b in comps): iso_only.append((W, [str(a) for a, b in comps]))
        if not comps: iso_only.append((W, "NO_SOLUTION!"))
    return iso_only, crit_bad, pts

def predictions(W, N):
    m = N - 1; Q = N * m // 2
    aps = find_pair_approx(list(W), Q, stop_first=False)
    rep = {"approx": len(aps), "checked": 0, "viol": []}
    for a, s in aps[:20]:
        e = [a * w - si for w, si in zip(W, s)]
        for P, R, i, j in merges(list(W), s):
            C = [R * w - P * si for w, si in zip(W, s)]
            for tau in child_solutions(C, m, dmax=60, want=4):
                rep["checked"] += 1
                v = []
                if frac(P * tau) != F(1, 2): v.append("Ptau")
                if max(abs(x) for x in e) != F(1, Q): v.append("max|e|")
                if (2 * P) % m: v.append("m|2P")
                if a.denominator % Q: v.append("Q|den")
                if not any(x == 0 for x in e): v.append("no e=0")
                for sg in (1, -1):
                    T = frac(R * tau + sg * a / 2)
                    if not d3(W, T, N): v.append(f"T{sg} fails")
                if v: rep["viol"].append((str(a), s, P, R, str(tau), v))
    return rep

if __name__ == "__main__":
    out = {}
    for N, Mm in [(4, 40), (5, 30), (6, 20), (7, 14)]:
        t0 = time.time(); iso, bad, pts = scan(N, Mm)
        out[N] = {"Mmax": Mm, "iso_only": iso, "crit_bad": bad, "points": pts, "secs": round(time.time() - t0, 1),
                  "pred": {str(W): predictions(W, N) for W, _ in iso if _ != "NO_SOLUTION!"}}
        print(N, Mm, "iso-only", iso, "crit_bad", bad, "pts", pts, out[N]["pred"], flush=True)
    json.dump(out, open("hv_E.json", "w"), indent=1, default=str)
