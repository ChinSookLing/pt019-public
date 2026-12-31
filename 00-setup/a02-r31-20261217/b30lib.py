"""PT019-R30-A02 TEST for C14b (R24 sec. 3-4 'blocks'): contiguous DP (R24 sec. 4) vs subset DP (C14b', this round),
forward execution by 'jump to the slowest failing row's next alpha' (R24 sec. 3), D3 check of the final time,
and jump counts against the R24 bound sum F_r.  Exact Fractions; deterministic LCG.  python3 -I b30.py"""
from fractions import Fraction as F
from math import gcd, floor, ceil
from functools import reduce
from itertools import combinations

def frac(x): return x - floor(x)

def L_of(W, T, N):                         # R24 sec. 4 upper bound L (r = 1 exact form), None if the threshold fails
    lam = F(2, N); r = len(W); Sw = sum(W)
    P = r * lam + T * Sw
    if P > 1 - F(1, N): return None
    if r == 1:
        w = W[0]; return (lam + w * T) / w
    den = 1 - r * lam - T * Sw
    if den <= 0: return None
    return (1 - lam) * (lam * sum(F(1, w) for w in W) + r * T) / den

def dp_contig(U, N):                       # suffix DP over sorted U: best[i] = (cost, j) for U[i:]
    n = len(U); best = [None] * (n + 1); best[n] = (F(0), None)
    for i in range(n - 1, -1, -1):
        opt = None
        for j in range(i + 1, n + 1):
            if best[j] is None: continue
            T = best[j][0]; L = L_of(U[i:j], T, N)
            if L is None: continue
            c = T + L
            if opt is None or c < opt[0]: opt = (c, j)
        best[i] = opt
    if best[0] is None: return None
    plan = []; i = 0
    while i < n: j = best[i][1]; plan.append((U[i:j], best[j][0])); i = j
    return plan                            # list of (group, T_inner) from outermost to innermost

def dp_subset(U, N):
    n = len(U); full = (1 << n) - 1
    cost = {0: (F(0), None)}
    for mask in range(1, full + 1):        # increasing popcount order is implied by numeric order of submasks
        opt = None; sub = mask
        while sub:
            rest = mask ^ sub
            if rest in cost and cost[rest] is not None:
                T = cost[rest][0]; W = [U[k] for k in range(n) if sub >> k & 1]
                L = L_of(W, T, N)
                if L is not None:
                    c = T + L
                    if opt is None or c < opt[0] or (c == opt[0] and sub < opt[1]): opt = (c, sub)
            sub = (sub - 1) & mask
        cost[mask] = opt
    if cost[full] is None: return None
    plan = []; mask = full
    while mask:
        sub = cost[mask][1]; rest = mask ^ sub
        plan.append(([U[k] for k in range(n) if sub >> k & 1], cost[rest][0])); mask = rest
    return plan

def execute(plan, N):                      # forward: outermost group first; returns (t, jumps)
    a = F(1, 2 * N * max(max(g) for g, _ in plan) + 1)   # any start > 0
    x = a; jumps = 0; al = F(1, N)
    for (W, T) in plan:
        while True:
            bad = [w for w in W if not (al <= frac(w * x) <= 1 - al - w * T)]
            if not bad: break
            w = min(bad); ph = frac(w * x)
            x = (floor(w * x) + (al if ph < al else 1 + al)) / w      # next point with phase alpha for the slowest failing row
            jumps += 1
    return x, jumps

def accept(V, N, t):
    t = frac(t); a, D = t.numerator, t.denominator
    return 0 < a < D and all(N * min((a * v) % D, (-a * v) % D) >= D for v in V)

def Fbound(n, N):
    Fj = 0
    for j in range(1, n + 1):
        Mj = (j * N) // 4 + 1; Fj = Mj + (Mj + 1) * Fj
    return Fj

