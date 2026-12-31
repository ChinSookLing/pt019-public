"""A03 (Hesper) KEY-13 check (a): author six.py used ONLY as a black-box oracle (its six() function);
every output is checked by A03's own exact D3 test below (integers only).
  mode all  <i> <n> : chunk i of n of all non-decreasing primitive 5-tuples <=40 (repeats allowed)
  mode overlap      : the 2,433 overlap tables (n6allin/overlap.txt)
  mode rand <N> <seed>: random signed / large (to 1e12) inputs with repeats and common factors
"""
import sys, itertools, math, random, collections
from fractions import Fraction
sys.path.insert(0, '/workspace/work/sweep/key13/a00/PT019-KEY-13-A00')
import six as AUTHOR   # black box only

def d3(W, t):
    # own check: t=a/d in lowest terms, 0<a<d, 6*min(a v mod d, d - a v mod d) >= d for every row
    if not isinstance(t, Fraction): return False
    a, d = t.numerator, t.denominator
    if not (0 < a < d): return False
    for v in W:
        r = (a * v) % d
        if 6 * min(r, d - r) < d: return False
    return True

def run(tables, tag):
    cnt = collections.Counter(); bad = []; n = 0; maxd = 0
    for W in tables:
        n += 1
        try:
            t, why = AUTHOR.six(list(W))
        except Exception as e:
            bad.append((W, 'EXC', repr(e)[:80])); continue
        if not d3(W, t): bad.append((W, 'D3FAIL', str(t)))
        cnt[why] += 1; maxd = max(maxd, t.denominator)
    print(tag, 'tables', n, 'failures', len(bad), sorted(cnt.items()), 'max denominator', maxd)
    for b in bad[:20]: print('  BAD', b)
    return n, bad

mode = sys.argv[1]
if mode == 'all':
    i, k = int(sys.argv[2]), int(sys.argv[3])
    T = (c for idx, c in enumerate(c for c in itertools.combinations_with_replacement(range(1, 41), 5)
                                   if math.gcd(*c) == 1) if idx % k == i)
    run(T, 'all<=40 chunk %d/%d' % (i, k))
elif mode == 'overlap':
    T = [tuple(int(x) for x in l.strip().strip('()').split(',')) for l in
         open('/workspace/work/sweep/n6allin/overlap.txt') if l.strip()]
    run(T, 'overlap')
elif mode == 'rand':
    N, seed = int(sys.argv[2]), int(sys.argv[3]); rng = random.Random(seed)
    def gen():
        kind = rng.randrange(6)
        H = rng.choice([10**3, 10**6, 10**9, 10**12])
        W = [rng.randrange(1, H) for _ in range(5)]
        if kind == 1:   # repeats
            for _ in range(rng.randrange(1, 4)): W[rng.randrange(5)] = W[rng.randrange(5)]
        elif kind == 2: # common factor
            g = rng.randrange(2, 10**4); W = [max(1, w // g) * g for w in W]
        elif kind == 3: # one or two multiples of 6 forced, rest coprime to 3
            W = [w + (1 if w % 3 == 0 else 0) for w in W]
            for j in rng.sample(range(5), rng.choice([1, 2])): W[j] = 6 * rng.randrange(1, H // 6 + 2)
        elif kind == 4: # 6|M plus one multiple of 3, rest odd/even mix
            W = [w + (1 if w % 3 == 0 else 0) for w in W]
            W[0] = 6 * rng.randrange(1, H // 6 + 2); W[1] = 3 * rng.randrange(1, H // 3 + 2)
        elif kind == 5: # small heights with gcd
            g = rng.randrange(1, 10**6); W = [g * rng.randrange(1, 60) for _ in range(5)]
        W = [w * rng.choice([1, -1]) for w in W]
        return tuple(W)
    run((gen() for _ in range(N)), 'random signed/large N=%d seed=%d' % (N, seed))
