"""PT019-Q161 resid161.py -- per-denominator residue analysis (TEST). At denominator d the goodness of a grid point depends only on
the columns mod d.  For d given, enumerate all multisets of 5 column residues in (Z/d)^2 up to sign, NONZERO mod d, and count those
with no good point co in (Z/d)^2 (good: 6*min(s, d-s) > d for s = <co,v> mod d, all five columns)."""
import sys, itertools, json
d = int(sys.argv[1])
P = [(a, b) for a in range(d) for b in range(d)]
def cls(v): return min(v, ((-v[0]) % d, (-v[1]) % d))
V = sorted({cls(v) for v in P if v != (0, 0)})
def mask(v):
    m = 0
    for i, (a, b) in enumerate(P):
        s = (a * v[0] + b * v[1]) % d
        if 6 * min(s, d - s) > d: m |= 1 << i
    return m
MK = {v: mask(v) for v in V}
fails = []
for c in itertools.combinations_with_replacement(V, 5):
    if MK[c[0]] & MK[c[1]] & MK[c[2]] & MK[c[3]] & MK[c[4]] == 0: fails.append(c)
print(json.dumps(dict(d=d, classes=len(V), multisets_nonzero=sum(1 for _ in itertools.combinations_with_replacement(V, 5)), fail=len(fails), sample=fails[:5])))
