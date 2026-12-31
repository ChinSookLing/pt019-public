"""PT019-Q172-A02 task B: (1) exact enumeration of the lift set V (L1 / Q009: |V| = 671,360) and of the R = 1 stage of the
frozen int_kernel on every single lift (dim L = 1 top matrix A4 = int_kernel([h], 5)^T): exact max |entry| H4 and max row
l1-norm L4 (TEST by exhaustion = exact on V).  (2) the conditional height chain of sec 2.4: assuming the single-row
multiplier bound SRM(kappa): every kernel column of one int_kernel stage on a value vector y has entries <= kappa*max|y|,
the rank-2 heights on paths P1 (dim 1 -> two C3), P2 (dim 2 -> one C3), P3 (dim 3 / dim 4 top, three stages) are bounded
by the printed numbers; S (x >= 2^52) needs an entry >= 2x+1 > 2^53.  (3) SRM ratio TEST on the stages that actually occur
in exhaustive R = 1 and on random/adversarial value vectors.
usage: python3 -I cond172.py FROZDIR"""
import sys, os, math, hashlib, itertools, random
FROZ = sys.argv[1]
assert hashlib.sha256(open(os.path.join(FROZ, 'm2_first.py'), 'rb').read()).hexdigest().startswith('ef21a943')
sys.path.insert(0, FROZ)
import m2_first as M

V = set()
for i in range(4):
    for rest in itertools.product(range(-4, 5), repeat=3):
        for h5 in range(-15, 16):
            for dlt in range(-4, 5):
                h = [0] * 5; others = [l for l in range(4) if l != i]
                for l, v in zip(others, rest): h[l] = v
                h[4] = h5; h[i] = h5 + dlt
                if any(h): V.add(tuple(h))
print('V: |V| = %d (Q009: 671,360); max |h|_inf %d; max |h|_1 %d' % (len(V), max(max(map(abs, h)) for h in V), max(sum(map(abs, h)) for h in V)))
H4 = L4 = 0; ratio = 0.0; argr = None
for h in V:
    K = M.int_kernel([list(h)], 5)
    H = max(abs(z) for k in K for z in k); H4 = max(H4, H)
    A = [[K[q][i] for q in range(4)] for i in range(5)]; L4 = max(L4, max(sum(map(abs, rw)) for rw in A))
    r = H / max(map(abs, h))
    if r > ratio: ratio, argr = r, h
print('R=1 exhaustive on V: A4 = int_kernel([h],5)^T: max |entry| H4 = %d, max row l1 L4 = %d; SRM ratio max |kernel|/max|h| = %.4f at h=%s'
      % (H4, L4, ratio, argr))


def chain(kappa, H4, L4):
    # P1: dim 1 top -> C3 (rank 4, |c|_inf < 130 L4) -> C3 (rank 3, |c|_inf <= 30 L3)
    c4 = 130 * L4; B4 = kappa * c4; H3 = L4 * B4; L3 = 3 * H3; c3 = 30 * L3; B3 = kappa * c3; P1 = L3 * B3
    # P3: three lift stages, m = 5, |h|_1 <= 46, |h|_inf <= 19: stage r: |y| <= 46*mu, new mu <= (#active)*mu*kappa*|y|
    mu = kappa * 19; act = 4
    for _ in range(2):
        y = 46 * mu; mu = act * mu * kappa * y; act -= 1
    P3 = mu
    # P2: two lift stages -> A3 (H3' = mu after 2 stages), L3' <= 3*H3', one C3 with |c|_inf <= 30 L3'
    mu2 = kappa * 19; y = 46 * mu2; mu2 = 4 * mu2 * kappa * y; L3b = 3 * mu2; c3b = 30 * L3b; P2 = L3b * kappa * c3b
    return P1, P2, P3


for kappa in (1, 1.5, 2, 3):
    P1, P2, P3 = chain(kappa, H4, L4)
    print('SRM(kappa=%.1f) chain bounds on rank-2 entries: P1 %.3g (%.1f bits)  P2 %.3g (%.1f bits)  P3 %.3g (%.1f bits)  -> S needs > 2^53 (%.3g): %s'
          % (kappa, P1, math.log2(P1), P2, math.log2(P2), P3, math.log2(P3), 2.0 ** 53,
             'EXCLUDED on all three paths' if max(P1, P2, P3) < 2 ** 53 else 'not excluded'))

rng = random.Random(172); worst = 0.0; arg = None; n = 0
for m in (2, 3, 4, 5):
    for _ in range(100000):
        E = rng.choice([2, 4, 8, 16, 32, 64]); y = [rng.randint(-2 ** E, 2 ** E) for _ in range(m)]
        if not any(y): continue
        K = M.int_kernel([y], m)
        if not K: continue
        r = max(abs(z) for k in K for z in k) / max(map(abs, y)); n += 1
        if r > worst: worst, arg = r, y
print('SRM random TEST: %d value vectors (m = 2..5, entries up to 2^64): max |kernel|/max|y| = %.4f at y=%s' % (n, worst, arg))
