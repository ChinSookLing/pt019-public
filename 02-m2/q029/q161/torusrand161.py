"""PT019-Q161 torusrand161.py -- random abstract search for L144 grid failure (c None over DS11) on column sets that satisfy the
necessary conditions found in sec 4 (d=5 lemma: some column = 0 mod 5; d=11 enumeration: some column = 0 mod 11 or all columns
on one line mod 11).  Exact integer test per denominator via residue masks.  usage: SEED N R (column entry range)"""
import sys, random, json
DS11 = (2, 6, 4, 12, 11, 10, 9, 8, 7, 5, 3)
MASK = {}
for d in DS11:
    for a in range(d):
        for b in range(d):
            m = 0; i = 0
            for x in range(d):
                for y in range(d):
                    s = (x * a + y * b) % d
                    if 6 * min(s, d - s) > d: m |= 1 << i
                    i += 1
            MASK[(d, a, b)] = m
def fails(cols):
    for d in DS11:
        m = -1
        for a, b in cols:
            m &= MASK[(d, a % d, b % d)]
            if not m: break
        if m: return False
    return True
seed, N, R = map(int, sys.argv[1:]); rng = random.Random(seed); hits = []; tested = 0
def rv(): return (rng.randint(-R, R), rng.randint(-R, R))
for _ in range(N):
    cols = [rv() for _ in range(5)]
    w = rv(); cols[0] = (5 * w[0], 5 * w[1])
    if rng.random() < 0.5:
        w = rv(); cols[1] = (11 * w[0], 11 * w[1])
    else:
        w = (rng.randint(0, 10), rng.randint(1, 10))
        cols = [(c[0] if i == 0 else (rng.randint(1, 10) * w[0]) % 11 + 11 * rng.randint(-R // 11, R // 11),
                 c[1] if i == 0 else (rng.randint(1, 10) * w[1]) % 11 + 11 * rng.randint(-R // 11, R // 11)) for i, c in enumerate(cols)]
        cols[0] = (55 * rng.randint(-2, 2) or 55, 55 * rng.randint(-2, 2))     # col 0 = 0 mod 5 and on the line (0 mod 11)
    if any(c == (0, 0) for c in cols): continue
    if not any(cols[i][0] * cols[j][1] - cols[i][1] * cols[j][0] for i in range(5) for j in range(i)): continue
    tested += 1
    if fails(cols): hits.append(cols)
print(json.dumps(dict(seed=seed, R=R, tested=tested, ds11_fail=len(hits), first=hits[:5])))
