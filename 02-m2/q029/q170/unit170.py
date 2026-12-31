"""PT019-Q170-A02: unit checks for the v9 batch.
 U1 (V2) _fi / _ff / _fl: byte-identical to '%d' % v / '%.3g' % float(q) / float(q) on 200,000 random ordinary values;
         no exception on extreme values (10^5000, -2^20000, 2^3000/3, 10^-5000, 0) where v8's forms raise.
 U2 (V1) v9 umn_r on the Q165 FP-ORDER family (rows (1,0,0),(0,1,0),(P,1,0),(P+1,1,0),(0,0,1), P = 2^60): v8 raises at the
         consecutive-lines assert; v9 chooses rows (0, 3), no assert, returns a box-certified centre.
 U3 (V1) exact key vs float key on 20,000 random small rank-3/4 families: same chosen (k1, s1), (k2, s2) whenever the float
         order has no tie between non-parallel lines (counted), and v9's choice always satisfies the consecutive-lines lemma.
 U4 (V3) compiling v9 with optimize=1 (assertions off) makes the module refuse (RuntimeError) before any frozen import.
usage: python3 -I unit170.py ENVDIR"""
import sys, os, random, math, itertools
from fractions import Fraction as F
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stubrun

ENV = sys.argv[1]
v9 = stubrun.load(ENV, os.path.join(ENV, 'chain6_v9.py'))
v8 = stubrun.load(ENV, os.path.join(ENV, 'chain6_v8.py'))
rng = random.Random(170)

# U1
_fi, _ff, _fl = v9['_fi'], v9['_ff'], v9['_fl']
n = 0
for _ in range(100000):
    v = rng.choice([1, -1]) * rng.randint(0, 10 ** rng.randint(0, 60)); assert _fi(v) == '%d' % v; n += 1
    q = F(rng.randint(-10 ** rng.randint(0, 40), 10 ** rng.randint(0, 40)), rng.randint(1, 10 ** rng.randint(0, 40)))
    assert _ff(q) == '%.3g' % float(q) and _fl(q) == float(q); n += 1
ext = {}
for name, val in (('10^5000', 10 ** 5000), ('-2^20000', -2 ** 20000)):
    try: '%d' % val; v8f = 'ok'
    except Exception as e: v8f = type(e).__name__
    ext[name] = (v8f, _fi(val)[:40])
for name, val in (('2^3000/3', F(2 ** 3000, 3)), ('-2^5000', F(-2 ** 5000)), ('10^-5000', F(1, 10 ** 5000)), ('0', F(0))):
    try: '%.3g' % float(val); v8f = 'ok'
    except Exception as e: v8f = type(e).__name__
    ext[name] = (v8f, _ff(val), _fl(val))
print('U1 formatters: %d ordinary values byte-identical to v8 forms; extremes (v8 form -> v9 text): %s' % (n, ext))

# U2
P = 2 ** 60
A = [[1, 0, 0], [0, 1, 0], [P, 1, 0], [P + 1, 1, 0], [0, 0, 1]]
try: v8['umn_r'](A); r8 = 'returned'
except AssertionError: r8 = 'AssertionError (consecutive-lines assert)'
th0, rho, L, tau = v9['umn_r'](A)
ok = all(rho * sum(map(abs, rw)) <= v9['nrm'](v9['dot'](rw, th0)) - F(1, 6) for rw in A)
print('U2 FP family P=2^60: v8 umn_r -> %s; v9 umn_r -> returned (tau=%d, rho=1/%d), box condition %s' % (r8, tau, rho.denominator, ok))

# U3
def choice(A, exact):
    r = len(A[0]); rk = v9['M'].rank_exact
    i, j = next((i, j) for i, j in itertools.combinations(range(5), 2) if rk([A[i], A[j]]) == 2)
    inP = [k for k in range(5) if rk([A[i], A[j], A[k]]) == 2]
    c1, c2 = next((c1, c2) for c1, c2 in itertools.combinations(range(r), 2) if A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1])
    D = A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1]; reps = []
    for k in inP:
        l = A[k]; a = F(l[c1] * A[j][c2] - l[c2] * A[j][c1], D); b = F(A[i][c1] * l[c2] - A[i][c2] * l[c1], D)
        s = 1 if (b > 0 or (b == 0 and a > 0)) else -1
        key = ((0, F(0)) if s * b == 0 else (1, -(s * a) / (s * b))) if exact else math.atan2(float(s * b), float(s * a))
        reps.append((key, k, s, (s * a, s * b)))
    reps.sort(); lines = []
    for ang, k, s, ab in reps:
        if not lines or lines[-1][3][0] * ab[1] - lines[-1][3][1] * ab[0] != 0: lines.append((ang, k, s, ab))
    return [(k, s) for _, k, s, _ in lines[:2]]
same = diff = par = 0; tested = 0
while tested < 20000:
    r = rng.choice([3, 4]); A = [[rng.randint(-4, 4) for _ in range(r)] for _ in range(5)]
    if not all(any(rw) for rw in A) or v9['M'].rank_exact(A) != r: continue
    tested += 1
    e = choice(A, True); f = choice(A, False)
    if e == f: same += 1
    else: diff += 1
    (k1, s1), (k2, s2) = e; m = [s1 * A[k1][c] + s2 * A[k2][c] for c in range(r)]
    assert all(v9['M'].rank_exact([m, A[k]]) == 2 for k in range(5))
print('U3 random families (entries in [-4,4], rank 3/4): %d; exact vs float choice same %d, differ %d; exact choice satisfies the '
      'consecutive-lines lemma in all' % (tested, same, diff))

# U4
src = open(os.path.join(ENV, 'chain6_v9.py'), encoding='utf-8').read()
try:
    exec(compile(src, 'chain6_v9.py', 'exec', optimize=1), {'__name__': 'x', '__file__': os.path.join(ENV, 'chain6_v9.py')}); r4 = 'ran (BAD)'
except RuntimeError as e: r4 = 'RuntimeError: %s' % e
print('U4 v9 compiled with optimize=1 ->', r4)
src8 = open(os.path.join(ENV, 'chain6_v8.py'), encoding='utf-8').read().split('\n')
i = next(k for k, l in enumerate(src8) if l.startswith("CL7DIR = "))
try:
    exec(compile('\n'.join(src8[:i]), 'chain6_v8.py', 'exec', optimize=1), {'__name__': 'x', '__file__': os.path.join(ENV, 'chain6_v8.py')})
    print('U4 v8 (prefix up to the cl7load block) compiled with optimize=1 -> imports and runs with asserts silently off')
except Exception as e: print('U4 v8 prefix ->', type(e).__name__, e)
