"""PT019-Q130 (Hesper) tight130.py -- exhaustive search of six-speed sets u (strictly increasing, gcd 1, u6 <= MAX) whose exact
lonely-runner gap max_t min_l ||t u_l|| equals 1/7 (tight: every closed witness has 7 min = D).  Uses the standard fact that the
maximum of min_l ||t u_l|| is attained at some t = a/(u_i + u_j) (i <= j).  Integer arithmetic only.  TEST helper."""
import sys, itertools
from math import gcd
MAX = int(sys.argv[1]) if len(sys.argv) > 1 else 16
out = []
for u in itertools.combinations(range(1, MAX + 1), 6):
    g = 0
    for v in u: g = gcd(g, v)
    if g != 1: continue
    best = 0; beat = False
    Ds = sorted(set(u[i] + u[j] for i in range(6) for j in range(i, 6)))
    for D in Ds:
        for a in range(1, D):
            m = min(min(a * v % D, D - a * v % D) for v in u)
            if 7 * m > D: beat = True; break
        if beat: break
    if not beat: out.append(u)
for u in out: print(','.join(map(str, u)))
sys.stderr.write('tight sets with u6 <= %d: %d\n' % (MAX, len(out)))
