"""PT019-Q143 (Hesper, A03) directed construction v3 (echelon plane), TEST.
Observation (Q143 diagnostics, logs/diag143.out): on dim-4 inputs the frozen m2_first.int_kernel applied to the three
kept rows Bl[0..2] typically returns the echelon basis A with two unit rows e1, e2 at coordinates (j, k), so x = (u_j, u_k)
and every other u_l = a_l u_j + b_l u_k with L = max(|a_l| + |b_l|).  We build u directly in that form:
  choose j, k (unit rows) and for the other three coordinates l small rows (a_l, b_l) with |a_l| + |b_l| <= LMAX
  (P-perp is then spanned by e_l - a_l e_j - b_l e_k, entries <= LMAX: short, lift shape);
  choose h of lift shape for the pair (i,5) with i, 5 not in {j, k} (heavy coordinates on rows of full weight):
  h_5 = -q, h_i = -q + e, |e| <= 4, other coords in [-4,4];
  (u_j, u_k) = +-(h.c2, -h.c1)/g with c1, c2 the columns of A; u = A (u_j, u_k): u is in P and in h-perp.
Bound: |x|_1 <= sum_l |h_l| (|a_l| + |b_l|) / g, so heavy h on rows of weight L can exceed 15 L.
Keep u if positive, distinct, max at coordinate 5 (so h stays a lift for the pair (i,5)); then the frozen functions
decide (M.lifts, rank, basis_rows, drop 3, int_kernel, threshold, M.entry, M.d_all_fail), as chain6_v7.handle does.
usage: con143c.py SEED TRIES LMAX QMIN"""
import sys, os, random, time
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from con143 import M, aux, dot

def main(seed, tries, lmax, qmin):
    rng = random.Random(seed); t0 = time.time(); stat = {}; seen = set(); best = []
    for _ in range(tries):
        j, k, i = rng.sample(range(4), 3)
        A = [None] * 5; A[j] = [1, 0]; A[k] = [0, 1]
        for l in range(5):
            if A[l] is None:
                while True:
                    a, b = rng.randint(-lmax, lmax), rng.randint(-lmax, lmax)
                    if 0 < abs(a) + abs(b) <= lmax: break
                A[l] = [a, b]
        q = rng.randint(qmin, 15) * rng.choice((1, -1))
        h = [rng.randint(-4, 4) for _ in range(5)]; h[4] = -q; h[i] = -q + rng.randint(-4, 4)
        P, Q = dot(h, [r[0] for r in A]), dot(h, [r[1] for r in A]); g = gcd(P, Q)
        if g == 0: continue
        x = (Q // g, -P // g)
        if x[0] < 0: x = (-x[0], -x[1])
        u = [dot(r, x) for r in A]
        if min(u) <= 0 or len(set(u)) < 5: stat['sign'] = stat.get('sign', 0) + 1; continue
        if u[4] != max(u): stat['maxpos'] = stat.get('maxpos', 0) + 1; continue
        gg = 0
        for v in u: gg = gcd(gg, v)
        u = sorted(v // gg for v in u)
        if u[-1] <= 32 or tuple(u) in seen: stat['small/seen'] = stat.get('small/seen', 0) + 1; continue
        seen.add(tuple(u))
        r = aux(u)
        if r is None or r[0] != 'ok':
            key = 'dim%s' % (r[1] if r else 0); stat[key] = stat.get(key, 0) + 1; continue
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
    print('RATIO |x|_1/15L top5 %s' % ['%.3f' % v for v in sorted(best)[-5:]])
    print('SUMMARY seed=%d tries=%d lmax=%d qmin=%d stat=%s wall=%.0fs' % (seed, tries, lmax, qmin, dict(sorted(stat.items())), time.time() - t0))

if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
