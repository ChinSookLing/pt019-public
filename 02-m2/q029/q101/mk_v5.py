# builds chain6_v5.py from Q095 chain6_v4.py (c9e5ca72...) by exact text replacements; every other line unchanged
import hashlib, sys
src = open('../q095/chain6_v4.py').read()
assert hashlib.sha256(src.encode()).hexdigest() == 'c9e5ca7238a6d958fb5af5ee83879dbb3275eae86c5413cc24f91871539bfdc4'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:60], src.count(old)); src = src.replace(old, new)

HEAD = '''"""PT019-Q101 (Hesper, A03) chain6_v5.py = Q095 chain6_v4.py (c9e5ca72...) re-based on the SIGNED frozen relation basis
(GPT Q054 ZR-D(4) PROOF; Q099-A03 sec 2.3 / path table v0.3 6.6-6.7 exit condition). TEST harness. Changes:
 (1) every relation basis on the main path (chain rank 4/3: ZR readout AND the C3 descent vector b1 = R[0]; sample-signed
     descents; zr_stress rank 4/3) is the frozen zrd4.relation_basis (Q052 zrd4.py 175ab6d4..., L72: m2_first.int_kernel
     saturated kernel, exact LLL delta = 3/4 for rank 4 / exact Lagrange for rank 3), imported read-only from frozen/q052
     with full-SHA checks of zrd4.py, chain6.py, m2_first.py, umn.py, src/*.  The pairwise reduction reduced_relations is
     no longer called on the main path (kept only as a diagnostic comparison). zr_stress rank 2: the rank-1 kernel
     m2_first.int_kernel (unique up to sign; same vector as before).
 (2) on every real ZR failure the frozen inequality zrd4.failure_ok (L83) is recorded next to the Q095 fail_check.
 (3) every chain call (dim L = 1, 2, 3) is recorded (u, start rank, route, a, D) -> env Q101_CHAIN tsv, for the replay
     against the Q099 frozen chain_noscan baseline (72 calls).
 (4) portability: frozen sources, cl7load v3.1 (7272416b..., unchanged) and the three package zips (A49 selector v0.1
     f2a09e12..., C45 evidence 39e22f4e..., F5-INT v1.0 66e2cfc7...) are taken from this directory; the cl7load MANIFEST
     roots/zip paths are re-pointed IN MEMORY to ./ext and ./zips (all SHA pins unchanged; cl7load re-verifies every
     module against its zip member).  F5-INT adapter, A49 endpoint, fail_check, random streams: unchanged.
--- Q095 docstring follows ---
'''
rep('"""PT019-Q095 (Hesper, A03) chain6_v4.py', HEAD + 'PT019-Q095 (Hesper, A03) chain6_v4.py')

rep('''Q049 = os.path.join(HERE, 'q049')                     # Q049 ZIP 49aba8da... unpacked unchanged (SHA256SUMS -c)
sys.path.insert(0, Q049)
import m2_first as M          # pins the frozen sources (witness is NOT used here)
import umn
CL7DIR = '/workspace/work/pt019/q029/g3/q067v3'
CL7PIN = '7272416bc0803fcafe5806f757817b9d84b4513d3858443b2739d9b4261ef4b0'   # cl7load v3.1
assert hashlib.sha256(open(os.path.join(CL7DIR, 'cl7load.py'), 'rb').read()).hexdigest() == CL7PIN, 'cl7load changed'
sys.path.insert(0, CL7DIR)
import cl7load
CL = cl7load.CL7(with_f5=True)''',
'''def _sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
FROZ = os.path.join(HERE, 'frozen', 'q052')            # Q052 zip tree (= Q049 for chain6/m2_first/umn/src), read-only
FPIN = {'zrd4.py': '175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011',
        'chain6.py': '53a9bfe5f5f84002ddd18441003223fac82f84d6566487e05f00cbe675cf5c53',
        'm2_first.py': 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39',
        'umn.py': 'e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0',
        'src/tfn_sr.py': '548ef3334b0fe64b7155723203fa24c74f096ae9375a5e82f10b8471af2997e2',
        'src/b14_rank2_boundary_v12.py': '45e0ceb37e8bb23f59df43090e6e98ce3e8262c9b1392a04da1ab719602f8f53'}
for _f, _h in FPIN.items():
    assert _sha(os.path.join(FROZ, _f)) == _h, ('frozen file changed', _f)
sys.path.insert(0, FROZ)
import m2_first as M          # pins the frozen sources (witness is NOT used here)
import umn
import zrd4 as Z              # Q101: frozen ZR-D(4)/(3) relation basis (L72) and failure inequality (L83)
import chain6 as ZC
for _mod, _f in ((M, 'm2_first.py'), (umn, 'umn.py'), (Z, 'zrd4.py'), (ZC, 'chain6.py')):
    assert os.path.realpath(_mod.__file__) == os.path.realpath(os.path.join(FROZ, _f)) and _sha(_mod.__file__) == FPIN[_f], _f
assert Z.C is ZC and Z.M is M and ZC.M is M and ZC.umn is umn
CL7DIR = os.path.join(HERE, 'cl7')
CL7PIN = '7272416bc0803fcafe5806f757817b9d84b4513d3858443b2739d9b4261ef4b0'   # cl7load v3.1
assert _sha(os.path.join(CL7DIR, 'cl7load.py')) == CL7PIN, 'cl7load changed'
sys.path.insert(0, CL7DIR)
import cl7load
_RP = os.path.realpath
_RELOC = {'a49': (_RP(os.path.join(HERE, 'ext', 'a49')), _RP(os.path.join(HERE, 'zips', 'PT008-TF-R002-A49-T01-selector-v0.1-7a1392b09fb9.zip'))),
          'c45': (_RP(os.path.join(HERE, 'ext', 'c45', 'reader')), _RP(os.path.join(HERE, 'zips', 'PT008-TF-R003a-C45-evidence-8bc9c3173b0f.zip'))),
          'f5int': (_RP(os.path.join(HERE, 'ext', 'f5int', 'PT008-TFN-F5-INT-v1.0', 'F5INT')), _RP(os.path.join(HERE, 'zips', 'PT008-TFN-F5-INT-v1.0.zip')))}
for _k, (_root, _zip) in _RELOC.items():          # in-memory re-pointing only; every SHA pin in MANIFEST is unchanged
    cl7load.MANIFEST[_k]['root'] = _root; cl7load.MANIFEST[_k]['zip'] = _zip
CL = cl7load.CL7(with_f5=True)''')

# relation basis
rep('''def ext_unit(x):''', '''BASIS = dict(r4=0, r3=0, r2=0, pw_same_b1=0, pw_same_basis=0)
CHAINREC = []                 # Q101: (u, r0, route, a, D) per chain call

def relation_basis(x):
    """Q101: the signed frozen basis. r = 4, 3: zrd4.relation_basis (L72; asserts LLL/Lagrange, x^perp, rank r-1).
    r = 2 (zr_stress only): rank-1 saturated kernel m2_first.int_kernel, unique up to sign."""
    r = len(x)
    if r in (3, 4):
        R = [list(b) for b in Z.relation_basis(list(x))]; BASIS['r%d' % r] += 1
        P = reduced_relations(x)                               # diagnostic comparison only (Q095 basis)
        BASIS['pw_same_b1'] += int(P[0] == R[0] or [-c for c in P[0]] == R[0]); BASIS['pw_same_basis'] += int(P == R)
        return R
    if r == 2:
        BASIS['r2'] += 1; return [list(e) for e in M.int_kernel([list(x)], 2)]
    raise ValueError(r)

def ext_unit(x):''')
rep("        th0, rho, L, tau = umn_r(A); Mrel = reduced_relations(x)", "        th0, rho, L, tau = umn_r(A); Mrel = relation_basis(x)")
rep("            Mrel = reduced_relations(x); t, dist = zr_readout(x, th0, rho, Mrel)", "            Mrel = relation_basis(x); t, dist = zr_readout(x, th0, rho, Mrel)")
# frozen failure inequality in fail_check
rep('''               bound_txt=txt, drop=None)''', '''               bound_txt=txt, drop=None)
    zok, zratio = Z.failure_ok(r, rho, b1)                   # Q101: frozen L83
    rec.update(zfail_ok=int(zok), zratio=zratio)''')
# chain recorder
rep('''def chain(u, A, x, log):
    r = len(x)''', '''def chain(u, A, x, log):
    r0 = len(x); res = _chain(u, A, x, log)
    CHAINREC.append((tuple(u), r0, res[2], res[0], res[1]))
    return res

def _chain(u, A, x, log):
    r = len(x)''')
# summaries
rep('''    for f in FCHK:
        if f['s_close']:''', '''    for where in ('chain', 'stress'):
        for r in (4, 3):
            R = [f for f in FCHK if f['where'] == where and f['r'] == r]
            if R:
                print('Q101 FROZEN-BASIS %s %s rank %d: ZR failures %d; zrd4.failure_ok (L83) %d; worst L83 ratio %.4f'
                      % (tag, where, r, len(R), sum(f['zfail_ok'] for f in R), max(f['zratio'] for f in R)))
    print('Q101 BASIS %s: zrd4.relation_basis calls rank4 %d rank3 %d, rank-1 kernel (zr_stress rank 2) %d; '
          'diagnostic vs Q095 pairwise basis: same b1 %d, same basis %d; chain calls %d'
          % (tag, BASIS['r4'], BASIS['r3'], BASIS['r2'], BASIS['pw_same_b1'], BASIS['pw_same_basis'], len(CHAINREC)))
    tsv = os.environ.get('Q101_CHAIN')
    if tsv:
        with open(tsv, 'w') as fh:
            for u_, r0_, how_, a_, D_ in CHAINREC: fh.write('%s\\t%d\\t%s\\t%d\\t%d\\n' % (','.join(map(str, u_)), r0_, how_, a_, D_))
    for f in FCHK:
        if f['s_close']:''')
# fchk tsv extra columns
rep("""        keys = ['where', 'r', 'L', 'h', 'n2', 'rel', 'S', 'Lv', 'bound', 'l2', 'drop', 's_ok', 's_swaps', 's_close', 's_h', 's_bound', 'same_b1', 'same_basis']""",
    """        keys = ['where', 'r', 'L', 'h', 'n2', 'rel', 'S', 'Lv', 'bound', 'l2', 'drop', 's_ok', 's_swaps', 's_close', 's_h', 's_bound', 'same_b1', 'same_basis', 'zfail_ok']""")
open('chain6_v5.py', 'w').write(src)
print(hashlib.sha256(src.encode()).hexdigest())
