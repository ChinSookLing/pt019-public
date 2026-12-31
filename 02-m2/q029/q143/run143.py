"""PT019-Q143 (Hesper, A03) full chain6_v7 run from u for the directed inputs (TEST).
Imports chain6_v7.py (2a784d77..., unchanged; its import-time pins check frozen q052 sources, cl7load v3.1, A49 v2 bind)
and, for each u, repeats EXACTLY the per-u filters of chain6_v7.sample (positive, distinct, gcd 1, M.entry = E_6,
M.lifts / rank, e0_lift(u,0) in L(u), M.d_all_fail) and then calls chain6_v7.handle(u, {lifts, dimL}) -- the real v7 path.
Around the call it records (read-only, recomputed with the same frozen functions): L(u) size, basis_rows order with keys
(max|h|, h), deleted row Bl[3], three kept rows, aux matrix A (int_kernel), rank, x, L, |x|_1 vs 15L, route, witness a/D,
and the closed certificate N*min(r_i, D-r_i) >= D (N = 6) per coordinate with slack and equality flags.
usage: run143.py U1,U2,U3,U4,U5 [...]   (or -f FILE with one u per line, first tsv column)"""
import sys, os, io, contextlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import chain6_v7 as V
import hashlib
assert hashlib.sha256(open(V.__file__, 'rb').read()).hexdigest() == '2a784d77a7cf390da4b2301120e4a5dd609e16beca05f5b81f6119aaac418828'
M = V.M
from math import gcd

def one(u):
    u = list(u)
    assert u == sorted(u) and min(u) > 0 and len(set(u)) == 5 and u[-1] > 32
    g = 0
    for v in u: g = gcd(g, v)
    assert g == 1
    e, _ = M.entry(u); assert e, 'E_6 fails'
    lv = M.lifts(u); dl = M.rank_exact(lv)
    h0 = V.e0_lift(u, 0); assert h0 in set(lv)
    df, dl10 = M.d_all_fail(u); assert df, '(d) passes'
    assert dl == 4
    Bl = M.basis_rows(lv); three = Bl[:3]
    Kk = M.int_kernel(three, 5); A = [[Kk[q][i] for q in range(2)] for i in range(5)]; x = V.solve(A, u)
    L = max(abs(a) + abs(b) for a, b in A)
    nrec = len(V.R12REC)
    log, how = V.handle(u, dict(lifts=lv, dimL=dl))          # the real v7 path
    rec = V.R12REC[nrec]
    assert rec[0] == tuple(u) and rec[1] == [tuple(b) for b in Bl] and rec[3] == tuple(Bl[3])
    a_, D_ = rec[6], rec[7]
    cert = []
    for v in u:
        r = a_ * v % D_; m = min(r, D_ - r); cert.append((v, r, m, 6 * m - D_))
    out = []
    out.append('u=%s' % ','.join(map(str, u)))
    out.append('  E_6 ok; dim L = %d; |L(u)| = %d (distinct %d); e0 lift %s in L(u); (d) all fail: max (mu-thr) = %s' %
               (dl, len(lv), len(set(lv)), h0, float(max(t[2] for t in dl10))))
    out.append('  K1: |u|_2^2 = %d <= 634^4' % sum(v * v for v in u))
    out.append('  basis_rows (ascending key (max|h|, h), greedy independent): ' +
               ' < '.join('Bl[%d]=(%s) key %d' % (t, ','.join(map(str, b)), max(map(abs, b))) for t, b in enumerate(Bl)))
    out.append('  drop R12DROP=3: deleted Bl[3] = (%s); kept rank %d' % (','.join(map(str, Bl[3])), M.rank_exact(three)))
    out.append('  aux A (int_kernel of kept rows, 5x2) rows = %s; rank %d; A x = u with x = (%d,%d)' %
               (' '.join('(%d,%d)' % tuple(r) for r in A), M.rank_exact(A), x[0], x[1]))
    out.append('  threshold: L = max|A_l|_1 = %d, 15L = %d, |x|_1 = %d -> %s (strict >)' %
               (L, 15 * L, abs(x[0]) + abs(x[1]), 'LR2-SQ' if abs(x[0]) + abs(x[1]) > 15 * L else 'table'))
    out.append('  deleted-row check: Bl[3].u = %d, Bl[3].A = (%d,%d) (nonzero: not in kept span)' %
               (V.dot(Bl[3], u), V.dot(Bl[3], [r[0] for r in A]), V.dot(Bl[3], [r[1] for r in A])))
    out.append('  v7 log: %s' % ' ; '.join(log))
    out.append('  route %s witness a/D = %d/%d; closed cert 6*min(r,D-r) >= D: ' % (how, a_, D_) +
               ' '.join('u=%d r=%d min=%d 6min-D=%d%s' % (v, r, m, s, ' EQ' if s == 0 else '') for v, r, m, s in cert) +
               ' -> %s, equalities %d' % ('PASS' if all(s >= 0 for *_, s in cert) and 0 < a_ < D_ else 'FAIL', sum(1 for *_, s in cert if s == 0)))
    return how, out, (u, Bl, A, x, L, how, a_, D_, cert)

if __name__ == '__main__':
    a = sys.argv[1:]
    us = []
    if a and a[0] == '-f':
        for line in open(a[1]):
            if line.strip(): us.append([int(t) for t in line.split()[0].split(',')])
    else:
        us = [[int(t) for t in s.split(',')] for s in a]
    cnt = {}; tsv = os.environ.get('Q143_TSV'); rows = []
    for u in us:
        how, out, rec = one(u)
        cnt[how] = cnt.get(how, 0) + 1
        print('\n'.join(out), flush=True); rows.append(rec)
    print('Q143 RUN: %d inputs, routes %s; R12 calls %d (all drop %s); CHECK6 pass %d fail %d; F5-INT calls %d fail %d ood %d; A49 calls %d'
          % (len(us), cnt, len(V.R12REC), sorted({r[2] for r in V.R12REC}), V.CHK['ok'], V.CHK['bad'], len(V.F5TAB), len(V.F5FAIL),
             len(V.F5OOD), len(V.A49TAB)))
    if tsv:
        with open(tsv, 'w') as fh:
            for u, Bl, A, x, L, how, a_, D_, cert in rows:
                fh.write('%s\t%s\t%s\t%s\t%d\t%d\t%d\t%s\t%d\t%d\t%d\n' % (','.join(map(str, u)), ';'.join(','.join(map(str, b)) for b in Bl),
                         ','.join(map(str, Bl[3])), ';'.join('%d,%d' % tuple(r) for r in A), x[0], x[1], L, how, a_, D_,
                         sum(1 for *_, s in cert if s == 0)))
