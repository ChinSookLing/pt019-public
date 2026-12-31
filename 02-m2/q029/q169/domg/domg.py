"""PT019 Q169 §4 DOM-g upstream normalisation (Hesper, TEST). WEB OFF, stdlib only.
normalise(u) -> (g, v) with v = u/g primitive; lift(a, D, g) -> (a, g*D).
Lemma: if 0<a<D and N*min(a v_i mod D, D - a v_i mod D) >= D for all i, then for u_i = g v_i,
a u_i mod gD = g*(a v_i mod D), so N*min(.) >= gD holds; t = a/(gD) = t'/g."""
from math import gcd
from functools import reduce
def normalise(u):
    g = reduce(gcd, u); assert g > 0
    return g, [x // g for x in u]
def lift(a, D, g): return a, g * D
def check(u, a, D, N):
    return 0 < a < D and all(N * min(a * x % D, D - a * x % D) >= D for x in u)
if __name__ == '__main__':
    import random
    R = random.Random(169); tested = 0
    for _ in range(4000):
        n = R.choice([5, 6]); N = n + 1
        v = sorted(R.sample(range(1, 40), n))
        if reduce(gcd, v) != 1: continue
        hit = None
        for D in range(2, 400):           # comparison scan only, to get a witness for the lemma test
            for a in range(1, D):
                if gcd(a, D) == 1 and check(v, a, D, N): hit = (a, D); break
            if hit: break
        if not hit: continue
        g = R.randint(2, 50); u = [g * x for x in v]
        g2, v2 = normalise(u); assert g2 == g and v2 == v
        a, D = lift(*hit, g); assert check(u, a, D, N); tested += 1
    print('DOM-g lemma TEST: %d cases, 0 violations' % tested)
