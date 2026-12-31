"""PT019-Q161 realize161.py -- necessary low_relation condition for an abstract L144 failure to be reachable: the plane P (rows p, q
of the 2x5 column set) is kernel(normals) with normals = [z, z2, l], z, z2 in P^perp, |z|^2 <= 5 (Z <= 5 branch, selector L156) and
|z2|^2 <= 37 (selector L131 assertion), z2 independent of z.  Counts such vectors by exhaustive search over entries |.| <= 6.
Also re-tests DS13 (range(13, 25), selector L146) on the hit.  usage: JSONL of {"cols": [...]} or stdin json list"""
import sys, json, itertools
def good(cols, ds):
    for d in ds:
        for x in range(d):
            for y in range(d):
                if all(6 * min((x * a + y * b) % d, d - (x * a + y * b) % d) > d for a, b in cols): return d, (x, y)
    return None
for line in sys.stdin:
    for cols in json.loads(line)['first']:
        p = [c[0] for c in cols]; q = [c[1] for c in cols]
        Z5 = []; Z37 = []
        for v in itertools.product(range(-6, 7), repeat=5):
            n = sum(t * t for t in v)
            if n == 0 or n > 37 or sum(a * b for a, b in zip(v, p)) or sum(a * b for a, b in zip(v, q)): continue
            (Z5 if n <= 5 else Z37).append(v)
        print(json.dumps(dict(cols=cols, perp_norm_le5=len(Z5), perp_norm_6_37=len(Z37), ds11=good(cols, (2,6,4,12,11,10,9,8,7,5,3)),
                              ds13=good(cols, range(13, 25)))))
