"""PT019-Q093 (Opus, A02): poly45 v2 (iterative egcd) -- equivalence and regression TEST harness.
Frozen ../a49/poly45.py 22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0
v2 ../a49v2/poly45.py a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e (only egcd, L6-8 -> L6-9, changed)
selector.py 43310791... and lattice.py da729a71... are byte-identical in both directories.
modes:
eq egcd triples: frozen poly45 = v2 poly45 = lattice.egcd on all |a|,|b| <= 200 and 200,000 random signed pairs
(up to 1e150, inside the frozen recursion range); explicit zero / sign cases
bytes v2 differs from the frozen file only in the egcd definition; clip/polygons/rule/area2 sources identical
rule SEED N random LLL-reduced planes and primitive (a, b): frozen rule == v2 rule (with and without prebuilt list)
degen SEED N clip() on point / segment / polygon inputs: output length <= 1 / 2 / n+1
chord SEED N (continues in part 2)
PT019-Q093-A02-SRC.md, part 2 of 6 (code indentation not preserved by the preview; text verbatim).

e() hits: denominators of X and t vs. the explicit bound 2(|a|+|b|) d_m^2 d_p (sec A.3)
long under the default recursion limit: rule on the Q087 plane with (F_n, -F_(n-1)) (standard F_0=0, F_1=1),
n = 999, 1000, 1001, 1100, 1101, 1102, 1500, 3000, 10000: frozen fails or not as printed, v2 always returns; closed certificate 6 min >= D checked on U
select DIR n.. run the selector package in DIR (a49 or a49v2) on U = F_n p - F_(n-1) q; branch and certificate"""
import sys, os, hashlib, random, math, importlib.util, inspect
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
PIN = {('a49', 'poly45.py'): '22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0',
('a49v2', 'poly45.py'): 'a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e',
('a49', 'selector.py'): '43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad',
('a49v2', 'selector.py'): '43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad',
('a49', 'lattice.py'): 'da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb',
('a49v2', 'lattice.py'): 'da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb'}
for (d, f), h in PIN.items():
assert hashlib.sha256(open(os.path.join(ROOT, d, f), 'rb').read()).hexdigest() == h, (d, f)
def load(d, f, name):
spec = importlib.util.spec_from_file_location(name, os.path.join(ROOT, d, f)); m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m); return m
P1 = load('a49', 'poly45.py', 'poly45_frozen'); P2 = load('a49v2', 'poly45.py', 'poly45_v2'); LT = load('a49', 'lattice.py', 'lattice_frozen')
PP, QQ = (0, -1, 0, 1, 0), (-1, -5, -5, -6, -8)
def mode_eq():
n = 0
for a in range(-200, 201):
for b in range(-200, 201):
x = P1.egcd(a, b); y = P2.egcd(a, b); z = LT.egcd(a, b); assert x == y == z, (a, b, x, y, z); n += 1
rng = random.Random(1)
for _ in range(200000):
a = rng.randint(-10 ** 150, 10 ** 150) // 10 ** rng.randint(0, 149); b = rng.randint(-10 ** 150, 10 ** 150) // 10 ** rng.randint(0, 149)
assert P1.egcd(a, b) == P2.egcd(a, b) == LT.egcd(a, b); n += 1
cases = {(0, 0): (0, 1, 0), (5, 0): (5, 1, 0), (-5, 0): (5, -1, 0), (0, 7): (7, 0, 1), (0, -7): (7, 0, -1),
(6, -4): None, (-6, 4): None, (-6, -4): None}
for (a, b), want in cases.items():
r = P2.egcd(a, b); assert r == P1.egcd(a, b) == LT.egcd(a, b) and r[0] == math.gcd(a, b) and r[1] * a + r[2] * b == r[0]
if want: assert r == want, (a, b, r)
print('EQ: %d pairs (all |a|,|b| <= 200 incl. zeros and both signs, + 200,000 random up to 1e150): frozen poly45.egcd, v2 '
'poly45.egcd and lattice.egcd return identical triples; explicit cases egcd(0,0)=(0,1,0), (5,0)=(5,1,0), (-5,0)=(5,-1,0), '
'(0,7)=(7,0,1), (0,-7)=(7,0,-1) and mixed signs agree' % n)
def mode_bytes():
a = open(os.path.join(ROOT, 'a49', 'poly45.py'), encoding='utf-8').read().split('\n')
b = open(os.path.join(ROOT, 'a49v2', 'poly45.py'), encoding='utf-8').read().split('\n')
assert a[:5] == b[:5] and a[8:] == b[9:] and len(b) == len(a) + 1
for fn in ('clip', 'polygons', 'rule', 'area2'):
assert inspect.getsource(getattr(P1, fn)) == inspect.getsource(getattr(P2, fn)), fn
assert P1.SIX == P2.SIX and P1.FIVE6 == P2.FIVE6
print('BYTES: v2 = frozen lines 1-5 + new egcd (4 lines, was 3) + frozen lines 9-57 unchanged; sources of clip, polygons, '
'rule, area2 and the constants SIX, FIVE6 identical; new line map: egcd L6-9, clip L10-26, polygons L27-41, rule L42-56, '
'area2 L57-58')
def rand_plane(rng):
while True:
e = rng.choice([1, 2, 3, 5, 8, 13])
v1 = [rng.randint(-e, e) for _ in range(5)]; v2 = [rng.randint(-e, e) for _ in range(5)]
if LT.dot(v1, v1) * LT.dot(v2, v2) - LT.dot(v1, v2) ** 2 == 0: continue
_, base = LT.lll([v1, v2], [v1, v2]); p, q = base
if any(x == 0 and y == 0 for x, y in zip(p, q)): continue
return tuple(p), tuple(q)
def ab_for(rng, p, q, big):
for _ in range(400):
a = rng.randint(-big, big); b = rng.randint(-big, big)
if math.gcd(a, b) == 1 and all(a * x + b * y > 0 for x, y in zip(p, q)): return a, b
return None
def mode_rule(seed, count):
rng = random.Random(seed); done = hits = 0
while done < count:
p, q = rand_plane(rng); ab = ab_for(rng, p, q, rng.choice([20, 10 ** 6, 10 ** 40]))
if not ab: continue
a, b = ab; polys = P1.polygons(p, q); assert polys == P2.polygons(p, q)
r1 = P1.rule(p, q, a, b); r2 = P2.rule(p, q, a, b); r3 = P2.rule(p, q, a, b, polys=polys)
assert r1 == r2 == r3; done += 1; hits += r1 is not None
print('RULE seed=%d: %d (plane, primitive posi (continues in part 3)
PT019-Q093-A02-SRC.md, part 3 of 6 (code indentation not preserved by the preview; text verbatim).

tive (a,b)) with |a|,|b| up to 1e40: polygons and rule outputs of frozen and v2 '
'identical in all (%d returned a time)' % (seed, count, hits))
def mode_degen(seed, count):
rng = random.Random(seed); stats = {1: 0, 2: 0, 'n': 0}
for _ in range(count):
kind = rng.choice([1, 2, 'n'])
if kind == 1: poly = [(F(rng.randint(0, 6), 6), F(rng.randint(0, 6), 6))]
elif kind == 2:
poly = [(F(rng.randint(0, 6), 6), F(rng.randint(0, 6), 6)) for _ in range(2)]
if poly[0] == poly[1]: continue
else:
# a convex polygon: square clipped by a few random strips
poly = [(F(0), F(0)), (F(1), F(0)), (F(1), F(1)), (F(0), F(1))]
for _ in range(rng.randint(0, 4)):
A, B = rng.randint(-5, 5), rng.randint(-5, 5); C = F(rng.randint(-30, 30), 6)
Q = P2.clip(poly, F(A), F(B), C)
if Q: poly = Q
A, B = rng.randint(-6, 6), rng.randint(-6, 6); C = F(rng.randint(-36, 36), 6)
out = P2.clip(poly, F(A), F(B), C); n = len(poly)
bound = 1 if n == 1 else (2 if n == 2 else n + 1)
assert len(out) <= bound, (poly, A, B, C, out)
assert all(A * x + B * y + C >= 0 for x, y in out)
stats[kind if kind in (1, 2) else 'n'] += 1
print('DEGEN seed=%d: clip on %d point, %d segment and %d polygon inputs: output length <= 1 / 2 / n+1 respectively and every '
'output vertex satisfies the half-plane, in all' % (seed, stats[1], stats[2], stats['n']))
def mode_chord(seed, count):
rng = random.Random(seed); done = 0; worst = 0.0
while done < count:
p, q = rand_plane(rng); ab = ab_for(rng, p, q, rng.choice([20, 10 ** 6, 10 ** 40]))
if not ab: continue
a, b = ab; r = P2.rule(p, q, a, b)
if r is None: continue
t, k, X, kind, deg = r
if kind != 'interp': continue
polys = dict(P2.polygons(p, q)); P = polys[k]
hs = [b * x - a * y for x, y in P]; Xm = P[hs.index(min(hs))]; Xp = P[hs.index(max(hs))]
dm = math.lcm(Xm[0].denominator, Xm[1].denominator); dp = math.lcm(Xp[0].denominator, Xp[1].denominator)
lam = 12 * max(map(abs, p)) * max(map(abs, q))
bnd = 2 * (abs(a) + abs(b)) * dm * dm * dp
dX = math.lcm(X[0].denominator, X[1].denominator)
assert dX <= bnd and bnd <= 2 * (abs(a) + abs(b)) * lam ** 3 and dm <= lam and dp <= lam
assert t.denominator <= dX and 0 <= t < 1 and all(0 <= c <= 1 for c in X)
worst = max(worst, math.log2(dX) / math.log2(bnd)); done += 1
print('CHORD seed=%d: %d interpolated hits (|a|,|b| up to 1e40): vertex denominators <= 12|p|inf|q|inf; X in [0,1]^2; '
'lcm den(X) <= 2(|a|+|b|) d_m^2 d_p <= 2(|a|+|b|) (12|p|inf|q|inf)^3; den(t) <= den(X); max log-ratio %.3f'
% (seed, count, worst))
def fib_list(n):
# standard indexing F_0 = 0, F_1 = 1 (Q087's crash.py used fib[0] = fib[1] = 1, i.e. its F_n is the standard F_(n+1))
f = [0, 1]
while len(f) <= n: f.append(f[-1] + f[-2])
return f
def closed_ok(U, t):
n, d = t.numerator, t.denominator
return all(6 * min(u * n % d, d - u * n % d) >= d for u in U)
def mode_long():
assert sys.getrecursionlimit() == 1000
fib = fib_list(10001); rows = []
for n in (999, 1000, 1001, 1100, 1101, 1102, 1500, 3000, 10000):
a, b = fib[n], -fib[n - 1]; U = [a * x + b * y for x, y in zip(PP, QQ)]; assert all(u > 0 for u in U)
try:
P1.rule(PP, QQ, a, b); fr = 'returned'
except RecursionError:
fr = 'RecursionError'
r = P2.rule(PP, QQ, a, b); assert r is not None and closed_ok(U, r[0])
rows.append('LONG n=%d (a=F_%d, b=-F_%d; U up to %d bits): frozen rule %s; v2 rule returns t with a %d-bit denominator, closed certificate 6 min >= D holds on U'
% (n, n, n - 1, max(U).bit_length(), fr, r[0].denominator.bit_length()))
print('recursion limit %d; Fibonacci indexing F_0=0, F_1=1' % sys.getrecursionlimit()); print('\n'.join(rows))
def mode_select(d, ns):
assert sys.getrecursionlimit() == 1000
sys.path.insert(0, os.path.join(ROOT, d))
import selector as S
assert hashlib.sha256(open(S.__file__, 'rb').read()).hexdigest() == PIN[(d, 'selector.py')]
import poly45
assert hashlib.sha256(open(poly45.__file__, 'rb').read()).hexdigest() == PIN[(d, 'poly45.py')]
fib = fib_list(max(ns) + 1)
for n in ns:
U = [fib[n] * x - fib[n - 1] * y for x, y in zip(PP, QQ)]
try:
r = S.select(U); ok = closed_ok(U, r.time)
res = 'branch=%s Z=%s D=%s, closed certificate %s' % (r.branch, r.shortest_relation_squared, r.plane_determinant, 'OK' if ok else 'FAIL')
assert ok
except RecursionError:
res = 'RecursionError'
print('SELECT %s n=%d (U = F_%d p - F_%d q, up to %d bits): %s' % (d, n, n, n - 1, max(U).bit_length(), res), flush=True)
if __name__ == '__main__':
a = sys.argv[1:]
if a[0] == 'select': mode_select(a[1], [int(x) for x in a[2:]])
else:
{'eq': lambda: mode_eq(), 'bytes': la (continues in part 4)
PT019-Q093-A02-SRC.md, part 4 of 6. (The first line below completes the line left open at the end of part 3: "{'eq': lambda: mode_eq(), " + the 'bytes' entry.)

'bytes': lambda: mode_bytes(), 'rule': lambda: mode_rule(int(a[1]), int(a[2])),
'degen': lambda: mode_degen(int(a[1]), int(a[2])), 'chord': lambda: mode_chord(int(a[1]), int(a[2])),
'long': lambda: mode_long()}[a[0]]()
