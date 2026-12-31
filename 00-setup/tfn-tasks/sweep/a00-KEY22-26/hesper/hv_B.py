"""A03 hv_B: KEY-22-S1 weighted box bound + KEY-23 descent/lift on random tables (exact).
For random primitive tables satisfying (1) (prefer those NOT satisfying old S>H), find a non-parallel
(alpha,s) with pairwise |e_i|+|e_j|<=2/Q (own search), then KEY-23 merge of adjacent ratios, child table,
child solutions (own brute force), lift via [-L,U] lattice point, verify parent D3.
Also: KEY-23 interval claim L+U>=1 on every instance."""
from hvlib import *
import random, sys, json, time

def frac(x): return x - floor(x)

def find_pair_approx(W, Q, stop_first=True):
    m = len(W); found = []
    Vs = set()
    for i in range(m):
        for j in range(i):
            Vs.add(W[i] + W[j])
            if W[i] != W[j]: Vs.add(abs(W[i] - W[j]))
    for v in sorted(Vs):
        for k in range(0, v + 1):
            for sg in (-1, 1):
                a = F(Q * k + 2 * sg, Q * v)
                if a <= 0 or a > F(1, 2): continue
                s = [floor(a * w + F(1, 2)) for w in W]
                e = sorted((abs(a * w - si) for w, si in zip(W, s)), reverse=True)
                if e[0] + e[1] > F(2, Q): continue
                if all(si * W[0] == s[0] * w for si, w in zip(s, W)): continue
                found.append((a, s))
                if stop_first: return found
    return found

def merges(W, s):
    """KEY-23: adjacent distinct ratios s_i/w_i -> (P,R,i,j)."""
    idx = sorted(range(len(W)), key=lambda i: F(s[i], W[i]))
    out = []
    for p, q in zip(idx, idx[1:]):
        if F(s[p], W[p]) != F(s[q], W[q]):
            out.append((W[p] + W[q], s[p] + s[q], p, q))
    return out

def child_solutions(C, Nc, dmax=120, want=6):
    """Exact brute: times a/d with all ||c t|| >= 1/Nc (all m rows incl. duplicate)."""
    sols = []
    for d in range(2, dmax + 1):
        for a in range(1, d):
            if gcd(a, d) != 1: continue
            t = F(a, d)
            if all(fold(c * t) >= F(1, Nc) for c in C):
                sols.append(t)
                if len(sols) >= want: return sols
    return sols

def run(N, Mmax, ntab, seed, require_new=True, tlimit=100):
    random.seed(seed); m = N - 1; Q = N * m // 2; H = Q ** (m - 1)
    t0 = time.time(); stats = dict(N=N, tables=0, approx=0, lifts=0, lift_fail=0, LU_lt1=0, both_fail=0, no_child=0, nearest_fail=0, one_side_only=0)
    bad = []
    while stats["tables"] < ntab and time.time() - t0 < tlimit:
        W = sorted(random.sample(range(1, Mmax + 1), m))
        if reduce(gcd, W) != 1: continue
        S = sum(W); G = sum(abs(x - y) for x, y in itertools.combinations(W, 2))
        if require_new != "any" and (m - 1) * S + G < (m - 1) * H: continue
        if require_new is True and S > H: continue
        stats["tables"] += 1
        ap = find_pair_approx(W, Q)
        if not ap:
            if require_new != "any": bad.append(("NO_APPROX_UNDER_(1)", W))
            else: stats["tables"] -= 1
            continue
        stats["approx"] += 1
        a, s = ap[0]
        e = [a * w - si for w, si in zip(W, s)]
        for (P, R, i, j) in merges(W, s)[:2]:
            C = [R * w - P * si for w, si in zip(W, s)]
            assert all(c != 0 for c in C) and C[i] == -C[j]
            sols = child_solutions(C, m)
            if not sols: stats["no_child"] += 1; continue
            for tau in sols:
                X = [frac(c * tau) for c in C]
                delta = F(1, N * m)
                Ls, Us = [], []
                for x, ek in zip(X, e):
                    if ek == 0: continue
                    lo_allow = (x - F(1, N)) / abs(ek); hi_allow = (1 - F(1, N) - x) / abs(ek)
                    if ek > 0: Us.append(hi_allow); Ls.append(lo_allow)
                    else: Us.append(lo_allow); Ls.append(hi_allow)
                L_, U_ = min(Ls), min(Us)
                if L_ + U_ < 1: stats["LU_lt1"] += 1; bad.append(("L+U<1", W, str(a), s, str(tau)))
                Pt = P * tau
                okc = []
                for c in (floor(Pt), floor(Pt) + 1):
                    h = c - Pt
                    T = frac(R * tau + a * h)
                    good = (-L_ <= h <= U_) and T != 0 and d3(W, T, N)
                    # direct check regardless of interval
                    okc.append(d3(W, T, N) and T != 0)
                stats["lifts"] += 1
                if not any(okc): stats["both_fail"] += 1; bad.append(("BOTH_FAIL", W, str(a), s, str(tau)))
                if okc[0] != okc[1]: stats["one_side_only"] += 1
                cn = floor(Pt + F(1, 2)); T = frac(R * tau + a * (cn - Pt))
                if not (T != 0 and d3(W, T, N)): stats["nearest_fail"] += 1
    stats["secs"] = round(time.time() - t0, 1)
    return stats, bad[:10]

if __name__ == "__main__":
    N = int(sys.argv[1]); Mmax = int(sys.argv[2]); ntab = int(sys.argv[3]); seed = int(sys.argv[4])
    a5 = sys.argv[5] if len(sys.argv) > 5 else "new"
    req = True if a5 == "new" else ("any" if a5 == "any" else False)
    st, bad = run(N, Mmax, ntab, seed, req)
    print(json.dumps({"stats": st, "bad": bad}, default=str))
