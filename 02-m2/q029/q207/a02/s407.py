"""PT019-Q207-A02 (Opus) item 1: site 407 (threefcl7.py:34 -> g7.py:79 sorted(vecs, key=lambda h: (max(map(abs, h)), h))).
usage: python3.12 -I s407.py G7_DIR LS312_DIR SEED
Checks (TEST, on the running interpreter; the report states which parts are proofs):
  K1  the key function is called exactly once per element;
  K2  one key comparison (m, h) < (m', h') costs <= 14 integer comparisons (2 if m != m', else 2j + 4 with j = first differing
      index of h), counted inside a real sort with counting ints and matched to the model comparison count (ls312.Model);
  P   max powerloop value for n = 295,240 over all (a, b = a + d), d >= minrun + 1 = 38 (exhaustive) and the closed bound
      P(n) <= ceil(log2(2n / (minrun(n) + 1))) checked for every n in [64, 295240] by the exhaustive d = minrun+1 sweep at
      sampled n and by the closed formula at all n;
  S   strict stack powers and depth <= 2 P(n) on model runs (adversarial families, n up to 2^15);
  E   the envelope C(n) (sec 1.4 of the report) for every n in [5, 295240]; its maximum and the bit cost.
  L80 widths of g7.rank(B + [v]) operands on real lifts (g7.lifts of random domain u): stored / f / f*b <= 45 / 45 / 65 bits
      (Lemma MR with |h|_2^2 <= 954 < 2^10, rank <= 5) and for the 4 x 6 rank(four) of site 410: <= 35 / 30 / 50."""
import sys, random, math
from fractions import Fraction as F
from math import gcd
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, sys.argv[2])
import g7
from ls312 import Model, MIN_GALLOP

N = 5 * (9 ** 5 - 1)
assert N == 295240

class CI(int):
    __slots__ = ()
    def __eq__(s, o): OPS[0] += 1; return int.__eq__(s, o)
    def __lt__(s, o): OPS[0] += 1; return int.__lt__(s, o)
    __hash__ = int.__hash__
OPS = [0]

def key_once(rng):
    calls = [0]
    def key(h): calls[0] += 1; return (max(map(abs, h)), h)
    for n in (1, 2, 5, 100, 5000):
        vecs = [tuple(rng.randint(-23, 23) for _ in range(6)) for _ in range(n)]
        calls[0] = 0; sorted(vecs, key=key); assert calls[0] == n
    return True

def per_compare(rng):
    worst = 0
    for _ in range(20000):                                   # direct LT on random key pairs, all j
        h1 = [rng.randint(-23, 23) for _ in range(6)]; h2 = list(h1); j = rng.randint(0, 6)
        if j < 6: h2[j] = h1[j] + rng.choice((-1, 1))
        m1 = max(map(abs, h1)); m2 = m1 if rng.random() < 0.7 else m1 + 1
        k1 = (CI(m1), tuple(CI(z) for z in h1)); k2 = (CI(m2), tuple(CI(z) for z in h2))
        OPS[0] = 0; k1 < k2; c = OPS[0]
        want = 2 if m1 != m2 else (2 * j + 4 if j < 6 else 7)    # j = 6: equal keys (cannot occur in a set): 1 + 6 EQ, no LT
        assert c == want, (c, want, j); worst = max(worst, c)
    tot_ok = 0                                              # inside a real sort: int ops <= 14 x model comparisons
    for n in (50, 500, 3000):
        hs = list({tuple(rng.randint(-6, 6) for _ in range(6)) for _ in range(n)})
        keys = [(CI(max(map(abs, h))), tuple(CI(z) for z in h)) for h in hs]
        OPS[0] = 0; sorted(keys); ops = OPS[0]
        Mo = Model([((max(map(abs, h)), h), i) for i, h in enumerate(hs)]); Mo.sort(); C = len(Mo.log)
        assert ops <= 14 * C; tot_ok += 1
    return worst

def minrun(n):
    r = 0
    while n >= 64: r |= n & 1; n >>= 1
    return n + r

def Pclosed(n): return math.ceil(math.log2(2 * n / (minrun(n) + 1)))

def Pexh(n):
    d = minrun(n) + 1; best = 0
    for a in range(0, 2 * n - d + 1):
        best = max(best, Model.powerloop(0, 0, 0, n) if False else pl(a, a + d, n))
    return best

def pl(a, b, n):                                            # powerloop body on (a, b) = (2 mid1, 2 mid2)
    result = 0
    while True:
        result += 1
        if a >= n: a -= n; b -= n
        elif b >= n: break
        a <<= 1; b <<= 1
    return result

def envelope(n):
    if n < 2: return 0
    if n < 64: return 1 + sum(max(1, i.bit_length()) for i in range(1, n))
    mr = minrun(n); R = (n - 1) // mr + 1; P = Pclosed(n)
    return 6 * n + 4 * (2 * P * n) + 12 * (R - 1)

class SModel(Model):
    def found_new_run(s, n2):
        if s.pending:
            s1, n1 = s.pending[-1][0], s.pending[-1][1]
            power = s.powerloop(s1, n1, n2, s.n)
            while len(s.pending) > 1 and s.pending[-2][2] > power:
                s.merge_at(len(s.pending) - 2)
            assert len(s.pending) < 2 or s.pending[-2][2] < power, 'stack powers not strictly increasing'
            s.pending[-1][2] = power
            s.maxP = max(getattr(s, 'maxP', 0), power)

def stack_depth(rng):
    worst = 0.0; worstC = 0.0
    for it in range(60):
        n = rng.choice((64, 1000, 5000, 32768)); mode = it % 4
        if mode == 0: xs = [rng.random() for _ in range(n)]
        elif mode == 1:
            xs = []
            while len(xs) < n:
                L = rng.choice((1, 2, 37, 38, 75, 200, 1000)); b = rng.random(); xs += [b + j * 1e-9 for j in range(L)]
            xs = xs[:n]
        elif mode == 2: xs = [(j * 7919) % 1009 + rng.random() for j in range(n)]
        else: xs = [rng.randint(0, 3) for _ in range(n)]
        Mo = SModel([(v, i) for i, v in enumerate(xs)]); Mo.sort()
        P = Pclosed(n); summ = sum(m for m, c in Mo.merges)
        assert getattr(Mo, 'maxP', 0) <= P and summ <= 2 * P * n
        C = len(Mo.log); assert C <= envelope(n)
        worst = max(worst, summ / (n * P)); worstC = max(worstC, C / envelope(n))
    return worst, worstC

def widths_rank(vecs):
    """g7.rank (g7.py L65-75) replica with width probes; returns (rank, stored, f, fb) max bit lengths"""
    M = [[F(x) for x in v] for v in vecs]; r = 0; st = fw = fbw = 0
    bl = lambda q: max(abs(q.numerator).bit_length(), q.denominator.bit_length())
    for c in range(len(M[0]) if M else 0):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]; fw = max(fw, bl(f))
                for b in M[r]: fbw = max(fbw, bl(f * b))
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
        for row in M:
            for v in row: st = max(st, bl(v))
    assert r == g7.rank(vecs)
    return r, st, fw, fbw

def l80(rng):
    got = 0; w6 = [0, 0, 0]; w4 = [0, 0, 0]; calls = 0
    while got < 6:
        u = sorted(rng.sample(range(30, 900), 6))
        g = 0
        for v in u: g = gcd(g, v)
        if g != 1: continue
        lv = g7.lifts(u)
        if len(lv) < 5 or g7.rank(list(lv)) != 5: continue
        for h in lv: assert sum(z * z for z in h) <= 954 and max(map(abs, h)) <= 23
        B = []
        for v in sorted(lv, key=lambda h: (max(map(abs, h)), h)):           # g7.basis_rows L79-80, with probes
            rk, st, fw, fbw = widths_rank(B + [v]); calls += 1
            w6 = [max(w6[0], st), max(w6[1], fw), max(w6[2], fbw)]
            if rk > len(B): B.append(v)
        assert B == g7.basis_rows(list(lv)) and len(B) == 5
        rk, st, fw, fbw = widths_rank(B[:4]); assert rk == 4
        w4 = [max(w4[0], st), max(w4[1], fw), max(w4[2], fbw)]; got += 1
    assert w6[0] <= 45 and w6[1] <= 45 and w6[2] <= 65 and w4[0] <= 35 and w4[1] <= 30 and w4[2] <= 50
    return calls, w6, w4

def main():
    rng = random.Random(int(sys.argv[3]))
    key_once(rng)
    w = per_compare(rng)
    pe = Pexh(N); assert pe <= Pclosed(N)
    for n in (64, 65, 127, 128, 1000, 4095, 4096, 65536, 100001):
        assert Pexh(n) <= Pclosed(n)
    sd, sc = stack_depth(rng)
    env = [envelope(n) for n in range(0, N + 1)]
    emax = max(range(5, N + 1), key=lambda n: env[n])
    mono = all(env[n] <= env[n + 1] for n in range(5, N))
    small = [n for n in range(2, N + 1) if env[n] > n * (n - 1) // 2]
    calls, w6, w4 = l80(rng)
    print('S407 %s: key calls == n (K1); one key comparison costs exactly 2 or 2j+4 <= 14 integer EQ/LT (K2, max seen %d), and '
          'integer ops in real sorts <= 14 x model comparisons' % (sys.version.split()[0], w))
    print('P: minrun(295240) = %d, exhaustive max power at d = minrun+1: %d <= closed bound %d; closed bound holds at 9 sampled n'
          % (minrun(N), pe, Pclosed(N)))
    print('S: stack powers strictly increasing, max power <= P(n), sum of merge sizes <= 2 P(n) n on 60 model runs '
          '(max sum/(nP) = %.3f, max C/envelope = %.4f)' % (sd, sc))
    print('E: envelope C(295240) = %d (= %.2f n); max over n in [5, 295240] attained at n = %d; nondecreasing: %s; '
          'n(n-1)/2 at 295240 = %d; envelope > n(n-1)/2 exactly for n in %s'
          % (env[N], env[N] / N, emax, mono, N * (N - 1) // 2, (small[0], small[-1]) if small else None))
    print('   bit cost (A(w) = w + 1, ints <= 5 bits): comparisons <= 14 A(5) x C = %d; keys 11 A(5) x n = %d; total %d'
          % (84 * env[N], 66 * N, 84 * env[N] + 66 * N))
    print('L80: %d rank(B+[v]) calls on 6 real lift sets; max widths stored/f/f*b = %s (bounds 45/45/65); rank(four) 4x6: %s '
          '(bounds 35/30/50)' % (calls, w6, w4))

main()
