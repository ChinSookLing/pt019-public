"""PT019-Q099 (Hesper, A03) zr99.py -- TEST harness, no network, no K11.
Q094-A00 sec 3-4: re-run the ZR failure path on the SIGNED basis using Q052's frozen zrd4.py (175ab6d4...3011, unchanged,
imported from a read-only copy of the Q052 zip tree restored from PT019-Q052-A02-SRC.md):
  relation_basis L72 (int_kernel -> exact LLL delta=3/4 (rank 4) / exact Lagrange (rank 3)), failure_ok L83,
  chain6.zr_readout L162 (frozen chain6.py 53a9bfe5..., = Q049), chain_noscan L136.
The Q095 test chain (chain6_v4.py c9e5ca72..., copy, unchanged) runs exactly as in Q095 (F5-INT centre, A49 selector);
two read-only hooks are added at run time (no file is edited):
 (H1) at every point where Q095 recorded a real ZR failure (chain and zr_stress, rank 3/4), with the SAME centre th0, rho, L
      and the SAME A, x: Rf = Z.relation_basis(x); Z.C.zr_readout on Rf; Z.failure_ok; relation validity; signed-basis
      conditions; |b1|_inf < 130L / <= 30L; on the chain the C3 rank drop exactly as chain_noscan L149-155 along Rf[0];
      comparison with Q095's sandbox lll34 basis and with the pairwise basis actually used.
 (H2) every call of chain6_v4.chain (dim L = 1, 2) is ALSO run through the frozen Z.chain_noscan with its two outside
      calls bound in memory to the Q095 versions (Z.C.umn_r := chain6_v4.umn_r -> F5-INT centre; Z.C.certify2 :=
      chain6_v4.certify2 -> A49 selector); the Q095 route is what is returned (path unchanged); routes are compared.
usage: zr99.py sample SEED PER | zr99.py zr SEED PER   (env Q099_OUT = tsv for H1 records, Q099_CHAIN = tsv for H2)"""
import sys, os, hashlib, copy
from fractions import Fraction as F
from math import gcd
HERE = os.path.dirname(os.path.abspath(__file__))
WORK = os.path.join(HERE, 'work99'); FROZ = os.path.join(HERE, 'frozen', 'q052')
PIN = {'zrd4.py': '175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011',
       'chain6.py': '53a9bfe5f5f84002ddd18441003223fac82f84d6566487e05f00cbe675cf5c53',
       'm2_first.py': 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39',
       'umn.py': 'e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0'}
for f, h in PIN.items():
    assert hashlib.sha256(open(os.path.join(FROZ, f), 'rb').read()).hexdigest() == h, f
assert hashlib.sha256(open(os.path.join(WORK, 'chain6_v4.py'), 'rb').read()).hexdigest() == \
    'c9e5ca7238a6d958fb5af5ee83879dbb3275eae86c5413cc24f91871539bfdc4'
sys.path.insert(0, WORK)
import chain6_v4 as V
sys.path.insert(0, FROZ)
import zrd4 as Z
import chain6 as ZC
assert Z.C is ZC and os.path.dirname(os.path.abspath(ZC.__file__)) == FROZ, ZC.__file__
assert hashlib.sha256(open(Z.__file__, 'rb').read()).hexdigest() == PIN['zrd4.py']
# m2_first / umn: the q049 copies are already loaded; they are byte-identical to the frozen Q052 copies (pinned above)
assert hashlib.sha256(open(V.M.__file__, 'rb').read()).hexdigest() == PIN['m2_first.py']

REC = []; CH = []
orig_fail_check = V.fail_check

def frozen_fail(where, u, x, r, th0, rho, L, Mrel, A):
    Rf = Z.relation_basis(list(x))                       # frozen L72 (asserts LLL-reduced for rank 4)
    tf, distf = ZC.zr_readout(list(x), th0, rho, Rf)     # frozen L162
    okf, ratio = Z.failure_ok(r, rho, Rf[0])             # frozen L83
    S, Lv = V.signed_conditions(Rf); bi, b2, txt = V.bound_ok(r, L, Rf[0])
    Bs, _ = V.lll34(list(x))
    rec = dict(where=where, u=tuple(u), x=tuple(x), r=r, L=L, rel=int(V.rel_valid(Rf, list(x))), S=int(S), Lv=int(Lv),
               zr_close=int(tf is not None), fail_ok=int(okf), ratio=ratio, h=max(map(abs, Rf[0])), bound=int(bi), l2=int(b2),
               h_used=max(map(abs, Mrel[0])), same_basis_used=int(Rf == Mrel),
               same_b1_used=int(Rf[0] == list(Mrel[0]) or [-c for c in Rf[0]] == list(Mrel[0])),
               same_basis_q095=int(Rf == Bs), same_b1_q095=int(Rf[0] == Bs[0] or [-c for c in Rf[0]] == Bs[0]),
               dist_le_q095=None, drop=None, cert=None)
    if tf is not None:
        uu = [abs(z) for z in u]; rec['cert'] = int(tf.numerator > 0 and V.M.ok_closed(uu, tf.numerator, tf.denominator))
    if where == 'chain':
        # C3 drop exactly as chain_noscan L149-155, along the frozen b1
        b1 = Rf[0]; g = 0
        for z in b1: g = gcd(g, z)
        ok = g == 1
        B = V.M.int_kernel([b1], r); Bm = [[B[q][i] for q in range(r - 1)] for i in range(r)]
        A2 = [[sum(A[row][i] * Bm[i][q] for i in range(r)) for q in range(r - 1)] for row in range(5)]
        try:
            x2 = ZC.solve(A2, list(u))
            ok = ok and all(any(rw) for rw in A2) and V.M.rank_exact(A2) == r - 1 and [V.dot(rw, x2) for rw in A2] == list(u)
            g2 = 0
            for z in x2: g2 = gcd(g2, z)
            ok = ok and g2 == 1 and V.dot(b1, x) == 0
        except AssertionError:
            ok = False
        rec['drop'] = int(ok)
    REC.append(rec)

def hooked_fail_check(where, u, x, r, th0, rho, L, Mrel):
    out = orig_fail_check(where, u, x, r, th0, rho, L, Mrel)
    A = sys._getframe(1).f_locals['A']
    frozen_fail(where, u, x, r, th0, rho, L, Mrel, A)
    return out
V.fail_check = hooked_fail_check

orig_chain = V.chain
def hooked_chain(u, A, x, log):
    A0 = copy.deepcopy(A); x0 = list(x)
    res = orig_chain(u, A, x, log)
    lg = []; f0 = Z.STATS['fail']
    ZC.umn_r = V.umn_r; ZC.certify2 = V.certify2           # in-memory binding only (Q095 centre / endpoint)
    try:
        fr = Z.chain_noscan(list(u), A0, x0, lg); err = ''
    except Exception as e:
        fr = (None, None, 'EXC'); err = repr(e)[:200]
    CH.append(dict(u=tuple(u), r0=len(x0), q095=(res[2], res[0], res[1]), frozen=fr, nfail=Z.STATS['fail'] - f0,
                   same_route=int(fr[2] == res[2]), same_cert=int(tuple(fr[:2]) == tuple(res[:2])), log=' ; '.join(lg), err=err))
    return res
V.chain = hooked_chain

def summary(tag):
    for where in ('chain', 'stress'):
        for r in (4, 3):
            R = [f for f in REC if f['where'] == where and f['r'] == r]
            if not R: continue
            s = lambda k: sum(1 for f in R if f[k])
            wr = max(f['h'] / ((130 if r == 4 else 30) * f['L']) for f in R); wq = max(f['ratio'] for f in R)
            print('Q099 FROZEN %s %s rank %d: points %d | frozen basis: relation valid %d, signed cond (S %d, %s %d), ZR closes %d '
                  '(cert ok %d), failure_ok(L83) %d, |b1|_inf bound %d, l2 bound %d, worst h/bound %.4f, worst L83 ratio %.4f, '
                  'C3 drop ok %s | vs used pairwise basis: same basis %d, same b1 %d | vs Q095 lll34: same basis %d, same b1 %d'
                  % (tag, where, r, len(R), s('rel'), s('S'), 'Lv' if r == 4 else 'Lagr', s('Lv'), s('zr_close'),
                     sum(1 for f in R if f['cert']), s('fail_ok'), s('bound'), s('l2'), wr, wq,
                     ('%d/%d' % (s('drop'), len(R))) if where == 'chain' else 'n/a',
                     s('same_basis_used'), s('same_b1_used'), s('same_basis_q095'), s('same_b1_q095')), flush=True)
    for f in REC:
        if f['zr_close']:
            print('Q099 FROZEN-CLOSES %s rank %d u=%s x=%s cert=%s' % (f['where'], f['r'], ','.join(map(str, f['u'])),
                  ','.join(map(str, f['x'])), f['cert']))
    if CH:
        print('Q099 NOSCAN %s: chain calls %d; frozen chain_noscan (F5-INT centre, A49 endpoint bound in memory): same route %d, '
              'same certificate %d, exceptions %d; frozen ZR fired %d, failed %d; worst L83 ratio rank4 %.4f rank3 %.4f'
              % (tag, len(CH), sum(c['same_route'] for c in CH), sum(c['same_cert'] for c in CH), sum(1 for c in CH if c['err']),
                 Z.STATS['fire'], Z.STATS['fail'], Z.STATS.get('worst4', 0), Z.STATS.get('worst3', 0)))
        for c in CH:
            if not c['same_route'] or c['err']:
                print('Q099 NOSCAN-DIFF u=%s r0=%d q095=%s frozen=%s | %s %s' % (','.join(map(str, c['u'])), c['r0'], c['q095'],
                      c['frozen'], c['log'], c['err']))
    p = os.environ.get('Q099_OUT')
    if p:
        keys = ['where', 'r', 'L', 'rel', 'S', 'Lv', 'zr_close', 'cert', 'fail_ok', 'h', 'bound', 'l2', 'drop', 'h_used',
                'same_basis_used', 'same_b1_used', 'same_basis_q095', 'same_b1_q095']
        with open(p, 'w') as fh:
            for f in REC:
                fh.write('\t'.join([','.join(map(str, f['u'])), ','.join(map(str, f['x']))] + [str(f[k]) for k in keys]
                                   + ['%.6f' % f['ratio']]) + '\n')
    p = os.environ.get('Q099_CHAIN')
    if p:
        with open(p, 'w') as fh:
            for c in CH:
                fh.write('\t'.join([','.join(map(str, c['u'])), str(c['r0']), repr(c['q095']), repr(c['frozen']),
                                    str(c['same_route']), str(c['same_cert']), str(c['nfail']), c['log'], c['err']]) + '\n')

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'sample': V.sample(int(a[1]), int(a[2])); summary('sample %s %s' % (a[1], a[2]))
    elif a[0] == 'zr': V.zr_stress(int(a[1]), int(a[2])); summary('zr %s %s' % (a[1], a[2]))
