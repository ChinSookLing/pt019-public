"""PT019-Q130 (Hesper) threefcl7.py v3 = Q126 v2 (8f36d1ba...) with R12 = fixed single deletion (canonical
basis_rows order, last row; Q116-A00 sec. 2), the K1(7) norm assertion (Q046-A00 sec. 1) and CL7 domain checks (dom7) at the
reduce12 / certify entries; check() runs one deletion. TEST harness.  --- Q126 docstring follows ---
PT019-Q126 (Hesper) threefcl7.py v2 = Q111 threefcl7.py (e3bded5f...) with the below-threshold witness call d4.witness(u, A, x)
(R7, d4cl7 v2). TEST harness.  --- Q111 docstring follows ---
PT019-Q111 (Hesper) threefcl7.py = Q058 threef.py (71737f81...) with the rank-2 UMN centre on the REAL CL7.a49_select
through the W6 adapter (cl7bind.w6_time: |v|, dedupe, /gcd, pad, sort; t = t'/g; out of domain -> A49Domain, fail closed);
d4 -> d4cl7 (C45 fallback). TEST harness.  --- original docstring follows ---
PT019-Q043 (Opus): 3f (N = 7, dim L = 5) membership and the rank-one -> rank-two reduction (Lemma R12).
For u with dim L(u) = 5: take 4 independent lifts (height-first) -> L' (dim 4, V-spanned, key in K_th(7)) -> saturated rank-2
Lambda' = L'^perp cap Z^6 containing u -> u = A' x'.  Then the signed rank-2 machinery applies: UMN centre (t from a closed
1/6 time for the <= 5 distinct |l.w|; exhaustive search stands in for A49-T01), rho' = 1/(42 L'), LR2-SQ if |x'|_1 > 21 L',
else x' is in the finite domain F_{A'} and gets a pair-denominator / scan witness (stand-in for C45).  Integer acceptance.
usage: threef.py check u1,..,u6 [...]   |  threef.py list FILE COUNT SEED   (random sample of a candidate list)"""
import sys, os, ast, random, itertools
from fractions import Fraction as F
from math import gcd, floor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(1, '/workspace/work/pt019/q029/q099/frozen/q058')   # Q111: frozen Q058 modules (read-only)
import g7, umn, cl7bind as CLB
import d4cl7 as d4   # Q111: rebound copy
import dom7 as DOM   # Q130: domain checks

K1NORM = 4 * g7.H ** 2 + g7.HI ** 2 + g7.HN ** 2          # Q130: 4*4^2 + 23^2 + 19^2 = 954 (Q046-A00 sec. 1)
assert K1NORM == 954
R12DROP = 4                                               # Q130: canonical order (g7.basis_rows sort key), last row
R12CALLS = []                                             # Q130: one entry per reduce12 call (u, drop) -- audit
def reduce12(u, lv, drop=None):
    assert drop is None, 'Q130: R12 is a fixed single deletion (last row); the drop argument is retired'
    DOM.check_u(u, 'reduce12')
    g = 0
    for v in u: g = gcd(g, v)
    assert sum((v // g) ** 2 for v in u) <= K1NORM ** 5, ('K1(7) violated', u)   # K1: ||u/g||_2 <= 954^(5/2), exact squares
    B = g7.basis_rows(list(lv)); assert len(B) == 5
    R12CALLS.append((tuple(u), R12DROP))
    four = B[:R12DROP]                                    # Q130: single deletion of B[4]; no other deletion is computed
    assert g7.rank(four) == 4
    ker = g7.int_kernel(four, 6); Hb = g7.hnf2(ker); A = [(Hb[0][l], Hb[1][l]) for l in range(6)]
    for i, j in itertools.combinations(range(6), 2):
        D = A[i][0] * A[j][1] - A[i][1] * A[j][0]
        if D:
            s = F(u[i] * A[j][1] - u[j] * A[i][1], D); p = F(A[i][0] * u[j] - A[j][0] * u[i], D); break
    assert s.denominator == 1 and p.denominator == 1; x = (int(s), int(p))
    assert [a * x[0] + b * x[1] for a, b in A] == u
    DOM.check_Ax(u, A, x, 2, 'reduce12.out', True)
    return A, x, g7.key_L(four)

def certify(u, A, x):
    DOM.check_Ax(u, A, x, 2, 'certify', False)          # Q130: entry domain check (gcd(u) not required here, see dom7)
    w, v = umn.construct(A); t = CLB.w6_time(v, 'certify'); th = (t * w[0], t * w[1])   # Q111: W6 adapter + real CL7.a49_select
    L = max(abs(a) + abs(b) for a, b in A); rho = F(1, 42 * L)
    assert all(rho * (abs(a) + abs(b)) <= d4.nrm(a * th[0] + b * th[1]) - F(1, 7) for a, b in A)
    if abs(x[0]) + abs(x[1]) > 21 * L:
        tt = d4.lr2sq(th, rho, x[0], x[1]); a_, D_ = tt.numerator, tt.denominator; how = 'LR2-SQ'
    else:
        a_, D_ = d4.witness(u, A, x); how = 'table'   # Q126: R7 (no scan, no C45)
    assert d4.ok(u, a_, D_)
    return how, a_, D_, L

def check(u, verbose=True):
    u = sorted(u); lv = g7.lifts(u); r = g7.rank(list(lv)) if lv else 0
    e = g7.entry(u); dfail = g7.d_fails_all(u) if e else None
    out = dict(u=u, dimL=r, E7=e, dfail=dfail)
    if r == 5:
        A, x, key = reduce12(u, lv)                      # Q130: R12 single deletion (was: five drops, best ratio)
        how, a_, D_, L = certify(u, A, x)
        best = (F(abs(x[0]) + abs(x[1]), 21 * L), R12DROP, A, x, how, a_, D_)
        out.update(best=best)
        if verbose:
            print('u=%s dimL=5 E7=%s all(d)fail=%s | R12 single drop (last): |x\'|_1/(21L\')=%s via %s, A\'=%s, x\'=%s, witness %d/%d' % (
                u, e, dfail, best[0], best[4], best[2], best[3], best[5], best[6]), flush=True)
    elif verbose:
        print('u=%s dimL=%d E7=%s all(d)fail=%s' % (u, r, e, dfail))
    return out

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'check':
        for s in a[1:]: check(list(map(int, s.split(','))))
    elif a[0] == 'list':
        U = [tuple(map(int, l.split()[1:7])) for l in open(a[1]) if l.startswith('U')]
        rng = random.Random(int(a[3])); pick = rng.sample(U, int(a[2]))
        inR = lr = tab = 0
        for u in pick:
            o = check(list(u), verbose=False)
            assert o['dimL'] == 5
            if o['E7'] and o['dfail']: inR += 1
            if o['best'][4] == 'LR2-SQ': lr += 1
            else: tab += 1
        print('PROFILE-1 sample %d of %d: dim L = 5 all; in R7 (E7 and all 15 (d) fail) %d; reduction R12 certified all '
              '(best drop: LR2-SQ %d, finite table %d)' % (len(pick), len(U), inR, lr, tab))
