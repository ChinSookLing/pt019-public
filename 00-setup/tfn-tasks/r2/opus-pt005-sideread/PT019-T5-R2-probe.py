import sys, random, itertools
sys.path.insert(0, sys.argv[1])
import PT019_TFN_F_v02 as f
from fractions import Fraction as Q
from math import gcd
from collections import Counter
rng = random.Random(20261223)
def branches(V):
    pair, path = f.attempt(V)
    return pair, [p[2] for p in path]
# (1) adjacent ratio >= 2 (after sort/dedup): every level A?
bad = 0; tot = 0; lastc = Counter()
for _ in range(20000):
    d = rng.randint(1, 10); u = [rng.randint(1, 50)]
    for _ in range(d - 1): u.append(u[-1] * 2 + rng.choice([0, 0, 1, rng.randint(0, 5 * u[-1])]))
    pair, br = branches(tuple(u)); tot += 1
    if pair is None or any(b != 'A' for b in br): bad += 1
    lastc[br[-1]] += 1
print("ratio>=2 lists:", tot, "not-all-A:", bad, dict(lastc))
# exact ratio 2 (equality in reserve test)
for d in range(1, 15):
    V = tuple(2 ** k for k in range(d)); pair, br = branches(V)
    assert pair is not None and all(b == 'A' for b in br), (d, br)
print("powers of 2, d=1..14: all A")
# ratio slightly below 2 : does A fail?
cnt = Counter()
for _ in range(5000):
    d = rng.randint(3, 8); u = [rng.randint(20, 60)]
    for _ in range(d - 1): u.append(2 * u[-1] - rng.randint(1, 3))
    cnt[branches(tuple(u))[1][-1]] += 1
print("ratio just below 2, last-level branch:", dict(cnt))
# (2) two speeds: which branch at last level, any D/D'/MISS?
c2 = Counter()
for a in range(1, 200):
    for b in range(a + 1, 200):
        if gcd(a, b) != 1: continue
        c2[branches((a, b))[1][-1]] += 1
print("p=2 primitive a<b<200:", dict(c2))
c3 = Counter()
for a, b, c in itertools.combinations(range(1, 41), 3):
    if gcd(gcd(a, b), c) != 1: continue
    c3[branches((a, b, c))[1][-1]] += 1
print("p=3 primitive <=40:", dict(c3))
