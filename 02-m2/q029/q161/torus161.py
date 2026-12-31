"""PT019-Q161 torus161.py -- L146 reachability, abstract stage (TEST). centre_grid(base, ds) returns c None iff for every d in ds
there is no grid point x = (co/d)·base (co in [0,d)^2) whose five coordinates all satisfy min(x_i mod 1, 1 - x_i mod 1) > 1/6
(with best = 0 the early break is 6*min_residue <= d).  This depends only on the five columns v_j in Z^2 of the 2x5 basis:
coordinate j of x is <co, v_j>/d.  Exact integer test: point co/d is good for v iff 6*min(<co,v> mod d, d - .) > d.
For each column v the good set over G = {(d, co)} is a bitmask; c None at L144 iff AND of the five masks over d in DS11 is 0.
Enumerates all multisets of 5 nonzero columns with entries in [-K, K] up to sign (sign of a column does not change goodness)."""
import sys, itertools, json
K = int(sys.argv[1]); DS11 = (2, 6, 4, 12, 11, 10, 9, 8, 7, 5, 3); DS13 = tuple(range(13, 25))
def grid(ds): return [(d, a, b) for d in ds for a in range(d) for b in range(d)]
G11, G13 = grid(DS11), grid(DS13)
def mask(v, G):
    m = 0
    for i, (d, a, b) in enumerate(G):
        s = (a * v[0] + b * v[1]) % d
        if 6 * min(s, d - s) > d: m |= 1 << i
    return m
V = sorted({max(v, (-v[0], -v[1])) for v in itertools.product(range(-K, K + 1), repeat=2) if v != (0, 0)})
M11 = {v: mask(v, G11) for v in V}; M13 = {v: mask(v, G13) for v in V}
fail11 = []; tot = 0
for combo in itertools.combinations_with_replacement(V, 5):
    tot += 1
    m = M11[combo[0]] & M11[combo[1]] & M11[combo[2]] & M11[combo[3]] & M11[combo[4]]
    if m == 0:
        # rank 2 needed for a plane basis
        if any(combo[i][0] * combo[j][1] - combo[i][1] * combo[j][0] for i in range(5) for j in range(i + 1, 5)):
            m13 = M13[combo[0]] & M13[combo[1]] & M13[combo[2]] & M13[combo[3]] & M13[combo[4]]
            fail11.append((combo, int(m13 != 0)))
print(json.dumps(dict(K=K, columns=len(V), multisets=tot, rank2_fail_DS11=len(fail11),
                      of_which_DS13_finds=sum(f[1] for f in fail11))))
with open('torus_K%d.jsonl' % K, 'w') as f:
    for c, x in fail11: f.write(json.dumps(dict(cols=c, ds13=x)) + '\n')
