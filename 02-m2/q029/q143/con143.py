"""PT019-Q143 (Hesper, A03) directed construction of CL6 dim-4 inputs that route to LR2-SQ in chain6_v7 (TEST).
Construction (plane first): choose a, b in [0, AB]^5 independent (plane P, positive cone; P-perp has short vectors),
and one vector h of lift shape (pair (i,5): h_5 = -q, h_i = -q + e, |e| <= 4, other coords in [-4,4], |q| <= BIG);
alpha = h.a, beta = h.b of opposite sign; u = |beta| a + |alpha| b (positive, in P and in h-perp), made primitive.
So u-perp holds P-perp (rank 3, short) plus h: dim L(u) = 4 is designed, x ~ (|beta|, |alpha|) large. Then sort u and use ONLY the frozen functions on u (M.lifts,
M.rank_exact, M.basis_rows, M.int_kernel exactly as chain6_v7.handle does) to test the cheap condition
dim L(u) = 4 and |x|_1 > 15L after the drop-3 auxiliary extraction. Only survivors get the frozen entry E_6 and (d)
checks (expensive). Prints candidate u lines; the full v7 run is done by run143.py.
usage: con143.py SEED TRIES BIG"""
import sys, os, random, time
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'frozen', 'q052'))
import m2_first as M

def dot(a, b): return sum(p * q for p, q in zip(a, b))

def aux(u):
    lv = M.lifts(u)
    if not lv: return None
    dl = M.rank_exact(lv)
    if dl != 4: return ('dim', dl)
    Bl = M.basis_rows(lv); three = Bl[:3]
    Kk = M.int_kernel(three, 5); A = [[Kk[q][i] for q in range(2)] for i in range(5)]
    # solve u = A x over Q (2 unknowns) via a nonzero 2x2 minor
    for i in range(5):
        for j in range(i + 1, 5):
            D = A[i][0] * A[j][1] - A[i][1] * A[j][0]
            if D:
                x0 = (u[i] * A[j][1] - u[j] * A[i][1]); x1 = (A[i][0] * u[j] - A[j][0] * u[i])
                assert x0 % D == 0 and x1 % D == 0
                x = (x0 // D, x1 // D); assert [dot(r, x) for r in A] == list(u)
                L = max(abs(a) + abs(b) for a, b in A)
                return ('ok', lv, Bl, A, x, L)
    raise AssertionError

BEST = []
SORTED = int(os.environ.get('Q143_SORTED', '1'))
AB = int(os.environ.get('Q143_AB', '3'))
def main(seed, tries, big):
    rng = random.Random(seed); t0 = time.time(); stat = {}
    seen = set()
    for _ in range(tries):
        a = [rng.randint(0, AB) * (rng.random() < 0.6) for _ in range(5)]; b = [rng.randint(0, AB) * (rng.random() < 0.6) for _ in range(5)]
        if SORTED: a.sort(); b.sort()
        if M.rank_exact([a, b]) != 2: continue
        i = rng.randrange(4); q = rng.randint(-big, big)
        h = [rng.randint(-4, 4) for _ in range(5)]; h[4] = -q; h[i] = -q + rng.randint(-4, 4)
        al, be = dot(h, a), dot(h, b)
        if al * be >= 0: stat['sign'] = stat.get('sign', 0) + 1; continue
        u = [abs(be) * p + abs(al) * r for p, r in zip(a, b)]
        if min(u) <= 0 or len(set(u)) < 5: stat['sign'] = stat.get('sign', 0) + 1; continue
        gg = 0
        for v in u: gg = gcd(gg, v)
        u = [v // gg for v in u]
        if SORTED and u != sorted(u): stat['order'] = stat.get('order', 0) + 1; continue
        u = sorted(u)
        if u[-1] <= 32 or tuple(u) in seen: continue
        seen.add(tuple(u))
        r = aux(u)
        if r is None or r[0] != 'ok': stat['dim'] = stat.get('dim', 0) + 1; continue
        _, lv, Bl, A, x, L = r
        R = (abs(x[0]) + abs(x[1])) / (15 * L); BEST.append(R)
        if abs(x[0]) + abs(x[1]) <= 15 * L: stat['thr'] = stat.get('thr', 0) + 1; continue
        stat['thrpass'] = stat.get('thrpass', 0) + 1
        e, _ = M.entry(u)
        if not e: stat['entry'] = stat.get('entry', 0) + 1; print('THR_ONLY u=%s x=%s L=%d (entry fails)' % (','.join(map(str, u)), x, L), flush=True); continue
        df, _ = M.d_all_fail(u)
        if not df: stat['dpass'] = stat.get('dpass', 0) + 1; print('THR_ENTRY u=%s x=%s L=%d ((d) passes somewhere)' % (','.join(map(str, u)), x, L), flush=True); continue
        stat['CAND'] = stat.get('CAND', 0) + 1
        print('CAND u=%s x=%s L=%d |x|1=%d 15L=%d Bl=%s' % (','.join(map(str, u)), x, L, abs(x[0]) + abs(x[1]), 15 * L, Bl), flush=True)
    print('RATIO |x|_1/15L top5 %s' % sorted(BEST)[-5:])
    print('SUMMARY seed=%d tries=%d big=%d stat=%s wall=%.0fs' % (seed, tries, big, dict(sorted(stat.items())), time.time() - t0))

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
