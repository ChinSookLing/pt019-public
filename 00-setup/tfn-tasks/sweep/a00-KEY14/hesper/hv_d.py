"""A03 (Hesper) KEY-14 check (d): r=3..5 attach step on random tables.
Sub-time s for the r multiples of 7 from the author's sub-solvers (solve/five/six) as black boxes,
D3-checked by A03 at threshold 1/(r+1) (rows passed undivided, as in seven.py / Deck.core).
Then A03's own count: for each outer row (coprime to 7) the number of j in 0..6 with s+j/7 failing 1/7
must be <= 2; at least one j must pass every row (multiple rows keep their s-fold since 7*(j/7) is an integer)."""
import sys, random, collections
from fractions import Fraction as F
sys.path.insert(0, '/workspace/work/sweep/key14/a00/PT019-KEY-14-A00')
from six import six; from key12c import five; from reader import solve
def ok(v, t, n):
    a, d = t.numerator, t.denominator; r = (a*v) % d
    return n*min(r, d-r) >= d
N, seed = int(sys.argv[1]), int(sys.argv[2]); rng = random.Random(seed)
stat = collections.Counter(); bad = 0; maxblock = 0; minfree = 7
for i in range(N):
    r = 3 + i % 3; Hh = rng.choice([10**3, 10**6, 10**9])
    A = [7*rng.randrange(1, Hh//7+2) for _ in range(r)]
    if i % 5 == 0: A[-1] = A[0]
    U = []
    while len(U) < 6-r:
        x = rng.randrange(1, Hh)
        if x % 7: U.append(x)
    A = [a*rng.choice([1,-1]) for a in A]; U = [u*rng.choice([1,-1]) for u in U]
    f = {5: six, 4: five}.get(r); s = (f(A)[0] if f else solve(A)) % 1
    if not (0 < s < 1 and all(ok(a, s, r+1) for a in A)): bad += 1; print('BAD sub', A, s); continue
    free = 0
    for j in range(7):
        t = (s + F(j, 7)) % 1
        assert all(ok(a, t, r+1) for a in A)
        if t != 0 and all(ok(a, t, 7) for a in A) is not None and all(ok(v, t, 7) for v in A+U): free += 1
    for u in U:
        blk = sum(1 for j in range(7) if not ok(u, (s+F(j,7)) % 1, 7) or (s+F(j,7)) % 1 == 0)
        maxblock = max(maxblock, blk)
        if blk > 2: bad += 1; print('BAD block', A, U, s, u, blk)
    if free == 0: bad += 1; print('BAD nofree', A, U, s)
    minfree = min(minfree, free); stat[r] += 1
print('attach tables', N, 'by r', sorted(stat.items()), 'failures', bad, 'max positions blocked by one outer row', maxblock, 'min free shifts', minfree)
