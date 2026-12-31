"""A03 hv_D: KEY-24 four-witness counterexample hunt (exact Fractions).
Random N=5..8 tables, random non-parallel s, every legal two-row merge (P,R), fixed child times tau
(small-denominator child solutions, all m rows >= 1/m). Lift feasibility for the SAME tau computed by
independent 2D vertex enumeration; on failure find the minimal infeasible row subset by brute force.
Counterexample = failure whose every subset of <=4 rows is feasible. Also checks KEY-24 (2) agreement
and that every feasible lift gives a D3-passing parent time."""
from hvlib import *
import random, sys, json, time

def frac(x): return x - floor(x)

def h_iv(W, s, X, N, S):
    S = list(S)
    if all(W[q] * s[p] == W[p] * s[q] for p in S for q in S): return None  # unbounded
    cons = []
    for i in S:
        l = X[i] - F(1, N); u = 1 - F(1, N) - X[i]
        cons.append((-s[i], W[i], u)); cons.append((s[i], -W[i], l))
    vs = []
    for (a1, b1, c1), (a2, b2, c2) in itertools.combinations(cons, 2):
        det = a1 * b2 - a2 * b1
        if det == 0: continue
        h = F(c1 * b2 - c2 * b1) / det; z = F(a1 * c2 - a2 * c1) / det
        if all(a * h + b * z <= c for a, b, c in cons): vs.append(h)
    return (min(vs), max(vs)) if vs else "EMPTY"

def has_int(iv, Pt):
    if iv is None: return True
    if iv == "EMPTY": return False
    return ceil(Pt + iv[0]) <= floor(Pt + iv[1])

def k24(W, s, X, N):
    m = len(W); U = L = None
    for i in range(m):
        for j in range(m):
            if i == j: continue
            A = W[j] * s[i] - W[i] * s[j]; B = W[j] * (X[i] - F(1, N)) + W[i] * (1 - F(1, N) - X[j])
            if A > 0: U = B / A if U is None else min(U, B / A)
            if A < 0: L = B / (-A) if L is None else min(L, B / (-A))
    return (-L, U)

def main(seed, tlimit):
    random.seed(seed); t0 = time.time()
    st = dict(cases=0, fails=0, wit={}, cex=0, k24_mismatch=0, feas_lift_D3_fail=0, tables=0)
    cexs = []
    while time.time() - t0 < tlimit:
        N = random.choice([5, 6, 7, 8]); m = N - 1
        W = sorted(random.sample(range(1, 3 * N + 2), m))
        if reduce(gcd, W) != 1: continue
        s = [random.randint(-2, 3) for _ in W]
        if all(W[0] * si == s[0] * w for si, w in zip(s, W)): continue
        st["tables"] += 1
        merges = set()
        for i, j in itertools.combinations(range(m), 2):
            for sg in (1, -1):
                P = W[i] + sg * W[j]; R = s[i] + sg * s[j]
                if P == 0: continue
                if P < 0: P, R = -P, -R
                g = gcd(P, R) if R else P; P //= g; R //= g
                C = [R * w - P * si for w, si in zip(W, s)]
                if any(c == 0 for c in C): continue
                if len({abs(c) for c in C}) == m: continue
                merges.add((P, R))
        for (P, R) in merges:
            C = [R * w - P * si for w, si in zip(W, s)]
            taus = []
            for d in range(2, 40):
                for a in range(1, d):
                    if gcd(a, d) == 1:
                        t = F(a, d)
                        if all(fold(c * t) >= F(1, m) for c in C): taus.append(t)
                if len(taus) >= 4: break
            for tau in taus:
                st["cases"] += 1
                X = [frac(c * tau) for c in C]; Pt = P * tau
                full = h_iv(W, s, X, N, range(m))
                kk = k24(W, s, X, N)
                if full != kk: st["k24_mismatch"] += 1
                if has_int(full, Pt):
                    c = ceil(Pt + full[0]); h = c - Pt
                    lo = max((h * s[i] - (X[i] - F(1, N))) / W[i] for i in range(m))
                    hi = min((h * s[i] + (1 - F(1, N) - X[i])) / W[i] for i in range(m))
                    T = frac(R * tau + (lo + hi) / 2)
                    if not (lo <= hi and T != 0 and d3(W, T, N)): st["feas_lift_D3_fail"] += 1
                    continue
                st["fails"] += 1
                size = None
                for k in range(1, min(m, 4) + 1):
                    for S in itertools.combinations(range(m), k):
                        if not has_int(h_iv(W, s, X, N, S), Pt): size = k; break
                    if size: break
                if size is None:
                    st["cex"] += 1; cexs.append((W, s, P, R, str(tau)))
                st["wit"][size] = st["wit"].get(size, 0) + 1
    st["secs"] = round(time.time() - t0, 1)
    print(json.dumps({"seed": seed, "stats": st, "cex": cexs[:10]}, default=str))

main(int(sys.argv[1]), float(sys.argv[2]))
