"""A03 hv_E2: KEY-25 §2 equality analysis on real KEY-23 instances: whenever the lift window has
L+U == 1 exactly, check max|e| = 1/Q and both limiting rows at |e| = 1/Q; count instances where the
parent has no strict lift (window open interior has no lattice point)."""
from hvlib import *
from hv_B import find_pair_approx, merges, child_solutions
import random, sys, json, time
def frac(x): return x - floor(x)
random.seed(int(sys.argv[1])); t0 = time.time()
st = dict(inst=0, eq1=0, eq1_viol=0, closed_only=0, closed_only_viol=0); ex = []
while time.time() - t0 < float(sys.argv[2]):
    N = random.choice([4, 5, 6]); m = N - 1; Q = N * m // 2
    W = sorted(random.sample(range(1, {4: 40, 5: 40, 6: 25}[N]), m))
    if reduce(gcd, W) != 1: continue
    for a, s in find_pair_approx(W, Q, stop_first=False)[:6]:
        e = [a * w - si for w, si in zip(W, s)]
        for P, R, i, j in merges(W, s):
            C = [R * w - P * si for w, si in zip(W, s)]
            for tau in child_solutions(C, m, dmax=50, want=5):
                st["inst"] += 1
                X = [frac(c * tau) for c in C]
                Ls, Us = [], []
                for x, ek in zip(X, e):
                    if ek == 0: continue
                    lo = (x - F(1, N)) / abs(ek); hi = (1 - F(1, N) - x) / abs(ek)
                    (Us if ek > 0 else Ls).append(hi); (Ls if ek > 0 else Us).append(lo)
                L, U = min(Ls), min(Us)
                Pt = P * tau
                # strict lift exists iff an integer c with -L < c-Pt < U
                strict = any(-L < c - Pt < U for c in range(floor(Pt - L) - 1, ceil(Pt + U) + 2))
                if L + U == 1:
                    st["eq1"] += 1
                    if max(abs(x) for x in e) != F(1, Q): st["eq1_viol"] += 1; ex.append(("eq1", W, str(a), s, str(tau)))
                if not strict:
                    st["closed_only"] += 1
                    v = []
                    if not (L == U == F(1, 2)): v.append("L=U=1/2")
                    if frac(Pt) != F(1, 2): v.append("Ptau")
                    if max(abs(x) for x in e) != F(1, Q): v.append("max|e|")
                    if v: st["closed_only_viol"] += 1; ex.append(("closed", W, str(a), s, P, R, str(tau), v))
st["secs"] = round(time.time() - t0, 1)
print(json.dumps({"stats": st, "ex": ex[:10]}, default=str))
