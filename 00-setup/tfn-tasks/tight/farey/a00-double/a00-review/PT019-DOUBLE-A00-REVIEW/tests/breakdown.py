#!/usr/bin/env python3
# PT-019 · DOUBLE · A02 · double_test.py（TEST，仅标准库，精确分数）
import math, random
from fractions import Fraction as F
random.seed(24)
nd = lambda x: min(x % 1, 1 - x % 1)
def d1(strict, trials=20000, kodd=False):
    bad = 0; used = 0; details={}
    for _ in range(trials):
        N = random.randint(3, 14); k = random.choice([1, 3, 5] if kodd else [2, 4, 6]); D = random.randint(2, 60)
        t, s = F(random.randint(0, D-1), D), F(random.randint(1, D-1), D)
        V = [random.randint(1, 80) for _ in range(N-1)]
        if not kodd and k > N-1: continue
        Bn = random.randint(0, min(k, N-1)); Bv, Cv = V[:Bn], V[Bn:]
        T = [t+j*s for j in range(k)]+[2*t+(k-1)*s]
        ok1 = lambda v, r: N*nd(r*v*s) > (3 if r % 2 else 2) if strict else N*nd(r*v*s) >= (3 if r % 2 else 2)
        safe = (lambda v, x: N*nd(v*x) > 1) if strict else (lambda v, x: N*nd(v*x) >= 1)
        if not all(ok1(v, r) for v in Bv for r in range(1, k)): continue
        if not all(safe(v, x) for v in Cv for x in T): continue
        used += 1; f=not any(all(safe(v, x) for v in V) for x in T); bad+=f; c,b=details.get(k,(0,0));details[k]=(c+1,b+f)
    return used, bad, details
for st in (False, True): print("D1", "strict" if st else "closed", "cases meeting hypotheses, failures:", d1(st))
print("D1 with odd k (closed), cases, failures:", d1(False, 40000, True))
