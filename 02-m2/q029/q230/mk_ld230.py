"""PT019-Q230 (Hesper A03) mk_ld230.py -- L_d (the Q173 CP04 'LR2-SQ formula and integer closure' row, N = 7, dim L = d = 1..5) as an
explicit monomial vector, its term split, a re-pricing in the Q225-A02 C2 primitive table, and the projection of the Q225-A02 LR7-IP
ledger (k225.py) into the same variable, for the coeffmax of Q220-A00 sec 3.  Deterministic, integers / Fractions only, no input
besides the two frozen packs.  TEST arithmetic; the price mapping for C2 is stated in the output (IDEA until A00 / Opus sign it).
usage: python3.12 -I -B mk_ld230.py CP04_DIR K225_PY > ld230.out
  CP04_DIR = unpacked PT019-Q173-GPT-C-CP04 (recalc.py 7973457e..., run in a private temporary copy: recalc writes its TSVs to its own dir)
  K225_PY  = q225/a02/pack/k225.py (420732a3...), executed without its final main() call"""
import sys, os, hashlib, shutil, tempfile, runpy, io, contextlib
from fractions import Fraction as Fr
CP, K = sys.argv[1], sys.argv[2]
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
assert sha(os.path.join(CP, 'recalc.py')) == '7973457ede95586e2a9c78ba7b80831955e0b62a89d61094c581cb8428a11e49'
RC_SHA = sha(os.path.join(CP, 'route_components.tsv'))
assert sha(K) == '420732a3e73f893bdc85dd3696737d275c69eef765f05946c9c88f19e105f727'
tmp = tempfile.mkdtemp(prefix='q230cp04_'); T = os.path.join(tmp, 'cp04'); shutil.copytree(CP, T)
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path(os.path.join(T, 'recalc.py'))
L = g['lr2'].__globals__; shutil.rmtree(tmp)
coeff = L['coeff']; C = L['C']; Bv = L['B']; w = L['w']; M = L['M']; A = L['A']; G0 = L['G']; PHI = L['PHI']; invcost = L['invcost']
closed = L['closed']; lr2 = L['lr2']
def vec(p): c = coeff(p); assert all(x.denominator == 1 for x in c); return [int(x) for x in c]
def fmt(v): return ' + '.join(('%d' % c) + ('' if i == 0 else '*b' if i == 1 else '*b^%d' % i) for i, c in enumerate(v) if c) or '0'
rc = {}
for line in open(os.path.join(CP, 'route_components.tsv')).read().splitlines()[1:]:
    f = line.split('\t')
    if f[0] == '7' and f[3] == 'LR2-SQ formula and integer closure': rc[int(f[1])] = [int(x) for x in f[5].split(',')]
H = {h[1]: h for h in L['heights'] if h[0] == 7 and h[2] == 2}
LS = {int(r['dim_L']): r for r in L['ls'] if r['N'] == '7' and r['r'] == '2'}
print('== Q230 L_d (N = 7, rank 2, LR2-SQ row) -- CP04 recalc.py 7973457e, route_components.tsv %s' % RC_SHA[:16])
print('variable b = log2 max original positive speed (CP04 recalc.py L198-199: w = b+1); basis b^0..b^4; coefficients are integers')
# C2 primitive table of Q225-A02 sec 1.1 (Adds/compares A(w)=w+1 and M(w1,w2)=(w1+1)(w2+1) are the same in both packs)
def G2(s): return (s * 5 + 6) * (s + 1)
def D2(w1, w2): return (w1 + 2) * (w2 + 1)
def PHI_C2(beta): b2 = beta * 2 + 3; return G2(b2) * 2 + M(b2, b2) * 8 + A(b2) * 2
def inv_C2(s): return G2(s) * 3 + D2(s * 2 + 2, s + 1)        # egcd 3*G2 (Q225 sec 1.1) + one final reduction (mapping, IDEA)
LD = {}
for d in range(1, 6):
    N_, d_, r_, a, xs, W, V, D = H[d][:8]
    off = int(LS[d]['x_bits_offset_from_b']); assert int(LS[d]['A_bits']) == a
    x = w + off; n = 6
    tot, h = lr2(7, d, a, x, W, D); tot = tot + closed(n, h, w, 5)
    v = vec(tot); assert v == rc[d], (d, v, rc[d])
    parts = [('64*PHI(h)', 64 * PHI(h)), ('G(x+1)', G0(x + 1)), ('invcost(x+1)', invcost(x + 1)), ('32*M(h,h)', 32 * M(h, h)),
             ('64*A(h)', 64 * A(h)), ('closed(6,h,w,5)', closed(n, h, w, 5))]
    s = C(0)
    for _, p in parts: s = s + p
    assert vec(s) == v
    c2 = 64 * PHI_C2(h) + G2(x + 1) + inv_C2(x + 1) + 32 * M(h, h) + 64 * A(h) + closed(n, h, w, 5)
    LD[d] = dict(v2=v, c2=vec(c2))
    print('d=%d  a=%d  x=b+%d  W=%d  D=%d  h(uniform operand width)=%s' % (d, a, off + 1, W, D, fmt(vec(h))))
    print('   L_d (CP04 native = Q225 V2 table: A, M, G0, PHI_V2; abstract invcost)  deg %d:  %s' % (max(i for i, c in enumerate(v) if c), fmt(v)))
    print('   = route_components.tsv row (N=7, dim %d): MATCH' % d)
    for nm, p in parts: print('     %-16s %s' % (nm, fmt(vec(p))))
    print('   L_d^C2 (PHI->PHI_C2, G->G2, invcost(s)->3*G2(s)+D(2s+2,s+1); A, M, closed unchanged)  deg %d:  %s'
          % (max(i for i, c in enumerate(LD[d]['c2']) if c), fmt(LD[d]['c2'])))
# ---------------- Q225 ledger projected into b: X = B = bitlen(max|u|) <= b + 1 (all coefficients >= 0, so monotone)
src = open(K).read(); assert src.rstrip().endswith('main()')
ns = {'__name__': 'k225'}; exec(compile(src.rstrip()[:-len('main()')], 'k225.py', 'exec'), ns)
Lin, compose, interface, Ledger, C_ok, psub, padd = ns['Lin'], ns['compose'], ns['interface'], ns['Ledger'], ns['C_ok'], ns['psub'], ns['padd']
def pv(p, n=5): return [p.get(i, 0) for i in range(n)]
print('== Q225-A02 C_d^LR7 re-expressed in b (B := b+1; interface with A entries <= a_d bits, x <= b+1+off_d, u <= b+1; '
      '3 C_ok: lr7ip:330 in compose, + lr7bind6:37, d4cl7:32 with a, D <= b+4, u <= b+1)')
OUT = {}
for model in ('C2', 'V2'):
    led, _ = compose(model)
    base = {}
    for c in Ledger.COLS: base = padd(base, psub(led.p[c], Lin(1, 1)))
    for d in range(1, 6):
        a = H[d][3]; off = int(LS[d]['x_bits_offset_from_b'])
        itf = interface(model, Lin(0, a), Lin(1, off + 1), Lin(1, 1))
        acc = Ledger(model); C_ok(acc, Lin(1, 4), Lin(1, 1)); C_ok(acc, Lin(1, 4), Lin(1, 1))
        cd = padd(padd(base, itf.p['interface']), acc.p['accept'])
        ld = LD[d]['c2' if model == 'C2' else 'v2']
        cm = [max(x, y) for x, y in zip(pv(cd), ld)]
        OUT[model, d] = cm
        print('model %s d=%d' % (model, d))
        print('   C_d^LR7(b)  deg %d:  %s' % (max(i for i, c in enumerate(pv(cd)) if c), fmt(pv(cd))))
        print('   L_d         deg %d:  %s' % (max(i for i, c in enumerate(ld) if c), fmt(ld)))
        print('   coeffmax(L_d, C_d^LR7) per monomial (which side): %s' % ', '.join('b^%d:%s' % (i, 'L' if y > x else 'C' if x > y else '=')
                                                                           for i, (x, y) in enumerate(zip(pv(cd), ld))))
        print('   coeffmax vector: %s' % fmt(cm))
print('== status: L_d vectors TEST (exact reproduction of CP04 rows); C2 re-price mapping IDEA (Opus G4 / A00); Q225 vectors under '
      'revision (G1-G4 GAP) -> coeffmax vectors are TEST arithmetic of a candidate, P7^{acc,LR7} stays OPEN')
