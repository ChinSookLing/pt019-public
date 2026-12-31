"""PT019-Q143 (Hesper, A03) exhaustive enumeration in the echelon parametrisation (TEST, pure-Python pre-filter + frozen check).
Coordinates (abstract): X = u_j, Y = u_k (unit rows of the auxiliary basis), and three coordinates i, m, 5 with rows
R_l = (a_l, b_l), 0 < |a_l| + |b_l| <= LMAX, u_l = a_l X + b_l Y.  Lift h of the pair (i,5) (B1-7 sec 4.1 shape):
h = (y_X, y_Y, -q + e, y_m, -q), y, e in [-4,4], q in [1,15] (q > 0 w.l.o.g.: h -> -h).
h.u = 0  <=>  c1 X + c2 Y = 0,  c1 = y_X + h_i a_i + y_m a_m + h_5 a_5,  c2 = y_Y + h_i b_i + y_m b_m + h_5 b_5,
so (X, Y) = (c2, -c1)/g up to sign, g = gcd(c1, c2), needing c1 c2 < 0.  Design ratio (|c1| + |c2|)/g vs 15 * Lrow,
Lrow = max(1, |R_i|_1, |R_m|_1, |R_5|_1).  Pre-filter: X + Y > 15 * Lrow * FRAC, u positive, distinct,
u_5 strict max.  Survivors (deduplicated sorted primitive u) go to the frozen check aux() = chain6_v7.handle's own
dim-4 steps (M.lifts, rank, basis_rows, drop 3, int_kernel), then M.entry and M.d_all_fail.
usage: enum143.py LMAX FRAC OUTTSV"""
import sys, os, itertools, time
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from con143 import M, aux

def main(lmax, frac, out):
    t0 = time.time()
    rows = [(a, b) for a in range(-lmax, lmax + 1) for b in range(-lmax, lmax + 1) if 0 < abs(a) + abs(b) <= lmax]
    cand = set(); npre = 0
    for Ri in rows:
        for Rm in rows:
            for R5 in rows:
                Lr = max(1, abs(Ri[0]) + abs(Ri[1]), abs(Rm[0]) + abs(Rm[1]), abs(R5[0]) + abs(R5[1]))
                need = 15 * Lr * frac
                for q in range(1, 16):
                    for e in range(-4, 5):
                        hi = -q + e
                        for ym in range(-4, 5):
                            B1 = hi * Ri[0] + ym * Rm[0] - q * R5[0]; B2 = hi * Ri[1] + ym * Rm[1] - q * R5[1]
                            if abs(B1) + abs(B2) + 8 <= need: continue
                            for yX in range(-4, 5):
                                c1 = B1 + yX
                                for yY in range(-4, 5):
                                    c2 = B2 + yY
                                    if c1 * c2 >= 0: continue
                                    g = gcd(c1, c2); X = abs(c2) // g; Y = abs(c1) // g
                                    if X + Y <= need: continue
                                    ui = Ri[0] * X + Ri[1] * Y; um = Rm[0] * X + Rm[1] * Y; u5 = R5[0] * X + R5[1] * Y
                                    if min(ui, um) <= 0 or u5 <= max(X, Y, ui, um) or len({X, Y, ui, um}) < 4: continue
                                    npre += 1
                                    u = [X, Y, ui, um, u5]; gg = 0
                                    for v in u: gg = gcd(gg, v)
                                    cand.add(tuple(sorted(v // gg for v in u)))
    print('PRE lmax=%d frac=%.2f: pre-filter hits %d, distinct sorted primitive u %d (%.0fs)' % (lmax, frac, npre, len(cand), time.time() - t0), flush=True)
    stat = {}; ratios = []
    with open(out, 'w') as fh:
        for u in sorted(cand, key=lambda v: (v[-1], v)):
            u = list(u)
            if time.time() - t0 > WALL: stat['WALLSTOP'] = 1; break
            if u[-1] <= 32: stat['small'] = stat.get('small', 0) + 1; continue
            r = aux(u)
            if r is None or r[0] != 'ok':
                k = 'dim%s' % (r[1] if r else 0); stat[k] = stat.get(k, 0) + 1; continue
            _, lv, Bl, A2, x2, L2 = r
            x1n = abs(x2[0]) + abs(x2[1]); ratios.append((x1n / (15 * L2), u))
            if x1n <= 15 * L2:
                stat['thr_fail'] = stat.get('thr_fail', 0) + 1; continue
            e_, _ = M.entry(u)
            df = M.d_all_fail(u)[0] if e_ else None
            tag = 'CAND' if (e_ and df) else ('ENTRYFAIL' if not e_ else 'DPASS')
            stat[tag] = stat.get(tag, 0) + 1
            fh.write('%s\t%s\t%d\t%d\t%d\t%s\t%s\n' % (','.join(map(str, u)), ','.join(map(str, x2)), L2, x1n, 15 * L2, tag,
                     ';'.join(','.join(map(str, b)) for b in Bl)))
            fh.flush()
    ratios.sort()
    print('TOP ratio |x|_1/15L (frozen):', [('%.3f' % a, ','.join(map(str, u))) for a, u in ratios[-5:]])
    print('SUMMARY lmax=%d frac=%.2f stat=%s wall=%.0fs' % (lmax, frac, dict(sorted(stat.items())), time.time() - t0))

WALL = float(os.environ.get('Q143_WALL', '100'))
if __name__ == '__main__':
    main(int(sys.argv[1]), float(sys.argv[2]), sys.argv[3])
