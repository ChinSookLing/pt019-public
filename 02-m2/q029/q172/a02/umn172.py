"""PT019-Q172-A02 task A TEST: frozen umn.construct (e1e0daeb...) vs umn_v2.construct (60cd0040...).
Independent exact oracle (no Fraction key): on the half-plane normal forms, direction a precedes b iff det(a, b) > 0
(both angles in [0, pi), so b is counter-clockwise of a by less than pi); first two distinct lines; m = a + b; w = primitive
normal; v = S w.  Checks on every input where v2 is called:
  V2-OK   v2 returns (w, v) equal to the oracle; v nonzero; |v_a| = |v_b|; no row parallel to m; w primitive.
and classifies the frozen result: same output / different output (no exception) / AssertionError (L23) / OverflowError (L14).
  A1  family S = [(x,1), (x+1,1), (2x+1,2)], x = 2^k, k = 0..70 and k = 1100 (Hesper's reproduction, Q171-A00 sec 2)
  A2  random 5-row rank-2 sets, entries up to 2^E for E in {3, 10, 30, 50, 53, 60, 64, 80, 200, 1100}
  A3  parallel-group representatives: rows l and lambda*l on one line plus three other rows, small entries
  A4  near-parallel stress: rows (x, y) and (x + d, y) with x, y large, plus three random rows
First example of every difference class is printed with the recomputation.
usage: python3 -I umn172.py FROZEN_UMN_PY UMN_V2_PY SEED"""
import sys, random, math, hashlib, importlib.util, functools
from fractions import Fraction as F


def load(path, name):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m


U1 = load(sys.argv[1], 'umn_frozen'); U2 = load(sys.argv[2], 'umn_v2')
assert hashlib.sha256(open(sys.argv[1], 'rb').read()).hexdigest().startswith('e1e0daeb')
rng = random.Random(int(sys.argv[3]))
det = lambda a, b: a[0] * b[1] - a[1] * b[0]


def norm(l): return (l[0], l[1]) if (l[1] > 0 or (l[1] == 0 and l[0] > 0)) else (-l[0], -l[1])


def oracle(S):
    reps = [(norm(l), i) for i, l in enumerate(S)]
    cmp = lambda p, q: (-1 if det(p[0], q[0]) > 0 else (1 if det(p[0], q[0]) < 0 else (-1 if p[0] < q[0] else (1 if p[0] > q[0] else 0))))
    reps.sort(key=functools.cmp_to_key(cmp)); lines = []
    for a, i in reps:
        if not lines or det(lines[-1], a) != 0: lines.append(a)
    a, b = lines[0], lines[1]; m = (a[0] + b[0], a[1] + b[1]); g = math.gcd(abs(m[0]), abs(m[1])); w = (-m[1] // g, m[0] // g)
    return a, b, m, w, [l[0] * w[0] + l[1] * w[1] for l in S]


def check_v2(S):
    w, v = U2.construct(S); a, b, m, wo, vo = oracle(S)
    assert (w, v) == (wo, vo), ('v2 != oracle', S)
    assert all(x != 0 for x in v) and all(det(m, l) != 0 for l in S) and math.gcd(abs(w[0]), abs(w[1])) == 1
    ia = [i for i, l in enumerate(S) if norm(l) == a][0]; ib = [i for i, l in enumerate(S) if norm(l) == b][0]   # the representative rows
    assert abs(v[ia]) == abs(v[ib])
    return w, v, a, b, m


ST = {}; FIRST = {}


def classify(tag, S):
    w2, v2, a, b, m = check_v2(S)
    try:
        w1, v1 = U1.construct(S); cls = 'same' if (w1, v1) == (w2, v2) else 'diff_output'
    except AssertionError: cls = 'frozen_AssertionError_L23'
    except OverflowError: cls = 'frozen_OverflowError_L14'
    ST[(tag, cls)] = ST.get((tag, cls), 0) + 1
    if cls != 'same' and cls not in FIRST:
        FIRST[cls] = (tag, S, (w2, v2, a, b, m))
    return cls


# A1
for k in list(range(0, 71)) + [1100]:
    x = 2 ** k; S = [(x, 1), (x + 1, 1), (2 * x + 1, 2)]
    cls = classify('A1', S)
    if k in (0, 51, 52, 53, 61, 62, 1100):
        w2, v2, a, b, m = check_v2(S)
        print('A1 k=%d frozen: %s; v2: a=%s b=%s (as x-offsets) w=(%d, 3x+%d) v=%s'
              % (k, cls, (a[0] - x, a[1]), (b[0] - 2 * x, b[1]), w2[0], w2[1] - 3 * x, v2))
first_bad = min((k for k in range(0, 71) if classify('A1x', [(2 ** k, 1), (2 ** k + 1, 1), (2 ** (k + 1) + 1, 2)]) != 'same'), default=None)
print('A1 first k with a frozen difference:', first_bad)

# A2
for E in (3, 10, 30, 50, 53, 60, 64, 80, 200, 1100):
    n = 0
    while n < (20000 if E <= 64 else 3000):
        S = [(rng.randint(-2 ** E, 2 ** E), rng.randint(-2 ** E, 2 ** E)) for _ in range(5)]
        if any(l == (0, 0) for l in S) or all(det(S[0], l) == 0 for l in S[1:]): continue
        classify('A2 E=%d' % E, S); n += 1

# A3
n = 0
while n < 20000:
    l = (rng.randint(-9, 9), rng.randint(-9, 9))
    if l == (0, 0): continue
    lam = rng.choice([2, 3, -1, -2, 5, 7]); S = [l, (lam * l[0], lam * l[1])] + [(rng.randint(-9, 9), rng.randint(-9, 9)) for _ in range(3)]
    if any(q == (0, 0) for q in S) or all(det(S[0], q) == 0 for q in S[1:]): continue
    rng.shuffle(S); classify('A3', S); n += 1
n = 0
while n < 20000:
    E = rng.choice([20, 40, 52, 53, 60]); l = (rng.randint(1, 2 ** E), rng.randint(1, 2 ** E)); g = math.gcd(*l); l = (l[0] // g, l[1] // g)
    lam = rng.randint(2, 2 ** 12); S = [l, (lam * l[0], lam * l[1])] + [(rng.randint(-2 ** E, 2 ** E), rng.randint(-2 ** E, 2 ** E)) for _ in range(3)]
    if any(q == (0, 0) for q in S) or all(det(S[0], q) == 0 for q in S[1:]): continue
    rng.shuffle(S); classify('A3big', S); n += 1

# A4
n = 0
while n < 20000:
    E = rng.choice([40, 50, 52, 53, 56, 60, 64]); x = rng.randint(2 ** (E - 1), 2 ** E); y = rng.randint(1, 4); d = rng.randint(1, 3)
    S = [(x, y), (x + d, y)] + [(rng.randint(-2 ** E, 2 ** E), rng.randint(-2 ** E, 2 ** E)) for _ in range(3)]
    if any(q == (0, 0) for q in S) or all(det(S[0], q) == 0 for q in S[1:]): continue
    rng.shuffle(S); classify('A4 E=%d' % E, S); n += 1

for k_ in sorted(ST): print('%-34s %s' % ('%s | %s' % k_, ST[k_]))
for cls, (tag, S, (w2, v2, a, b, m)) in sorted(FIRST.items()):
    try: r1 = U1.construct(S)
    except Exception as e: r1 = '%s: %s' % (type(e).__name__, e)
    oa = [norm(l) for l in S]
    print('FIRST %s (%s): S=%s\n   frozen -> %s\n   v2 -> a=%s b=%s m=%s w=%s v=%s\n   recompute: det(m,l)=%s; v nonzero; |v_a|=|v_b|'
          % (cls, tag, S, r1, a, b, m, w2, v2, [det(m, l) for l in S]))
print('UMN172 seed=%s: v2 equals the exact oracle and satisfies L23/L26 on every input (no exception in v2)' % sys.argv[3])
