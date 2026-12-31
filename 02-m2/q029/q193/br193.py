"""PT019-Q193 (Hesper) CL7 version of the Q170 sec 2.2 CITE-ZR bridge TEST on the frozen readout chain6.zr_readout (frozen chain6.py L162-194,
text-identical to chain6_v8 L328-360 and chain6_v9 L361-393) with the frozen basis zrd4.relation_basis and zrd4.failure_ok.
Per trial (rank r in {3, 4}): random 5 x r family A (entries in [-3, 3], rows nonzero, rank r) -> L, rho = 1/(30L); random
primitive x (entries up to 10^K); random rational centre theta0 (the failure part of ZR-D is independent of the centre's
safety, Q058 GEO); Mrel = zrd4.relation_basis(x).  Checks:
  (EX)  the readout's best value equals min over its 2^(r-1) cosets of the closed-form 1-D minimum (Helly in R^1):
        min_s max_c |a_c + s x_c| = max( max_{x_c = 0} |a_c| , max_{c < c', x_c x_c' != 0} |a_c x_c' - a_c' x_c| / (|x_c| + |x_c'|) );
  (NC)  the nearest-integer coset k0 = round(Mrel theta0) is among the enumerated cosets;
  (ZRD) readout None  =>  zrd4.failure_ok(r, rho, b1) (rank 4: 4 rho^2 |b1|^2 / 25 <= 3; rank 3: rho^2 |b1|^2 <= 1);
  (BR)  if the nearest coset's exact minimum is < rho, the readout fires (the step ZR-D's proof uses).
Diagnostic (rank 3, only when the full box has <= BOXMAX cosets): strict hits in cosets OUTSIDE the 2^(r-1) enumerated ones
while the readout returned None -- shows that general completeness is NOT what the bridge uses.
usage: python3 -I br193.py FROZDIR SEED PER_RANK G2CL7_PATH; rank 5/4/3, six rows, rho = 1/(42L), basis/fail_bound as g2cl7 v3"""
import sys, os, random, itertools, hashlib
from fractions import Fraction as F
from math import gcd, floor, ceil

FP = {'zrd4.py': '175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011',
      'chain6.py': '53a9bfe5f5f84002ddd18441003223fac82f84d6566487e05f00cbe675cf5c53',
      'm2_first.py': 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39',
      'g1.py': 'e6ade9a2fe7009ccfb70054376abde31dbfc1444083295915b824ebe49340b17'}
G2CL7 = sys.argv[4]; G2SHA = '9c0c4d1b6487846772f5df5936d14fdffd059c5df365e1183c36f42b7a0f58fe'
FROZ = sys.argv[1]
for f, h in FP.items(): assert hashlib.sha256(open(os.path.join(FROZ, f), 'rb').read()).hexdigest() == h, f
sys.path.insert(0, FROZ)
import m2_first as M, chain6 as C, zrd4 as Z, g1 as G1, ast
_src = open(G2CL7, 'rb').read(); assert hashlib.sha256(_src).hexdigest() == G2SHA
_fb = next(n for n in ast.parse(_src).body if isinstance(n, ast.FunctionDef) and n.name == 'fail_bound')
_ns = {'n2': Z.n2}; exec(compile(ast.Module([_fb], []), G2CL7, 'exec'), _ns); fail_bound = _ns['fail_bound']   # g2cl7 L83-88 verbatim
def rel_basis(x): return G1.relation_basis5(x)[0] if len(x) == 5 else Z.relation_basis(x)                      # = g2cl7 L80-81
BOXMAX = 400


def dot(a, b): return sum(p * q for p, q in zip(a, b))


def particular(Mrel, k, r):
    """any theta with Mrel theta = k (exact Gauss-Jordan over all columns; free columns 0)"""
    m = len(Mrel); aug = [[F(v) for v in row] + [F(kk)] for row, kk in zip(Mrel, k)]; piv = []; row = 0
    for c in range(r):
        p = next((i for i in range(row, m) if aug[i][c] != 0), None)
        if p is None: continue
        aug[row], aug[p] = aug[p], aug[row]
        for i in range(m):
            if i != row and aug[i][c] != 0:
                f = aug[i][c] / aug[row][c]; aug[i] = [a - f * b for a, b in zip(aug[i], aug[row])]
        piv.append(c); row += 1
    assert row == m
    th = [F(0)] * r
    for i, c in enumerate(piv): th[c] = aug[i][r] / aug[i][c]
    assert [dot(rw, th) for rw in Mrel] == list(k)
    return th


def helly(a0, x):
    vals = [abs(a) for a, xc in zip(a0, x) if xc == 0]
    nz = [(a, xc) for a, xc in zip(a0, x) if xc != 0]
    for (a, p), (b, q) in itertools.combinations(nz, 2):
        vals.append(abs(a * q - b * p) / (abs(p) + abs(q)))
    return max(vals) if vals else F(0)


def coset_min(Mrel, k, th0, x):
    thk = particular(Mrel, k, len(x)); return helly([thk[c] - th0[c] for c in range(len(x))], x)


def main(seed, per):
    rng = random.Random(seed)
    for r in (5, 4, 3):
        st = dict(trials=0, fire=0, fail=0, ex_ok=0, nc_ok=0, zrd_ok=0, br_ok=0, box_checked=0, outside_hit_on_fail=0,
                  outside_hit_on_fire=0)
        worst = 0.0
        while st['trials'] < per:
            A = [[rng.randint(-3, 3) for _ in range(r)] for _ in range(6)]
            if not all(any(rw) for rw in A) or M.rank_exact(A) != r: continue
            L = max(sum(map(abs, rw)) for rw in A); rho = F(1, 42 * L)
            K = rng.randint(1, 9); x = [rng.randint(-10 ** K, 10 ** K) for _ in range(r)]
            g = 0
            for z in x: g = gcd(g, z)
            if g != 1: continue
            th0 = [F(rng.randint(0, 10 ** 6), rng.randint(1, 10 ** 6)) for _ in range(r)]
            Mrel = [list(b) for b in rel_basis(x)]
            t, best = C.zr_readout(x, th0, rho, Mrel)
            st['trials'] += 1
            z = [dot(m, th0) for m in Mrel]
            enum = list(itertools.product(*[(floor(v), floor(v) + 1) for v in z]))
            mins = {k: coset_min(Mrel, k, th0, x) for k in enum}
            assert best == min(mins.values()), ('EX', x, th0); st['ex_ok'] += 1
            k0 = tuple(floor(v) if v - floor(v) <= F(1, 2) else floor(v) + 1 for v in z)
            assert k0 in mins; st['nc_ok'] += 1
            if mins[k0] < rho: assert t is not None, ('BR', x)
            st['br_ok'] += 1
            if t is None:
                st['fail'] += 1; ok, ratio = fail_bound(r, rho, Mrel[0]); assert ok, ('ZRD', r, x, th0); st['zrd_ok'] += 1
                worst = max(worst, ratio)
            else:
                st['fire'] += 1
            if r == 3:
                half = [ceil(rho * sum(map(abs, m))) for m in Mrel]
                box = [range(floor(v) - h, floor(v) + h + 2) for v, h in zip(z, half)]
                size = 1
                for b in box: size *= len(b)
                if size <= BOXMAX:
                    st['box_checked'] += 1
                    out = [k for k in itertools.product(*box) if k not in mins and coset_min(Mrel, k, th0, x) < rho]
                    if out: st['outside_hit_on_fail' if t is None else 'outside_hit_on_fire'] += 1
        print('BR193 seed=%d rank %d: %s; worst failure_ok ratio %.4f' % (seed, r, st, worst), flush=True)
    print('BR193 seed=%d: all assertions (EX, NC, BR, ZRD) held' % seed)


if __name__ == '__main__':
    main(int(sys.argv[2]), int(sys.argv[3]))
