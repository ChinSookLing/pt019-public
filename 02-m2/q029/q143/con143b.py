"""PT019-Q143 (Hesper, A03) directed construction v2 (aligned plane), TEST.
Upper bound that guides it (exact, any lift h outside P-perp, P = auxiliary plane, A = 5x2 aux basis, u = A x):
  h.u = 0  =>  x1 (h.A1) + x2 (h.A2) = 0  =>  x = +-(h.A2, -h.A1)/g,  g = gcd(h.A1, h.A2)
  =>  |x|_1 = (|h.A1| + |h.A2|)/g <= sum_l |h_l| (|A_l1| + |A_l2|) / g <= L |h|_1 / g.
So |x|_1 > 15L needs |h|_1 > 15 g and near-alignment: every row l with h_l != 0 has |A_l1|+|A_l2| close to L and the
signs of h_l A_l1 (resp. h_l A_l2) constant in l. We build exactly that:
  h of lift shape for the pair (i,5): h_5 = -q, h_i = -q + e, other coords y_l in [-4,4] (q in [QMIN,15], |e| <= 4);
  rows A_l = (s1 t_l alpha_l, s2 t_l (L - alpha_l)), t_l = sgn(h_l) (random if 0); alpha_l in [0, L/3] on rows with
  t_l = sgn(h_5) (the heavy rows i, 5) and in [2L/3, L] on the others, so u_l = s1 s2 t_l (alpha_l Q+ - beta_l P+) keeps one sign;
  x = (h.A2, -h.A1)/g, u = A x (sign-normalised, positive, distinct, max at position i or 5 so h stays a lift), sorted.
Then the frozen functions decide everything (M.lifts, rank, basis_rows, drop 3, int_kernel, threshold) exactly as
chain6_v7.handle; survivors get M.entry (E_6) and M.d_all_fail.
usage: con143b.py SEED TRIES QMIN LMAX"""
import sys, os, random, time
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from con143 import M, aux, dot

def sg(v): return (v > 0) - (v < 0)

def main(seed, tries, qmin, lmax):
    rng = random.Random(seed); t0 = time.time(); stat = {}; seen = set(); best = []
    for _ in range(tries):
        L = rng.randint(2, lmax); i = rng.randrange(4); q = rng.randint(qmin, 15) * rng.choice((1, -1))
        h = [rng.randint(-4, 4) for _ in range(5)]; h[4] = -q; h[i] = -q + rng.randint(-4, 4)
        s1, s2 = rng.choice((1, -1)), rng.choice((1, -1))
        A = []; ts = [sg(h[l]) or rng.choice((1, -1)) for l in range(5)]
        lo = list(range(0, L // 3 + 1)); hi = list(range((2 * L + 2) // 3, L + 1)); rng.shuffle(lo); rng.shuffle(hi)
        for l in range(5):
            t = ts[l]; pool = lo if t == -sg(q) else hi          # sign rule: heavy rows low alpha, distinct where possible
            al = pool.pop() if pool else rng.randint(0, L // 3) if t == -sg(q) else rng.randint((2 * L + 2) // 3, L)
            A.append([s1 * t * al, s2 * t * (L - al)])
        if M.rank_exact(A) != 2: continue
        P, Q = dot(h, [r[0] for r in A]), dot(h, [r[1] for r in A]); g = gcd(P, Q)
        if g == 0: continue
        x = (Q // g, -P // g); u = [dot(r, x) for r in A]
        if all(v < 0 for v in u): u = [-v for v in u]
        if min(u) <= 0 or len(set(u)) < 5: stat['sign'] = stat.get('sign', 0) + 1; continue
        mx = u.index(max(u))
        if mx not in (i, 4): stat['maxpos'] = stat.get('maxpos', 0) + 1; continue
        gg = 0
        for v in u: gg = gcd(gg, v)
        u = sorted(v // gg for v in u)
        if u[-1] <= 32 or tuple(u) in seen: continue
        seen.add(tuple(u))
        r = aux(u)
        if r is None or r[0] != 'ok': stat['dim%s' % (r[1] if r else 0)] = stat.get('dim%s' % (r[1] if r else 0), 0) + 1; continue
        _, lv, Bl, A2, x2, L2 = r
        R = (abs(x2[0]) + abs(x2[1])) / (15 * L2); best.append(R)
        if abs(x2[0]) + abs(x2[1]) <= 15 * L2: stat['thr'] = stat.get('thr', 0) + 1; continue
        stat['thrpass'] = stat.get('thrpass', 0) + 1
        e, _ = M.entry(u)
        if not e:
            stat['entryfail'] = stat.get('entryfail', 0) + 1; print('THR_ONLY u=%s x=%s L=%d' % (','.join(map(str, u)), x2, L2), flush=True); continue
        df, _ = M.d_all_fail(u)
        if not df:
            stat['dpass'] = stat.get('dpass', 0) + 1; print('THR_ENTRY u=%s x=%s L=%d' % (','.join(map(str, u)), x2, L2), flush=True); continue
        stat['CAND'] = stat.get('CAND', 0) + 1
        print('CAND u=%s x=%s L=%d |x|1=%d 15L=%d Bl=%s' % (','.join(map(str, u)), x2, L2, abs(x2[0]) + abs(x2[1]), 15 * L2,
              ';'.join(','.join(map(str, b)) for b in Bl)), flush=True)
    print('RATIO |x|_1/15L top5 %s' % sorted(best)[-5:])
    print('SUMMARY seed=%d tries=%d qmin=%d lmax=%d stat=%s wall=%.0fs' % (seed, tries, qmin, lmax, dict(sorted(stat.items())), time.time() - t0))

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
