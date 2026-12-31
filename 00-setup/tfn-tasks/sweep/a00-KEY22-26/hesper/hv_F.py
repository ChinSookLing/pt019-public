"""A03 hv_F: KEY-26 on random tables that FAIL the KEY-23 approximation (no non-parallel alpha,s with
pairwise |e_i|+|e_j|<=2/Q). Checks: §3 separation (every k!=l mod M has some coordinate fold > 1/Q),
height M <= H (box remark), §4 every residue has a representative with ||p||_inf <= L (own BFS; also own
exact minimal-l_inf radius), §5 the cycle relations generate the WHOLE relation lattice (Gram det of an
echelon basis == sum w^2), generator lengths <= 2L+1 / d(2L+1)."""
from hvlib import *
from hv_B import find_pair_approx
import random, sys, json, time
from collections import deque

def echelon(rows):
    rows = [r[:] for r in rows if any(r)]
    basis = []; col = 0; ncol = len(rows[0]) if rows else 0
    while rows and col < ncol:
        piv = [r for r in rows if r[col] != 0]
        rest = [r for r in rows if r[col] == 0]
        while len(piv) > 1:
            piv.sort(key=lambda r: abs(r[col]))
            p = piv[0]; new = [p]
            for r in piv[1:]:
                q = r[col] // p[col]; r2 = [x - q * y for x, y in zip(r, p)]
                (new if r2[col] != 0 else rest).append(r2)
            piv = new
        if piv: basis.append(piv[0])
        rows = [r for r in rest if any(r)]; col += 1
    return basis

def det(M):
    M = [[F(x) for x in r] for r in M]; n = len(M); d = F(1)
    for i in range(n):
        p = next((k for k in range(i, n) if M[k][i] != 0), None)
        if p is None: return F(0)
        if p != i: M[i], M[p] = M[p], M[i]; d = -d
        d *= M[i][i]
        for k in range(i + 1, n):
            f = M[k][i] / M[i][i]
            M[k] = [a - f * b for a, b in zip(M[k], M[i])]
    return d

def check(W, N):
    m = N - 1; d = m - 1; Q = N * m // 2; H = Q ** (m - 1); M = W[-1]; B = 2 * Q
    r = 1
    while 4 ** r < 8 * d: r += 1
    L = r * (B - 1)
    sep = min(max(fold(F(w * k, M)) for w in W[:d]) for k in range(1, M))
    res = {"W": W, "M": M, "H": H, "L": L, "sep_ok": sep > F(1, Q), "M<=H": M <= H}
    # BFS reps (l1-shortest) and their l_inf
    rep = {0: [0] * d}; dq = deque([0])
    while dq:
        a = dq.popleft()
        for j in range(d):
            for e in (1, -1):
                b = (a + e * W[j]) % M
                if b not in rep:
                    rep[b] = rep[a][:]; rep[b][j] += e; dq.append(b)
    res["all_residues"] = len(rep) == M
    res["maxrep"] = max(abs(x) for p in rep.values() for x in p)
    gens = []
    for a in range(M):
        for j in range(d):
            b = (a + W[j]) % M
            u = [rep[a][i] + (1 if i == j else 0) - rep[b][i] for i in range(d)]
            z = sum(W[i] * u[i] for i in range(d)); assert z % M == 0
            u.append(-z // M); assert sum(x * y for x, y in zip(W, u)) == 0
            if any(u): gens.append(u)
    res["maxgen_first_d"] = max(abs(x) for g in gens for x in g[:d])
    res["maxgen_last"] = max(abs(g[-1]) for g in gens)
    bas = echelon(gens)
    res["rank"] = len(bas)
    G = [[sum(a * b for a, b in zip(x, y)) for y in bas] for x in bas]
    res["gram_det_eq_norm2"] = det(G) == sum(w * w for w in W)
    res["bounds_ok"] = res["maxrep"] <= L and res["maxgen_first_d"] <= 2 * L + 1 and res["maxgen_last"] <= d * (2 * L + 1)
    return res

random.seed(int(sys.argv[1])); t0 = time.time(); tl = float(sys.argv[2])
st = dict(tested=0, failing=0, sep_bad=0, box_bad=0, bound_bad=0, gen_bad=0, maxrep=0); bad = []
byN = {}
while time.time() - t0 < tl:
    N = random.choice([5, 6, 7, 8]); m = N - 1; Q = N * m // 2
    W = sorted(random.sample(range(1, {5: 60, 6: 60, 7: 50, 8: 45}[N]), m))
    if reduce(gcd, W) != 1: continue
    st["tested"] += 1
    if find_pair_approx(W, Q): continue
    st["failing"] += 1; byN[N] = byN.get(N, 0) + 1
    r = check(W, N)
    st["maxrep"] = max(st["maxrep"], r["maxrep"])
    if not r["sep_ok"]: st["sep_bad"] += 1; bad.append(r)
    if not r["M<=H"]: st["box_bad"] += 1; bad.append(r)
    if not r["bounds_ok"]: st["bound_bad"] += 1; bad.append(r)
    if not (r["rank"] == m - 1 and r["gram_det_eq_norm2"] and r["all_residues"]): st["gen_bad"] += 1; bad.append(r)
st["byN"] = byN; st["secs"] = round(time.time() - t0, 1)
# designated hard tables
hard = [([1, 3, 4, 5], 5), ([1, 3, 4, 5, 9], 6), ([2, 7, 10, 12, 13, 16], 7), ([1, 16, 17, 19, 21, 23, 30], 8)]
hd = []
for W, N in hard:
    q = N * (N - 1) // 2
    r = check(W, N); r["has_approx"] = bool(find_pair_approx(W, q)); hd.append(r)
print(json.dumps({"stats": st, "bad": bad[:5], "hard": hd}, default=str))
