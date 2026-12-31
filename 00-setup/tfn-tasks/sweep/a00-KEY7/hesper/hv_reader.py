#!/usr/bin/env python3
"""A03: exercise author reader.sparse (given J) and reader.front at moderate N; every returned time is
re-checked with A03's own D3 code. None = method missed (allowed), never impossibility."""
import sys, random, time
from math import gcd, lcm
sys.path.insert(0, '/workspace/work/sweep/key7/a00/PT019-KEY-7-A00')
import reader

def passes(N, rows, t):
    a, d = t.numerator, t.denominator
    if not (0 < a < d): return False
    return all(N * min((a * v) % d, d - (a * v) % d) >= d for v in rows)

random.seed(20261227)
out = []
def P(*x):
    s = ' '.join(str(y) for y in x); print(s); out.append(s); sys.stdout.flush()

def run(tag, n, U, V, k, J=None, fn='sparse'):
    t0 = time.time()
    try:
        t = reader.sparse(n, U, V, k, J) if fn == 'sparse' else reader.front(n, k, V)
    except Exception as e:
        return ('EXC', type(e).__name__, str(e)[:60])
    if t is None: return ('None',)
    ok = passes(n, list(U) + list(V), t)
    return ('time', ok, len(str(t.denominator)), round(time.time() - t0, 2))

stats = {}
def tally(tag, r):
    key = (tag, r[0] if r[0] != 'time' else ('time-ok' if r[1] else 'time-BAD'))
    stats[key] = stats.get(key, 0) + 1

# 1. sparse k=1, J=1 (H=65): far branch needs n>=260; near branch needs 32H=2080<=n
for n in (300, 600, 1200, 2100, 3000):
    for trial in range(30):
        miss = random.choice([random.randint(1, n - 66), random.randint(n - 65, n)])
        U = [v for v in range(1, n + 1) if v != miss and v != n]   # n-2 core rows, two values absent
        if random.random() < 0.5: U = random.sample(U, len(U) - random.randint(0, 5))
        big = random.choice([random.randint(n + 1, 10 ** 30), lcm(*range(max(1, n - 65), n + 1)),
                             lcm(*range(max(1, n - 65), n + 1)) + random.choice([-1, 1, miss]), miss * random.randint(n, 10 ** 6)])
        r = run('s1', n, U, [big], 1, J=1)
        tally('sparse k=1 J=1 n=%d' % n, r)
        if r[0]=='EXC': P('EXC detail', n, 'miss', miss, 'lenU', len(U), 'V', str(big)[:40], r)
# 2. sparse k=2, J=2 (H=258): far needs n>=1032, near needs 64*258=16512
for n in (1100, 2000, 17000):
    for trial in range(12 if n < 17000 else 4):
        miss = random.choice([random.randint(1, n - 259), random.randint(n - 258, n - 1)])
        U = [v for v in range(1, n) if v != miss]
        U = U[:len(U) - 1]
        V = [random.randint(n + 1, 10 ** 40), lcm(*range(n - 258, n + 1)) * random.choice([1, miss])]
        r = run('s2', n, U, V, 2, J=2)
        tally('sparse k=2 J=2 n=%d' % n, r)
# 3. sparse, default J (no J) at moderate n -> expected None (below N0)
r = run('s3', 3000, list(range(1, 2999)), [10 ** 20], 1)
P('3 sparse no-J n=3000 k=1 (below N0) ->', r)
# 4. front (full initial segment 1..n-k-1 + k arbitrary rows), n>=32k^2, adversarial 'fake initial segment' rows:
#    rows = lcm of the near labels (kills all reciprocals 1/d), CRT rows with residue pattern over labels, products
for k in (1, 2, 3):
    for n in (32 * k * k, 32 * k * k + 7, 500, 2000):
        labs = list(range(n - k, n + 1))
        Lb = lcm(*labs)
        cands = [[Lb] * k, [Lb + j for j in range(k)], [Lb * (j + 2) + 1 for j in range(k)],
                 [random.randint(n, 10 ** 25) for _ in range(k)], [labs[j] * labs[j + 1] for j in range(k)]]
        for V in cands:
            r = run('f', n, None, V, k, fn='front') if False else None
            try:
                t = reader.front(n, k, V)
                rr = ('None',) if t is None else ('time', passes(n, list(range(1, n - k)) + V, t))
            except Exception as e:
                rr = ('EXC', type(e).__name__)
            tally('front k=%d n=%d' % (k, n), rr)
# 5. fake-initial-segment core (Kimi type) inside the reader's domain: core = 1..n with a block missing near top,
#    V = k rows built by CRT so that residues mod each missing label d are tiny (1..k) -> stresses near().
for n in (2100, 3000):
    k = 1; H = 65
    for trial in range(10):
        hole = random.randint(n - H, n - 1)
        U = [v for v in range(1, n + 1) if v not in (hole, n)]
        # CRT: v == 1 mod hole, v == 0 mod n, v huge
        if gcd(hole, n) == 1:
            M = hole * n; v0 = next(x for x in range(0, M, n) if x % hole == 1)
        else:
            M = hole; v0 = 1
        V = [v0 + M * random.randint(1, 10 ** 12)]
        r = run('fake', n, U, V, k, J=1)
        tally('fake-segment CRT k=1 J=1 n=%d' % n, r)
for key in sorted(stats): P('stat', key, stats[key])
with open('/workspace/work/sweep/key7/hv/hv-reader.out', 'w') as fh: fh.write('\n'.join(out) + '\n')
