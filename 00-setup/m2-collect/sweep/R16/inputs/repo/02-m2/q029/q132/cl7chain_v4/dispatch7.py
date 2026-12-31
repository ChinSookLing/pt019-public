"""PT019-Q130 (Hesper) dispatch7.py -- CL7 dispatch from u (Q116-A00 sec. 2; Q128-A00 sec. 5; routing per Q048-A00 sec. 3).
  dispatch7(u):  domain check (six speeds, positive, strictly increasing, gcd 1) -> E7 (g7.entry) -> all 15 exact not-(d)
                 (g7.d_fails_all) -> lv = g7.lifts(u), d = dim L = g7.rank(lv) -> route:
     d = 0      E0(7) (Q048-A00 sec. 3: excluded on the domain) -> raise E0Violation (never silently passed)
     d = 1,2,3  saturated kernel A = int_kernel(basis_rows(lv)) (6 x (6-d)), x = chain6.solve -> g2cl7.chain_zr (G(7)-r + CL7:
                ZR levels via g1.relation_basis5 / zrd4, C3, rank-2 end threefcl7.certify) -- same construction as g2cl7.mode_chain
     d = 4      frozen Lemma G(7) reader g7.dispatch(u) (HNF rank-2 Lambda, saturation asserted) -> threefcl7.certify (Q042 rank-2
                chain: LR2-SQ above 21L, R7 table at / below)
     d = 5      K1(7) + R12 single deletion threefcl7.reduce12(u, lv) (last basis row) -> threefcl7.certify
     other      DomainError7 (dim L <= 5 always since lifts lie in u^perp; guard only)
  Every exit: 7.14 closed integer acceptance 0 < a < D and 7 min ||a u_l / D|| * D >= D recomputed here.
  Returns dict(dim, route, how, a, D, eq) with eq = (7 * min == D) (equality exit).  TEST harness."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import dom7 as DOM
import g2cl7 as G, threefcl7 as T, d4cl7 as D4
import g7, chain6 as C6
from dom7 import DomainError7

class E0Violation(AssertionError):
    """dim L(u) = 0 on the CL7 domain (would contradict E0(7), Q048-A00 sec. 3)"""

ROUTE = {1: 'G2.chain_zr', 2: 'G2.chain_zr', 3: 'G2.chain_zr', 4: 'g7.dispatch+certify', 5: 'K1+reduce12+certify'}

def dimL(u):
    lv = g7.lifts(u); return lv, (g7.rank(list(lv)) if lv else 0)

def minsafe(u, a, D): return min(min(a * v % D, D - a * v % D) for v in u)

def dispatch7(u, log=None):
    if log is None: log = []
    DOM.check_u(u, 'dispatch7')
    u = list(u)
    if not g7.entry(u): raise DomainError7('dispatch7: E7 false (u not in the CL7 residual domain)')
    if not g7.d_fails_all(u): raise DomainError7('dispatch7: some (d) holds (u not in the CL7 residual domain)')
    lv, d = dimL(u)
    if d == 0:
        raise E0Violation('E0(7) violated: dim L = 0 for %s' % u)
    if d in (1, 2, 3):
        r = 6 - d; Bl = g7.basis_rows(list(lv)); K = g7.int_kernel(Bl, 6)
        A = [[K[q][i] for q in range(r)] for i in range(6)]; x = C6.solve(A, u)
        a_, D_, how = G.chain_zr(u, A, x, log)
    elif d == 4:
        dd = g7.dispatch(u); assert dd is not None
        A = [tuple(rw) for rw in dd['A']]; x = tuple(dd['x'])
        how, a_, D_, L = T.certify(u, A, x)
        log.append('dim 4: G(7) HNF A=%s x=%s -> rank 2: %s %d/%d (|x|_1=%d, 21L=%d)' % (A, x, how, a_, D_, abs(x[0]) + abs(x[1]), 21 * L))
    elif d == 5:
        A, x, key = T.reduce12(u, lv)
        how, a_, D_, L = T.certify(u, A, x)
        log.append("dim 5: K1 ok, R12 single drop (last) A'=%s x'=%s -> rank 2: %s %d/%d (|x'|_1=%d, 21L'=%d)" % (
            A, x, how, a_, D_, abs(x[0]) + abs(x[1]), 21 * L))
    else:
        raise DomainError7('dispatch7: dim L = %d outside 0..5' % d)
    assert D4.ok(u, a_, D_), ('7.14 closed acceptance failed', u, a_, D_)
    m = minsafe(u, a_, D_)
    return dict(dim=d, route=ROUTE[d], how=how, a=a_, D=D_, eq=(7 * m == D_), log=log)
