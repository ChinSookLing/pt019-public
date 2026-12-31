"""PT019-Q122 (Hesper) linecheck122.py -- mechanical check of the A49 file:line references in v0.6 (SHA + token)."""
import hashlib, sys
R = '/workspace/work/pt019/q109/run/ext/a49v2/'
SHA = {R + 'selector.py': '43310791', R + 'lattice.py': 'da729a71', R + 'poly45.py': 'a9ce1a4c',
       '/workspace/work/pt019/q109/chain6_v6.py': '522794c9', '/workspace/work/pt019/q109/run/cl7/cl7load.py': '7272416b'}
REFS = [('selector.py', 85, 'def centre_grid'), ('selector.py', 88, 'for d in denominators'), ('selector.py', 89, 'F(d//2,d)-F(1,6)<=best'),
        ('selector.py', 92, 'product(range(d),repeat=len(base))'), ('selector.py', 94, 'for col in cols'), ('selector.py', 122, 'def low_relation'),
        ('selector.py', 129, 'z2=sub(lifts[0],z'), ('selector.py', 133, 'W=kernel(normals)'), ('selector.py', 135, 'centre_grid(W,(2,6,4,12,11,10,9,8,7,5,3))'),
        ('selector.py', 143, 'reduced_plane(kernel(normals))'), ('selector.py', 144, 'centre_grid([p,q],(2,6,4,12,11,10,9,8,7,5,3))'),
        ('selector.py', 146, 'centre_grid([p,q],range(13,25))'), ('selector.py', 150, "'plane-low'"), ('selector.py', 106, 'def plane_time'),
        ('selector.py', 115, 'def reduced_plane'), ('selector.py', 178, 'MIDDLE_BOUNDS[Z]'), ('selector.py', 179, "'plane-middle'"),
        ('selector.py', 18, 'MIDDLE_BOUNDS = {6:647,7:4630'), ('selector.py', 182, 'def select'), ('selector.py', 213, "__main__"),
        ('lattice.py', 41, 'def affine_integer'), ('lattice.py', 68, 'base = base[1:]'), ('lattice.py', 118, 'def lll'),
        ('lattice.py', 124, 'while k<len(rows)'), ('lattice.py', 130, 'sizes[k] >= (delta-mu[k][k-1]**2)*sizes[k-1]'),
        ('lattice.py', 24, 'while b'), ('lattice.py', 110, 'while pts[i][j]'),
        ('poly45.py', 6, 'def egcd'), ('poly45.py', 8, 'while b'), ('poly45.py', 10, 'def clip'), ('poly45.py', 27, 'def polygons'),
        ('poly45.py', 33, 'lo = ceil(min(vals) - FIVE6)'), ('poly45.py', 36, 'for ki in range(lo, hi + 1)'), ('poly45.py', 37, 'clip(P'),
        ('poly45.py', 42, 'def rule'), ('poly45.py', 45, 'for k, P in'), ('chain6_v6.py', 227, 'CL.a49_select'), ('cl7load.py', 343, 'class CL7')]
def path(f):
    for p in SHA:
        if p.endswith('/' + f): return p
bad = 0
for p, h in SHA.items():
    got = hashlib.sha256(open(p, 'rb').read()).hexdigest(); ok = got.startswith(h); bad += not ok
    print('SHA %s %s %s' % ('ok ' if ok else 'BAD', got, p))
for f, ln, tok in REFS:
    line = open(path(f)).read().split('\n')[ln - 1]; ok = tok in line; bad += not ok
    print('%s %s:L%d %r' % ('ok ' if ok else 'BAD', f, ln, tok) + ('' if ok else '  -> ' + line.strip()[:90]))
print('refs %d, SHA files %d, failures %d' % (len(REFS), len(SHA), bad)); sys.exit(1 if bad else 0)
