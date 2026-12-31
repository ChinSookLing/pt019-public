"""A03 (Hesper) KEY-14 check (a): author seven.py used ONLY as a black-box oracle (its seven() function);
every output is checked by A03's own exact D3 test (threshold 1/7, equality legal, integers only).
  all <maxv> <i> <n> : chunk i of n of all non-decreasing primitive 6-tuples <= maxv (repeats allowed)
  rand <N> <seed>    : random signed / large (to 1e12) inputs with repeats and common factors
  r1 <N> <seed> / r2 <N> <seed> : exactly one / two multiples of 7, heights up to 4,084,101
"""
import sys, itertools, math, random, collections, time
from fractions import Fraction
sys.path.insert(0, '/workspace/work/sweep/key14/a00/PT019-KEY-14-A00')
import seven as AUTHOR   # black box only
H = 21**5
def d3(W, t):
    if not isinstance(t, Fraction): return False
    a, d = t.numerator, t.denominator
    if not (0 < a < d): return False
    for v in W:
        r = (a * v) % d
        if 7 * min(r, d - r) < d: return False
    return True
def run(tables, tag):
    cnt = collections.Counter(); bad = []; n = 0; maxd = 0; t0 = time.time()
    for W in tables:
        n += 1
        try:
            t, why = AUTHOR.seven(list(W))
        except Exception as e:
            bad.append((W, 'EXC', repr(e)[:80])); continue
        if not d3(W, t): bad.append((W, 'D3FAIL', str(t)))
        cnt[why] += 1; maxd = max(maxd, t.denominator)
    print(tag, 'tables', n, 'failures', len(bad), sorted(cnt.items()), 'max denominator', maxd, '%.0fs' % (time.time()-t0), flush=True)
    for b in bad[:20]: print('  BAD', b)
mode = sys.argv[1]
if mode == 'all':
    mx, i, k = map(int, sys.argv[2:5])
    T = (c for idx, c in enumerate(c for c in itertools.combinations_with_replacement(range(1, mx+1), 6)
                                   if math.gcd(*c) == 1) if idx % k == i)
    run(T, 'all<=%d chunk %d/%d' % (mx, i, k))
elif mode == 'rand':
    N, seed = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
    def gen():
        kind = rng.randrange(6)
        Hh = rng.choice([10**3, 10**6, 10**9, 10**12])
        W = [rng.randrange(1, Hh) for _ in range(6)]
        if kind == 1:
            for _ in range(rng.randrange(1, 4)): W[rng.randrange(6)] = W[rng.randrange(6)]
        elif kind == 2:
            g = rng.randrange(2, 10**4); W = [max(1, w // g) * g for w in W]
        elif kind == 3:   # r multiples of 7 forced (r=1..5), rest coprime to 7
            W = [w + (1 if w % 7 == 0 else 0) for w in W]
            for j in rng.sample(range(6), rng.randrange(1, 6)): W[j] = 7 * rng.randrange(1, Hh // 7 + 2)
        elif kind == 4:   # big gcd times small table
            g = rng.randrange(1, 10**6); W = [g * rng.randrange(1, 60) for _ in range(6)]
        elif kind == 5:   # one or two 7-multiples, small heights (below descent)
            W = [w % 5000 + 1 for w in W]; W = [w + (1 if w % 7 == 0 else 0) for w in W]
            for j in rng.sample(range(6), rng.choice([1, 2])): W[j] = 7 * rng.randrange(1, 700)
        return tuple(w * rng.choice([1, -1]) for w in W)
    run((gen() for _ in range(N)), 'random signed/large N=%d seed=%d' % (N, seed))
elif mode in ('r1', 'r2'):
    N, seed = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed); r = int(mode[1])
    ONEP = (13, 19, 5, 31, 37); TWO = (5, 13, 17, 19, 29, 31, 37, 41, 43)
    def gen():
        kind = rng.randrange(3)
        def outer():
            x = rng.randrange(1, H + 1)
            while x % 7 == 0: x = rng.randrange(1, H + 1)
            return x
        A = [rng.randrange(1, H // 7 + 1) for _ in range(r)]
        if kind == 1:   # push the multiple(s) toward later q in the list
            if r == 1:
                m = rng.randrange(1, 5); a = math.prod(ONEP[:m]); A[0] = a * rng.randrange(1, H // (7 * a) + 1)
            else:
                m = rng.randrange(1, 9); a = b = 1
                for p in TWO[:m]:
                    if a <= b: a *= p
                    else: b *= p
                if 7 * max(a, b) <= H: A = [a * rng.randrange(1, H // (7 * a) + 1), b * rng.randrange(1, H // (7 * b) + 1)]
        W = [7 * x for x in A] + [outer() for _ in range(6 - r)]
        if kind == 2:   # repeats among outer rows
            W[-1] = W[-2]
        rng.shuffle(W)
        return tuple(W)
    run((gen() for _ in range(N)), 'targeted r=%d heights<=%d N=%d seed=%d' % (r, H, N, seed))
