"""PT019-Q246 (Hesper, A03) k246.py -- TEST harness, WEB OFF.  Binds the actual input x of m2_first.int_kernel at
chain6_v10.py L424 (inside lll34), checks x primitive, and records the entry widths of the R2 / B5 / B7 sites.
The frozen chain6_v10.py source TEXT is read from REPO (sha 33ab17e7...), compiled under its own path (line numbers kept) and
exec'd in a fresh module namespace whose __file__ points at RUNTREE/chain6_v10.py (byte-identical copy beside the frozen/ cl7/
ext/ zips/ trees it loads).  No file is modified.  Wrappers only observe (call the original, return its result unchanged):
  M.int_kernel  (frozen m2_first, shared by chain6_v10 and zrd4): call site read from the caller frame (file, line);
  chain6_v10.gso, zrd4.gso: width of every integer basis passed in, attributed to the open L424 / zrd4 L74 record.
usage: python3 -I k246.py REPO_C6 REPO_M2F RUNTREE OUTPREFIX MODE ARGS...   MODE in sample | sample-signed | zr | edge
writes OUTPREFIX.out (chain6_v10 stdout, deterministic), OUTPREFIX.tsv (one row per L424 / zrd4-L74 call), OUTPREFIX.sum."""
import sys, os, types, hashlib, io, contextlib
from math import gcd

REPO_C6, REPO_M2F, RUNTREE, OUTP, MODE = sys.argv[1:6]; ARGS = [int(a) for a in sys.argv[6:]]
assert sys.flags.optimize == 0
sha = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
C6SHA = '33ab17e79e666543dcdce9a5928b38540bc546a7b74b5d80d7006d7f38bf7f60'
M2SHA = 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39'
ZSHA = '175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011'
RT_C6 = os.path.join(RUNTREE, 'chain6_v10.py')
assert sha(REPO_C6) == C6SHA and sha(RT_C6) == C6SHA, 'chain6_v10 sha'
assert sha(REPO_M2F) == M2SHA and sha(os.path.join(RUNTREE, 'frozen', 'q052', 'm2_first.py')) == M2SHA, 'm2_first sha'

src = open(REPO_C6, 'rb').read()
code = compile(src, os.path.realpath(REPO_C6), 'exec')
C = types.ModuleType('chain6_v10'); C.__file__ = os.path.realpath(RT_C6)
_buf = io.StringIO()
with contextlib.redirect_stderr(io.StringIO()):
    exec(code, C.__dict__)                       # frozen text, clean namespace; its own import-time SHA pins run here
M, Z = C.M, C.Z
assert sha(M.__file__) == M2SHA and sha(Z.__file__) == ZSHA
C6F = code.co_filename; ZF = Z.lll.__code__.co_filename
assert C.lll34.__code__.co_filename == C6F
LLL34_CODE = C.lll34.__code__; FC_CODE = C.fail_check.__code__; CH_CODE = C._chain.__code__
ZRB_CODE = Z.relation_basis.__code__; ZLLL_CODE = Z.lll.__code__; ZLAG = Z.lagrange

bl = lambda v: abs(v).bit_length()
def W(B): return max(bl(c) for b in B for c in b)
def det(Mx):
    k = len(Mx)
    if k == 1: return Mx[0][0]
    return sum((-1) ** j * Mx[0][j] * det([r[:j] + r[j + 1:] for r in Mx[1:]]) for j in range(k))
def cross(B):                                   # generalized cross product: c_i = (-1)^i det(B without column i)
    m = len(B[0]); return [(-1) ** i * det([r[:i] + r[i + 1:] for r in B]) for i in range(m)]
def lg_ceil(base_pow, exp):                     # smallest L >= 0 with 2^L >= base^exp (exact integers)
    t = base_pow ** exp; L = 0
    while (1 << L) < t: L += 1
    return L
def ek(k, m, s): return 2 * k * s + lg_ceil(m, k)                  # Q230 env_k = 2ks + ceil(k log2 m)
def mb(k, s):                                                      # IDEA minor bound: |x_i| < (k 4^s)^(k/2) -> ks + ceil((k/2)log2 k)
    c = 0
    while 4 ** c < k ** k: c += 1
    return k * s + c
SITE_S = {3: 12, 2: 13}                          # Q237/Q242 priced site s (k=3: s=12 -> s_x 39; k=2: s=13 -> s_x 28)

REC = []; CUR = [None]
_ik = M.int_kernel
def int_kernel_w(rows, m):
    f = sys._getframe(1); out = _ik(rows, m)
    site = None
    if f.f_code is LLL34_CODE and f.f_lineno == 424:
        g = f.f_back
        if g.f_code.co_name == 'lll34_w' and g.f_code.co_filename == __file__: g = g.f_back   # skip this harness's own observer
        if g.f_code is FC_CODE and g.f_lineno == 456: site = 'B5-' + g.f_locals['where']; Mrel = g.f_locals['Mrel']
        elif g.f_code is CH_CODE and g.f_lineno == 541: site = 'B7'; Mrel = g.f_locals['Mrel']
        else: site = 'L424-other@%s:%d' % (g.f_code.co_name, g.f_lineno); Mrel = None
    elif f.f_code is ZRB_CODE and f.f_lineno == 74:
        site = 'R2'; Mrel = None
    if site is not None:
        x = list(rows[0]); assert len(rows) == 1
        r = len(x); k = r - 1; g0 = 0
        for z in x: g0 = gcd(g0, z)
        E = [list(e) for e in out]; cE = cross(E); sE = W(E)
        rec = dict(site=site, r=r, x=x, sx=max(bl(z) for z in x), g=g0, n2=sum(z * z for z in x), sE=sE,
                   crossE=int(cE == x or [-z for z in cE] == x), sR=None, crossR=None, sdur=sE, sout=None)
        if Mrel is not None:
            R = [list(b) for b in Mrel]; cR = cross(R); rec['sR'] = W(R); rec['crossR'] = int(cR == x or [-z for z in cR] == x)
        REC.append(rec); CUR[0] = rec
    return out
M.int_kernel = int_kernel_w
assert Z.M is M and C.M is M

_cg = C.gso
def c_gso_w(Bs):
    f = sys._getframe(1)
    if f.f_code is LLL34_CODE and CUR[0] is not None and CUR[0]['site'] != 'R2':
        CUR[0]['sdur'] = max(CUR[0]['sdur'], W(Bs))
    return _cg(Bs)
C.gso = c_gso_w
_zg = Z.gso
def z_gso_w(B):
    if CUR[0] is not None and CUR[0]['site'] == 'R2': CUR[0]['sdur'] = max(CUR[0]['sdur'], W(B))
    return _zg(B)
Z.gso = z_gso_w
def z_lag_w(b1, b2):
    out = ZLAG(b1, b2)
    if CUR[0] is not None and CUR[0]['site'] == 'R2': CUR[0]['sdur'] = max(CUR[0]['sdur'], W([b1, b2]))
    return out
Z.lagrange = z_lag_w
_l34 = C.lll34
def lll34_w(x):
    Bs, sw = _l34(x); CUR[0]['sout'] = W(Bs); return Bs, sw
C.lll34 = lll34_w
_zrb = Z.relation_basis
def zrb_w(x):
    R = _zrb(x); rec = CUR[0]; assert rec['site'] == 'R2' and rec['x'] == list(x); rec['sout'] = W(R)
    rec['sR'] = W(R); cR = cross([list(b) for b in R]); rec['crossR'] = int(cR == list(x) or [-z for z in cR] == list(x))
    return R
Z.relation_basis = zrb_w

out = open(OUTP + '.out', 'w')
with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
    if MODE == 'sample-signed': C.USE_ZR = False; C.sample(*ARGS)
    elif MODE == 'sample': C.sample(*ARGS)
    elif MODE == 'zr': C.zr_stress(*ARGS)
    elif MODE == 'edge': C.edge(*ARGS)
    else: raise ValueError(MODE)
out.close()

keys = ['site', 'r', 'sx', 'g', 'n2bits', 'sE', 'sR', 'sdur', 'sout', 'crossE', 'crossR', 'ekE', 'halfE', 'mbE', 'mbR', 'halfSite', 'x']
with open(OUTP + '.tsv', 'w') as fh:
    fh.write('\t'.join(keys) + '\n')
    for t in REC:
        k = t['r'] - 1; m = t['r']
        e = ek(k, m, t['sE']); row = dict(t, n2bits=bl(t['n2']), ekE=e, halfE=(e + 1) // 2, mbE=mb(k, t['sE']),
                                          mbR=(mb(k, t['sR']) if t['sR'] is not None else ''),
                                          halfSite=((ek(k, m, SITE_S[k]) + 1) // 2 if k in SITE_S else ''))
        row['x'] = ','.join(map(str, t['x']))
        fh.write('\t'.join('' if row[q] is None else str(row[q]) for q in keys) + '\n')
with open(OUTP + '.sum', 'w') as fh:
    fh.write('mode %s %s: int_kernel records %d (L424 %d, zrd4 L74 %d)\n' % (MODE, ' '.join(map(str, ARGS)), len(REC),
             sum(1 for t in REC if t['site'] != 'R2'), sum(1 for t in REC if t['site'] == 'R2')))
