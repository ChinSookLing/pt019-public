"""PT019-Q067 same-process joint regression (Hesper A03). ALL RESULTS TEST.
A49-T01 (selector.py 43310791...) and C45 (reader/t7.py da69f104..., internal selector.py 98b3f0ff...) are loaded
side by side in ONE process through cl7load (Q065 §2 rule). Inputs and generators are the g3/reg ones (Q063), so the
count lines can be diffed against g3/reg/T3.out, T2k*.out, T5*.out, T4.out.

usage: python3 -I -B joint.py ORDER PART [args]
  ORDER  AB = load A49 then C45 ; BA = load C45 then A49
  PART   W6 COUNT                    R2: CL7 W6 centre, r=2..5, seed 63 (= reg T3)  [+ one C45 call per family block]
         KEY SAMPLE7 KEY STRIDE      R2+R3 chain on Q040 key: W6 centre via A49 for the key family, then members with
                                     |x|_1<=21L: pair-first, C45 fall-through, C45 direct every STRIDE-th (= reg T2)
         R12 PROF1 START COUNT       R4: C45 on prof1.out entries (= reg T5)  [+ A49 W6 centre on 50 families]
         F5 COUNT                    R5: F5-INT centre (= reg T4), loaded with A49 + C45 in the same process
"""
import sys, os, ast, random, collections, hashlib
from fractions import Fraction as F
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__)); REG = os.path.join(os.path.dirname(HERE), 'reg')
PIN = {'common.py': 'a92d794290aa90fb41ccdf5c135fe814cec9ee05e9ddd53c4cc48fa8f103bd7f',
       'wcentre.py': '2fbc355ae45541d0e2426b266ea2b42aae2e567cec3a7800581fde142c35fa1d'}
for f, h in PIN.items():                       # test helpers from g3/reg, pinned to g3/reg/SHA256SUMS
    assert hashlib.sha256(open(os.path.join(REG, f), 'rb').read()).hexdigest() == h, ('helper pin', f)
sys.path.insert(0, HERE); sys.path.insert(1, REG)
import cl7load
from common import closed_ok, eq_rows, nrm, dot
import wcentre

order = {'AB': ('a49', 'c45'), 'BA': ('c45', 'a49')}[sys.argv[1]]; part = sys.argv[2]
J = cl7load.CL7(order=order, with_f5=(part == 'F5'))
print('# PT019-Q067 joint TEST | order=%s | part=%s | %s' % (sys.argv[1], part, ' '.join(sys.argv[3:])))
for l in cl7load.LOG: print('#', l)
for k, p in J.p.items():
    print('# %s zip %s | %s' % (k, p.m['zip_sha'], ' '.join('%s=%s' % (n, h[:16]) for n, h in sorted(p.m['modules'].items()))))
for b in ('selector', 't7', 'q4', 'lattice', 'q41_layers', 'f5int'):
    assert b not in sys.modules, ('bare module name leaked into sys.modules', b)


def w6_centre(A):
    """Q058 §2 W6 wrap + A49-T01 (identical to reg_a49.T3 per family). Returns (r1, t0, theta, L, tau, Sdistinct)."""
    w, tau = wcentre.direction(A); v = [dot(l, w) for l in A]; assert all(v)
    S = sorted(set(abs(x) for x in v)); assert len(S) <= 5
    g = 0
    for x in S: g = gcd(g, x)
    S1 = [x // g for x in S]; fill = 1
    while len(S1) < 5:
        if fill not in S1: S1.append(fill)
        fill += 1
    S2 = tuple(sorted(S1)); r1 = J.a49_select(S2); r2 = J.a49_select(S2); assert r1 == r2, 'I5 determinism'
    a, D = r1.time.numerator, r1.time.denominator; assert closed_ok(S2, a, D, 6)
    t0 = F(a, D * g); th = [t0 * c for c in w]; L = max(sum(map(abs, l)) for l in A); rho = F(1, 42 * L)
    for l in A:
        d = nrm(dot(l, th)); assert d >= F(1, 6) and rho * sum(map(abs, l)) <= d - F(1, 7), ('BOX FAIL', A, l)
    return r1, D * g, tau, len(S)


def part_w6(count):
    rng = random.Random(63); n = 6; c45calls = 0
    for r in (2, 3, 4, 5):
        hist = collections.Counter(); taumax = 0; kmax = 0; maxD = 0
        for i in range(count):
            A = wcentre.random_family(rng, n, r)
            r1, Dg, tau, k = w6_centre(A); taumax = max(taumax, tau); kmax = max(kmax, k)
            hist[r1.branch] += 1; maxD = max(maxD, Dg)
            if i % 100 == 0:                     # interleave C45 calls in the same process (no shared state may leak)
                J.c45_read((1, 2, 3, 4, 6, 7 + i)); c45calls += 1
        print('T3 CL7 W6 centre -> A49-T01: r=%d families=%d all: six rows >=1/6, box rho=1/(42L) exact, deterministic; '
              'max tau=%d (bound %d); max distinct |v|=%d; branches=%s; max centre denominator=%d'
              % (r, count, taumax, n * (r - 2), kmax, dict(sorted(hist.items())), maxD))
    print('# interleaved C45 calls: %d all pass 7*min>=D' % c45calls)


def pair_first(u):
    for i in range(6):
        for j in range(i + 1, 6):
            D = u[i] + u[j]
            for a in range(1, D):
                if closed_ok(u, a, D, 7): return a, D
    return None


def part_key(path, key, stride):
    ln = [l for l in open(path) if l.startswith('u=')][key - 1]
    Hb = ast.literal_eval(ln.split('HNF=')[1].split(' key=')[0]); A = [(Hb[0][k], Hb[1][k]) for k in range(6)]
    r1, Dg, tau, k = w6_centre([list(a) for a in A])          # R2: W6 centre for this rank-2 family, same process
    print('# W6 centre for key#%d via A49-T01: branch=%s t=%s centre denominator=%d tau=%d distinct|v|=%d; box rho=1/(42L) exact'
          % (key, r1.branch, r1.time, Dg, tau, k))
    L = max(abs(a) + abs(b) for a, b in A); X = 21 * L; mem = []
    for s in range(-X, X + 1):
        for p in range(-(X - abs(s)), X - abs(s) + 1):
            if gcd(s, p) != 1: continue
            u = [a * s + b * p for a, b in A]
            if u[0] <= 0 or any(u[k] >= u[k + 1] for k in range(5)): continue
            mem.append((abs(s) + abs(p) == X, u))
    hits = miss = 0
    for _, u in mem:
        if pair_first(u): hits += 1
        else:
            miss += 1; J.c45_read(u)              # R3 sub-threshold exit: C45 fall-through (Q040 §5 step 5.2)
    routes = collections.Counter(); eq = 0; maxD = 0; called = 0; eqlayer = sum(e for e, _ in mem)
    for idx, (e, u) in enumerate(mem):
        if idx % stride and not e: continue
        res = J.c45_read(u); a, D = res.time.numerator, res.time.denominator
        routes[res.route] += 1; eq += eq_rows(u, a, D, 7) > 0; maxD = max(maxD, D); called += 1
    print('T2 key#%d HNF=%s L=%d 21L=%d: members=%d (equality layer %d); pair-first hits=%d, fall-through to C45=%d; '
          'C45 called on %d (stride %d + whole equality layer): all pass 7*min>=D; routes=%s; outputs with an equality row=%d; max D=%d'
          % (key, Hb, L, X, len(mem), eqlayer, hits, miss, called, stride, dict(sorted(routes.items())), eq, maxD))


def part_r12(path, start, count):
    us = [tuple(map(int, l.split()[1:])) for l in open(path) if l.startswith('U ')][start - 1:start - 1 + count]
    us += [tuple(d * k for k in range(1, 7)) for d in (1, 2, 13)]
    routes = collections.Counter(); eq = []; maxD = 0
    for u in us:
        res = J.c45_read(u); a, D = res.time.numerator, res.time.denominator; routes[res.route] += 1; maxD = max(maxD, D)
        if eq_rows(u, a, D, 7): eq.append((u, '%d/%d' % (a, D), res.route))
    print('T5 R12 path (dim L = 5) -> C45: entries %d..%d of prof1.out + d(1..6), d=1,2,13: %d calls all pass 7*min>=D; routes=%s; '
          'equality outputs=%s; max D=%d' % (start, start + count - 1, len(us), dict(sorted(routes.items())), eq, maxD))
    rng = random.Random(6700); br = collections.Counter()
    for _ in range(50):
        r1, _, _, _ = w6_centre(wcentre.random_family(rng, 6, 3)); br[r1.branch] += 1
    print('# interleaved A49 W6 centres: 50 families r=3 seed 6700, all box-exact; branches=%s' % dict(sorted(br.items())))


def part_f5(cnt):
    rng = random.Random(64)
    for r in (2, 3, 4):
        hist = collections.Counter(); taumax = 0; maxd = 0
        for _ in range(cnt):
            A = wcentre.random_family(rng, 5, r); w, tau = wcentre.direction(A); taumax = max(taumax, tau)
            v = [dot(l, w) for l in A]; assert all(v) and len(set(map(abs, v))) <= 4
            br, d, a, strict, qs = J.f5_centre(v); assert J.f5_centre(v) == (br, d, a, strict, qs)
            t0 = F(a, d); th = [t0 * c for c in w]; L = max(sum(map(abs, l)) for l in A); rho = F(1, 30 * L)
            for l in A:
                x = nrm(dot(l, th)); assert x >= F(1, 5) and rho * sum(map(abs, l)) <= x - F(1, 6), ('BOX FAIL', A)
            hist[br] += 1; maxd = max(maxd, d)
        print('T4 CL6 centre -> F5-INT: r=%d families=%d all: five rows >=1/5, box rho=1/(30L) exact, deterministic; max tau=%d (bound %d); '
              'branches=%s; max centre denominator=%d' % (r, cnt, taumax, 5 * (r - 2), dict(sorted(hist.items())), maxd))
    J.a49_select((1, 3, 4, 5, 9)); J.c45_read((1, 3, 4, 5, 9, 11))


a = sys.argv[3:]
if part == 'W6': part_w6(int(a[0]))
elif part == 'KEY': part_key(a[0], int(a[1]), int(a[2]))
elif part == 'R12': part_r12(a[0], int(a[1]), int(a[2]))
elif part == 'F5': part_f5(int(a[0]))
else: raise SystemExit('unknown part')
assert J.recheck()
for b in ('selector', 't7', 'q4', 'lattice', 'q41_layers', 'f5int'):
    assert b not in sys.modules, ('bare module name leaked', b)
print('# post-run: all module/data hashes and identities re-verified; no bare package name in sys.modules; RESULT TEST')
