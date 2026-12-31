"""PT019-Q076 (Opus, A02): exhaustive constants 41/15/30/28 with witnesses, EG-cof checks, branch totals.  TEST harness.
Frozen A49 lattice.py (da729a71...) and selector.py (43310791...) are loaded from ../a49 by path after a SHA check.
COUNTING POINT: one iteration of the while-loop of lattice.egcd (L24-27), i.e. one divmod at L25.  The counting copy below is
the frozen body plus a counter; every call is also checked against the frozen egcd (same return triple).
modes:
  cof            EG-cof: all (a, b) with |a|, |b| <= 300 (incl. zeros and signs) + 200,000 random pairs up to 1e40:
                 g = gcd, p a + q b = g, |p| <= max(1, |b|/g), |q| <= max(1, |a|/g); sharper |p| <= |b|/(2g), |q| <= |a|/(2g)
                 when n >= 2 iterations, except the case (n = 2, a b < 0) for q; iterations <= 2 floor(log2 max) + 3
  hkzc           domain: c in [-5,5]^m, gcd(c) = 1, m = 2, 3, 4; count = egcd iterations in bezout(c) + kernel([w], m)
                 (w from bezout(c)); reports max and the lexicographically first maximiser
  aff1           domain: z in Z^5, 0 < |z|^2 <= 14; count = egcd iterations in affine_integer([z], [0]); max entry of the kernel basis
  aff2 WORKERS   domain: z with 3 <= |z|^2 <= 5 and z2 with |z2|^2 <= cap(Z) (cap = 37, 10, 19 (Z = 5, |z|_inf = 1), 37 (Z = 5,
                 |z|_inf = 2)); count = egcd iterations in affine_integer([z, z2], [0, 0]); max entry of the kernel basis
"""
import sys, os, hashlib, itertools, random, math
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); A49 = os.path.join(os.path.dirname(HERE), 'a49')
PIN = {'lattice.py': 'da729a7152396157af07de01d620de55874c4d7908eb2939b2c4f328d45288bb',
       'selector.py': '43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad'}
for f, h in PIN.items():
    assert hashlib.sha256(open(os.path.join(A49, f), 'rb').read()).hexdigest() == h, f
sys.path.insert(0, A49); sys.path.insert(0, HERE)
import lattice as Lt
FROZEN_EGCD = Lt.egcd
CNT = [0]
def egcd(a, b):                                   # frozen lattice.py L22-29 + counter
    a0, b0 = a, b
    p, q, r, s = 1, 0, 0, 1
    while b:
        CNT[0] += 1
        d, rem = divmod(a, b)
        a, b = b, rem
        p, q, r, s = r, s, p-d*r, q-d*s
    sign = 1 if a >= 0 else -1
    out = (sign*a, sign*p, sign*q)
    assert out == FROZEN_EGCD(a0, b0)
    return out
Lt.egcd = egcd
lg = lambda X: X.bit_length() - 1

def count(fn, *a):
    c0 = CNT[0]; out = fn(*a); return CNT[0] - c0, out

def mode_cof():
    def check(a, b, stats):
        c, (g, p, q) = count(Lt.egcd, a, b)
        if a == 0 and b == 0:
            assert (g, p, q) == (0, 1, 0); return
        assert g == math.gcd(a, b) and p * a + q * b == g
        assert abs(p) <= max(1, abs(b) // g) and abs(q) <= max(1, abs(a) // g), (a, b, p, q)
        if c >= 2:
            assert 2 * g * abs(p) <= abs(b), (a, b, p)
            if not (c == 2 and a * b < 0): assert 2 * g * abs(q) <= abs(a), (a, b, q)
            else: stats['n2neg'] += 1
        assert c <= 2 * lg(max(abs(a), abs(b))) + 3 if b else c == 0
        stats['n'] += 1
    st = {'n': 0, 'n2neg': 0}
    for a in range(-300, 301):
        for b in range(-300, 301): check(a, b, st)
    rng = random.Random(1)
    for _ in range(200000):
        a = rng.randint(-10 ** 40, 10 ** 40) // 10 ** rng.randint(0, 39); b = rng.randint(-10 ** 40, 10 ** 40) // 10 ** rng.randint(0, 39)
        check(a, b, st)
    print('COF: %d pairs (all |a|,|b| <= 300 incl. zeros and both signs, + 200,000 random up to 1e40): frozen egcd gives g = gcd(a,b), '
          'p a + q b = g; |p| <= max(1,|b|/g) and |q| <= max(1,|a|/g) in all; with n >= 2 iterations |p| <= |b|/(2g) in all and '
          '|q| <= |a|/(2g) in all except the case n = 2, ab < 0 (%d such pairs, where only |q| <= |a|/g is claimed); '
          'egcd(0,0) = (0,1,0); iterations <= 2 floor(log2 max) + 3 in all' % (st['n'] + 1, st['n2neg']))

def mode_hkzc():
    for m in (2, 3, 4):
        best = -1; wit = None; n = 0
        for c in itertools.product(range(-5, 6), repeat=m):
            if math.gcd(*c) != 1: continue
            s1, (g, w) = count(Lt.bezout, list(c)); assert g == 1
            s2, _ = count(Lt.kernel, [w], m)
            if s1 + s2 > best: best, wit = s1 + s2, (c, s1, s2, w)
            n += 1
        print('HKZC m=%d: domain [-5,5]^%d with gcd 1 (%d vectors): max egcd iterations of bezout(c) + kernel([w]) = %d; first '
              'maximiser c = %s (bezout %d + kernel %d, w = %s)' % (m, m, n, best, wit[0], wit[1], wit[2], wit[3]))

def vecs(maxsq, n=5):
    r = math.isqrt(maxsq)
    for v in itertools.product(range(-r, r + 1), repeat=n):
        s = sum(x * x for x in v)
        if 0 < s <= maxsq: yield v

def mode_aff1():
    best = -1; wit = None; bmax = 0; bwit = None; n = 0
    for z in vecs(14):
        s, (pt, base) = count(Lt.affine_integer, [list(z)], [0]); n += 1
        if s > best: best, wit = s, z
        e = max(abs(x) for v in base for x in v)
        if e > bmax: bmax, bwit = e, z
    print('AFF1: domain 0 < |z|^2 <= 14 in Z^5 (%d vectors): max egcd iterations of affine_integer([z]) = %d, first maximiser '
          'z = %s; max kernel-basis entry = %d at z = %s' % (n, best, wit, bmax, bwit))

CAPS = {(3, True): 37, (3, False): 37, (4, True): 10, (4, False): 10, (5, True): 19, (5, False): 37}
VEC37 = None
def _chunk(zs):
    best = (-1, None); bmax = (0, None); n = 0
    for z in zs:
        Z = sum(x * x for x in z); cap = CAPS[(Z, max(map(abs, z)) == 1)]
        for z2 in VEC37:
            if sum(x * x for x in z2) > cap: continue
            c0 = CNT[0]; _, base = Lt.affine_integer([list(z), list(z2)], [0, 0]); s = CNT[0] - c0; n += 1
            if s > best[0]: best = (s, (z, z2))
            if base:
                e = max(abs(x) for v in base for x in v)
                if e > bmax[0]: bmax = (e, (z, z2))
    return best, bmax, n

def mode_aff2(workers):
    global VEC37
    from multiprocessing import Pool
    VEC37 = list(vecs(37))
    zs = sorted(z for z in vecs(5) if sum(x * x for x in z) >= 3)
    with Pool(workers) as P: res = P.map(_chunk, [zs[i::workers * 4] for i in range(workers * 4)])
    best = max((r[0] for r in res), key=lambda t: (t[0], [-x for x in t[1][0] + t[1][1]]))
    bmax = max((r[1] for r in res), key=lambda t: t[0])
    print('AFF2: domain z with 3 <= |z|^2 <= 5 (%d vectors) x z2 with 0 < |z2|^2 <= cap(Z) (%d pairs): max egcd iterations of '
          'affine_integer([z, z2]) = %d at (z, z2) = %s; max kernel-basis entry = %d at (z, z2) = %s'
          % (len(zs), sum(r[2] for r in res), best[0], best[1], bmax[0], bmax[1]))

if __name__ == '__main__':
    a = sys.argv[1:]
    {'cof': lambda: mode_cof(), 'hkzc': lambda: mode_hkzc(), 'aff1': lambda: mode_aff1(),
     'aff2': lambda: mode_aff2(int(a[1]))}[a[0]]()
