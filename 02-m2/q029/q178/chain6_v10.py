"""PT019-Q178 (Hesper, A03) chain6_v10.py = Q170 chain6_v9.py (38cfa06a...) with one change (D1): the diagnostic
reduced_relations comparison runs only under env PT019_DIAG_PW=1 (default off); result path unchanged.
--- Q170 docstring follows ---
PT019-Q170 (Opus, A02) chain6_v9.py = Q161 chain6_v8.py (c54ee376...) with the v9 batch approved in PT019-Q169-A00 sec 2.
TEST harness. Changes (no other logic changed; every change is listed in PT019-Q170-A02 sec 1 with its reason):
 (V1) umn_r: the in-plane line order uses the exact rational key (0, 0) if s*b == 0 else (1, -(s*a)/(s*b)) (angle order on
      [0, pi)) instead of math.atan2 on floats (Q165-A02 sec 3.6 FP-ORDER: float ties/misorder can make m parallel to a row).
 (V2) overflow-safe log formatting on the chain path: _fi (int -> text, never exceeds sys.get_int_max_str_digits()), _ff
      ('%.3g' of a rational, never OverflowError), _fl (float of a rational, +-inf beyond 2^1023).  Sites: ZR-fire log,
      zr_fail_ratio, ZR-fail log, rank-2 log.  Below the limits the text is byte-identical to v8 ('%d', '%.3g' % float(q)).
 (V3) __debug__ guard at import and at handle(): with assertions disabled (python -O, PYTHONOPTIMIZE, compile optimize >= 1)
      the module refuses to run (RuntimeError) instead of silently skipping the asserts the totality argument relies on.
The frozen umn.construct rank-2 float site (frozen umn.py L14) is NOT touched here (P5, Q169-A00 sec 2).
--- Q161 docstring follows ---
PT019-Q161 (Hesper, A03) chain6_v8.py = Q137 chain6_v7.py (2a784d77...) with the frozen L146 guard enforced in the
local C3 segment (GPT Q159-A00 sec 2 row 6.7; Q128-A00). TEST harness. Single change, in _chain only: before every local
C3 descent, `ok146, _ = Z.failure_ok(r, rho, b1); assert ok146` -- the frozen zrd4.chain_noscan L146 guard, calling the
frozen zrd4.failure_ok (L83) itself. Guard counts per rank -> stderr at exit (stdout unchanged). Everything else unchanged.
--- Q137 docstring follows ---
PT019-Q137 (Hesper, A03) chain6_v7.py = Q109 chain6_v6.py (522794c9...) with the CL6 R12 four-deletion loop replaced by
the fixed single deletion in canonical order (GPT Q116-A00 sec 2; Q134-A00 sec (d)/(e)1; path table v1.0 row 6.2). TEST harness.
Single change, in handle() dim L = 4 only: Bl = M.basis_rows(lv) (canonical order = frozen m2_first sort key (max|h|, h),
greedy independent), keep Bl[:R12DROP] with R12DROP = 3, i.e. delete the last row Bl[3]; one int_kernel / solve / certify2
on the rank-2 auxiliary family (was: four deletions, route of the last reported). The `drop` loop is gone; no other loop
around R12. Each R12 call is recorded to env Q137_R12TSV. Everything else (ZR, C3, F5-INT, A49 rebind, random streams,
other output lines) is unchanged.
--- Q109 docstring follows ---
PT019-Q109 (Hesper, A03) chain6_v6.py = Q101 chain6_v5.py (dbc1e002...) with the A49-T01 call rebound to poly45 v2
(GPT Q090-A00 sec 3, Q106-A00 sec 3, Q108-A00: I4 engineering rebind). TEST harness. Single change:
 the A49-T01 package loaded by cl7load v3.1 (7272416b..., file unchanged) is PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip
 (a67b381d...): selector.py 43310791..., lattice.py da729a71..., finite.json ac9e2b95... byte-identical to the frozen v0.1
 zip f2a09e12...; poly45.py = Q093 a49v2 a9ce1a4c... (iterative egcd). MANIFEST['a49'] zip_sha and the poly45 pin are
 re-set in memory only; cl7load still verifies full SHA + zip member + AST gate + capability proxies before any byte runs.
 After load: asserts selector.rule is poly45.rule and the loaded poly45 file is a9ce1a4c... (line to stderr only, so stdout
 stays comparable byte for byte with chain6_v5).  Everything else (ZR basis, F5-INT adapter, A49 endpoint wrapper
 certify2 -> CL.a49_select, random streams, outputs) is unchanged.
--- Q101 docstring follows ---
PT019-Q101 (Hesper, A03) chain6_v5.py = Q095 chain6_v4.py (c9e5ca72...) re-based on the SIGNED frozen relation basis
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
PT019-Q095 (Hesper, A03) chain6_v4.py = Q092 chain6_v3.py (d22cbc00...) with two changes (Q094-A00 sec 2, sec 3):
 (1) explicit F5-INT adapter f5_adapt: abs -> dedupe -> the frozen implementation's canonical order (sorted ascending, as
     f5int.F5int L83 builds A); before the call assert the theorem domain (all entries int and nonzero, 1 <= #distinct
     |v| <= 4); the adapted tuple (not the five rows) is what CL.f5_centre receives; the output time is still re-checked
     on the ORIGINAL five rows (5*min >= d on |v|) and the open-box assertion is unchanged.
 (2) k_C2, k_star, k_C2_rec and the old C1-hit guard (h1 > k -> SystemExit) are removed from the main path. On every
     input that actually runs ZR and fails, fail_check records (a) relation validity of the basis used, (b) whether that
     basis meets the signed reduced-basis conditions (rank 4: LLL (S)+(Lv) delta=3/4, Q052 sec 1; rank 3: Lagrange),
     (c) the rank-drop conditions after C3, (d) the exact bound rank 4 |b1|_inf < 130L, rank 3 |b1|_inf <= 30L (plus the
     l2 forms 4 rho^2 |b1|_2^2 <= 75, rho^2 |b1|_2^2 <= 1). A bound failure stops that input (ZRBOUND, no fallback).
     Diagnostic only (TEST): a sandbox re-implementation of the Q052 sec 2 reduction (NOT the frozen zrd4.py, Q052 ZIP
     missing) re-runs ZR; samples where it closes are listed separately. The current basis is the pairwise-reduced one.
--- Q092 docstring follows ---
PT019-Q092 (Hesper, A03) chain6_v3.py = Q089 chain6_v2.py (743007ec...) with the F5-centre stand-in replaced:
every f5_time call (certify2 rank 2, umn_r each rank >= 3 layer, zr_stress rank 2) now calls the frozen F5-INT centre
(PT008-TFN-F5-INT-v1.0, zip 66e2cfc7..., f5int.py 8ac56bce...; Q065-A00 item 1) through cl7load v3.1
CL7(with_f5=True).f5_centre, instead of umn.lrc_time (unbounded D = 2, 3, ... scan with c = 1..D-1). Before each call the
F5-INT domain of the signed statement is checked (nonzero integers, 1 <= #distinct |v| <= 4); an out-of-domain call is
recorded and NOT sent (no fallback). k_C2 calls are recorded with the IDEA bound k* (Q092 sec 4). TEST harness.
--- Q089 docstring follows ---
PT019-Q089 (Hesper, A03) chain6_v2.py = Q049 chain6.py (53a9bfe5...) with ONE entry changed (Q049 sec 4 regression,
Q088-A00): certify2 rank-2 sub-threshold branch (|x|_1 <= 15L) calls the frozen A49-T01 selector.select (43310791...),
loaded through cl7load v3.1 (7272416b...), instead of the stand-in m2_first.witness (pair denominators + D=2..10^6-1 scan).
Every output additionally passes the closed integer check 6*min(r, D-r) >= D, r = a*v mod D (CHECK6). TEST harness.
--- original Q049 docstring follows ---
PT019-Q049 (Opus, A02): N = 6 frozen residual R_6 = E_6 and not (d) on all 10 pairs -- composite chain, TEST harness.
Frozen: tfn_sr.py v1.1 (548ef333...), b14_rank2_boundary_v12.py (45e0ceb3...) via m2_first.py (sha checked at import).
n = 5 speeds, H = k_sharp(6) = 4, L1 bounds |h_5| <= 15, |h|_inf <= 19.

 dim L = 0     E0(6): from E_6 on a max-speed pair (i,5) build y in S_i from the folded relation -> nonzero lift   (check e0)
 dim L = 1, 2  G(6)-r dispatch -> rank r = 5 - dim L in {4, 3} saturated kernel, u = A x
               CL6: UMN-r centre theta0 = t w (t: closed 1/5 time for the <= 4 distinct |l.w|; exhaustive search stands in
               for F5), cube rho' = 1/(30 L); C2 order k certified in exact integers; ZR readout attempt (IDEA, sec 7);
               else C3 descent along a short relation (pairwise-reduced kernel basis of x), rank r-1; repeat to rank 2
 dim L = 3     G(6) (Q009) dispatch -> rank 2
 dim L = 4     K1(6): ||g||_2 <= 634^2 checked; R12(6): drop one of 4 independent lifts -> rank-2 auxiliary key (in K_th(6))
 rank 2        UMN centre (F5 stand-in), rho = 1/(30 L); LR2-SQ if |x|_1 > 15 L, else table witness via
               [Q089: A49-T01 selector.select via cl7load v3.1; the Q049 stand-in m2_first.witness is no longer called]
Integer acceptance 6*min(a u mod D, D - a u mod D) >= D at the end of every path.
usage: chain6.py sample SEED PER_DIM | chain6.py sample-signed SEED PER_DIM (ZR off: signed C1-C3 path only) | chain6.py e0 SEED COUNT | chain6.py edge SEED FAMILIES"""
import sys, os, random, itertools, math, hashlib
from fractions import Fraction as F
from math import gcd, floor, comb
if not __debug__:   # Q170 (V3): the totality argument (Q165/Q169) relies on every assert executing; refuse under -O
    raise RuntimeError('chain6_v9: assertions are disabled (python -O / PYTHONOPTIMIZE); refusing to run')
HERE = os.path.dirname(os.path.abspath(__file__))
def _sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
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
_RELOC = {'a49': (_RP(os.path.join(HERE, 'ext', 'a49v2')), _RP(os.path.join(HERE, 'zips', 'PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip'))),
          'c45': (_RP(os.path.join(HERE, 'ext', 'c45', 'reader')), _RP(os.path.join(HERE, 'zips', 'PT008-TF-R003a-C45-evidence-8bc9c3173b0f.zip'))),
          'f5int': (_RP(os.path.join(HERE, 'ext', 'f5int', 'PT008-TFN-F5-INT-v1.0', 'F5INT')), _RP(os.path.join(HERE, 'zips', 'PT008-TFN-F5-INT-v1.0.zip')))}
for _k, (_root, _zip) in _RELOC.items():          # in-memory re-pointing only; every SHA pin in MANIFEST is unchanged
    cl7load.MANIFEST[_k]['root'] = _root; cl7load.MANIFEST[_k]['zip'] = _zip
A49V1_POLY45 = '22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0'   # Q109: frozen recursive egcd (Q090 COUNTEREXAMPLE)
A49V2_POLY45 = 'a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e'   # Q109: poly45 v2 (Q093 a49v2, Q108-A00)
A49V2_ZIP = 'a67b381d087f3cf3ea6fbede520390f6fdd0c45fff6e956de06cd4507ab7bff6'
assert cl7load.MANIFEST['a49']['modules']['poly45'] == A49V1_POLY45
cl7load.MANIFEST['a49']['zip_sha'] = A49V2_ZIP
cl7load.MANIFEST['a49']['modules'] = dict(cl7load.MANIFEST['a49']['modules'], poly45=A49V2_POLY45)
CL = cl7load.CL7(with_f5=True)
_P45 = CL.p['a49'].mods['poly45']
assert CL.p['a49'].mods['selector'].__dict__['rule'] is _P45.rule and CL.a49 is CL.p['a49'].mods['selector']
assert _sha(_P45.__file__) == A49V2_POLY45 and CL.p['a49'].src['poly45'].count(b'egcd(') == 2   # def + call in rule only
sys.stderr.write('Q109 A49 BIND poly45 v2 %s from %s (zip %s)\n' % (A49V2_POLY45, _P45.__file__, A49V2_ZIP))   # Q092: + F5-INT; CL7 loader rule: full SHA + zip-member check + AST gate + capability proxies, identity re-check
A49TAB = []                   # (u, a, D, branch) for every sub-threshold call
A49FAIL = []                  # (u, repr(exception))
CHK = dict(ok=0, bad=0)
F5TAB = []                    # Q092: (site, v, branch, d, a, strict) for every F5-INT centre call
F5OOD = []                    # Q092: (site, v, reason) calls outside the F5-INT signed domain (not sent)
F5FAIL = []                   # Q092: (site, v, repr(exception))
FCHK = []                     # Q095: one dict per ZR run that failed (chain and zr_stress)
NOZR = []                     # Q095: descents taken with ZR switched off (sample-signed): NOT ZR failures
ADAPT = dict(calls=0, deduped=0, signflip=0, idem=0)
CHK5 = dict(ok=0, bad=0)

class F5Fail(Exception):
    pass

class ZRBound(Exception):
    pass

def check6(u, a, D):
    """closed integer acceptance, written out independently: 0<a<D and 6*min(r, D-r) >= D, r = a*v mod D"""
    good = 0 < a < D and all(6 * min(a * v % D, D - a * v % D) >= D for v in u)
    CHK['ok' if good else 'bad'] += 1
    return good

class A49Fail(Exception):
    pass

N, n, H = 6, 5, 4
HN, HI = H * (n - 1) - 1, n * H - 1          # 15, 19
K1BOUND = 3 * H * H + HI * HI + HN * HN     # 634: max squared norm of a lift
USE_ZR = True
STATS = dict(zr_try=0, zr_fire=0, zr_fail=0, zr_fail_ratio=[], c1_hit=0, descents=0)
R12DROP = 3                   # Q137: canonical-order fixed single deletion for CL6 dim L = 4 (delete last basis_rows row)
R12REC = []                   # Q137: one record per R12 call
L146CHK = {4: 0, 3: 0}        # Q161: frozen zrd4 L146 failure_ok guard, passes per rank (a failure raises)
import atexit
atexit.register(lambda: sys.stderr.write('Q161 L146 GUARD failure_ok asserted before local C3: rank4 %d rank3 %d passes (a violation raises)\n'
                                         % (L146CHK[4], L146CHK[3])))

def nrm(x):
    x = x - floor(x); return min(x, 1 - x)

def dot(a, b): return sum(p * q for p, q in zip(a, b))

def _fi(v):
    """Q170 (V2): '%d' % v, except when the decimal text would exceed the interpreter's int->str digit limit
    (sys.get_int_max_str_digits(), 0 = unlimited): then a bit-length tag.  bit_length <= 3(lim-1) => |v| < 8^(lim-1) < 10^(lim-1)."""
    lim = sys.get_int_max_str_digits() if hasattr(sys, 'get_int_max_str_digits') else 0
    if lim == 0 or abs(v).bit_length() <= 3 * (lim - 1): return '%d' % v
    return '<int %s%d bits>' % ('-' if v < 0 else '', abs(v).bit_length())

def _ff(q, spec='%.3g'):
    """Q170 (V2): spec % float(q) for a rational q, except when |q| may reach 2^1023 (float(q) could raise OverflowError):
    then an exponent tag.  e = bitlen(num) - bitlen(den) <= 1022 => |q| < 2^(e+1) <= 2^1023."""
    q = F(q); e = abs(q.numerator).bit_length() - q.denominator.bit_length()
    if e <= 1022: return spec % float(q)
    return '<%s2^%d..2^%d>' % ('-' if q < 0 else '', e - 1, e + 1)

def _fl(q):
    """Q170 (V2): float(q), or +-inf when |q| may reach 2^1023 (same test as _ff); never raises."""
    q = F(q); e = abs(q.numerator).bit_length() - q.denominator.bit_length()
    if e <= 1022: return float(q)
    return math.inf if q.numerator > 0 else -math.inf

def solve(A, u):
    r = len(A[0]); Mx = [[F(A[i][j]) for j in range(r)] + [F(u[i])] for i in range(len(A))]
    piv = []; row = 0
    for c in range(r):
        p = next((i for i in range(row, len(Mx)) if Mx[i][c] != 0), None)
        if p is None: continue
        Mx[row], Mx[p] = Mx[p], Mx[row]
        for i in range(len(Mx)):
            if i != row and Mx[i][c] != 0:
                f = Mx[i][c] / Mx[row][c]; Mx[i] = [a - f * b for a, b in zip(Mx[i], Mx[row])]
        piv.append(c); row += 1
    assert len(piv) == r
    x = [Mx[k][r] / Mx[k][c] for k, c in enumerate(piv)]
    assert all(v.denominator == 1 for v in x); x = [int(v) for v in x]
    assert [dot(A[i], x) for i in range(len(A))] == list(u)
    return x

# ---------------- E0(6) ----------------
def folded_relation(u, i):
    """pair (i, 5): folded deduplicated rows over l != 5 (tfn_sr.fold), a nonzero c in [-4,4]^rows with c.rows = 0 mod d"""
    d, rows = M.SR.fold(u, i, n - 1)
    for c in itertools.product(range(-H, H + 1), repeat=len(rows)):
        if any(c) and dot(c, rows) % d == 0: return d, rows, c
    return d, rows, None

def e0_lift(u, i):
    d, rows, c = folded_relation(u, i)
    assert c is not None                       # E_6 holds on this pair
    y = [0] * (n - 1); used = set()
    for l in range(n - 1):
        x = u[l] % d; f = min(x, d - x); t = rows.index(f)
        if t in used: continue
        used.add(t); y[l] = c[t] if x == f else -c[t]
    assert any(y) and dot(y, u[:-1]) % d == 0 and max(map(abs, y)) <= H
    S = dot(y, u[:-1]); q = S // d; h = list(y) + [-q]; h[i] -= q
    assert dot(h, u) == 0 and any(h) and abs(h[-1]) <= HN and max(map(abs, h)) <= HI
    return tuple(h)

# ---------------- rank-2 endpoint ----------------
def f5_time(v, site):
    """Q092: closed 1/5 time from the frozen F5-INT centre (cl7load v3.1 CL7.f5_centre). Signed domain (F5(int), PT008
    F5-INT card sec 2): nonzero integers c_1..c_r, 1 <= r <= 4, after abs + dedupe (step 1 of the proof). Checked here."""
    v = list(v)
    try:
        cv = f5_adapt(v)                                  # Q095: explicit adapter; domain asserted before the call
    except AssertionError as e:
        F5OOD.append((site, tuple(v), str(e))); raise F5Fail('F5-INT out of domain at %s: v=%s (%s)' % (site, v, e))
    try:
        br, d, a, strict, qs = CL.f5_centre(list(cv))     # wrapper: 5*min>=d on the adapted values (cl7load _cert)
    except Exception as e:
        F5FAIL.append((site, tuple(v), repr(e))); raise F5Fail('F5-INT failed/raised at %s on v=%s: %r' % (site, v, e))
    good = 0 < a < d and all(5 * min(a * abs(x) % d, d - a * abs(x) % d) >= d for x in v)
    CHK5['ok' if good else 'bad'] += 1
    F5TAB.append((site, tuple(v), br, d, a, strict, cv))
    return F(a, d)

def f5_adapt(v):
    """Q095 (Q094-A00 sec 2): the mathematical input of F5(int) is the set of <= 4 distinct nonzero |v|. Abs, dedupe,
    canonical order of the frozen implementation (sorted ascending: f5int.F5int L83 'A = sorted(set(abs(x) for x in c))').
    Domain asserted here, before any call: every entry int, none zero, 1 <= #distinct <= 4."""
    assert all(type(x) is int for x in v), 'non-int entry'
    assert all(x != 0 for x in v), 'zero entry'
    cv = tuple(sorted(set(abs(x) for x in v)))
    assert 1 <= len(cv) <= 4, '#distinct |v| = %d' % len(cv)
    assert all(c > 0 for c in cv) and list(cv) == sorted(set(abs(x) for x in cv))   # idempotent under F5int's own step 1
    ADAPT['calls'] += 1; ADAPT['deduped'] += (len(cv) < len(v)); ADAPT['signflip'] += any(x < 0 for x in v)
    ADAPT['idem'] += 1
    return cv

def certify2(u, A, x):
    A = [tuple(r) for r in A]
    w, v = umn.construct(A); assert len(set(map(abs, v))) <= 4
    t = f5_time(v, 'certify2'); th = (t * w[0], t * w[1])
    L = max(abs(a) + abs(b) for a, b in A); rho = F(1, 30 * L)
    assert all(rho * (abs(a) + abs(b)) <= nrm(a * th[0] + b * th[1]) - F(1, 6) for a, b in A)
    if abs(x[0]) + abs(x[1]) > 15 * L:
        tt = M.lr2sq_time(th, rho, x[0], x[1]); a_, D_ = tt.numerator, tt.denominator; how = 'LR2-SQ'
    else:
        try:
            r = CL.a49_select(tuple(u))                    # wrapper: return type pinned + 6*min>=D on |u|
        except Exception as e:
            A49FAIL.append((tuple(u), repr(e))); raise A49Fail('A49 select failed/raised on u=%s: %r' % (u, e))
        a_, D_ = r.time.numerator, r.time.denominator; how = 'table'
        A49TAB.append((tuple(u), a_, D_, r.branch))
    assert M.ok_closed(u, a_, D_) and check6(u, a_, D_)
    return how, a_, D_, L

# ---------------- UMN-r centre (rank r >= 3) ----------------
def umn_r(A):
    r = len(A[0]); rk = M.rank_exact
    i, j = next((i, j) for i, j in itertools.combinations(range(n), 2) if rk([A[i], A[j]]) == 2)
    inP = [k for k in range(n) if rk([A[i], A[j], A[k]]) == 2]
    def coords(l):
        for c1, c2 in itertools.combinations(range(r), 2):
            D = A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1]
            if D: return (F(l[c1] * A[j][c2] - l[c2] * A[j][c1], D), F(A[i][c1] * l[c2] - A[i][c2] * l[c1], D))
    reps = []
    for k in inP:
        a, b = coords(A[k]); s = 1 if (b > 0 or (b == 0 and a > 0)) else -1
        key = (0, F(0)) if s * b == 0 else (1, -(s * a) / (s * b))   # Q170 (V1): exact order on [0, pi); was math.atan2 on floats
        reps.append((key, k, s, (s * a, s * b)))
    reps.sort(); lines = []
    for ang, k, s, ab in reps:
        if not lines or lines[-1][3][0] * ab[1] - lines[-1][3][1] * ab[0] != 0: lines.append((ang, k, s, ab))
    (_, k1, s1, _), (_, k2, s2, _) = lines[0], lines[1]
    m = [s1 * A[k1][c] + s2 * A[k2][c] for c in range(r)]
    assert all(rk([m, A[k]]) == 2 for k in range(n))
    E = M.int_kernel([m], r)
    # deterministic w = sum_q tau^q e_q: each l_k.w is a nonzero polynomial in tau of degree <= r-2 -> <= 5(r-2) bad tau
    for tau in range(0, 5 * (r - 2) + 1):
        w = [sum(tau ** q * E[q][c] for q in range(len(E))) for c in range(r)]
        if all(dot(A[k], w) != 0 for k in range(n)): break
    else: raise AssertionError('polynomial choice failed')
    v = [dot(A[k], w) for k in range(n)]; assert abs(v[k1]) == abs(v[k2]) and len(set(map(abs, v))) <= 4
    t = f5_time(v, 'umn_r%d' % r); th = [t * c for c in w]
    L = max(sum(map(abs, A[k])) for k in range(n)); rho = F(1, 30 * L)
    assert all(rho * sum(map(abs, A[k])) <= nrm(dot(A[k], th)) - F(1, 6) for k in range(n))
    return th, rho, L, tau

def reduced_relations(x):
    E = [list(e) for e in M.int_kernel([list(x)], len(x))]
    n2 = lambda v: sum(c * c for c in v); changed = True
    while changed:
        changed = False
        for i in range(len(E)):
            for j in range(len(E)):
                if i == j: continue
                qq = round(F(dot(E[i], E[j]), n2(E[j])))
                if qq:
                    c = [p - qq * s for p, s in zip(E[i], E[j])]
                    if n2(c) < n2(E[i]): E[i] = c; changed = True
    for m in E: assert any(m) and dot(m, x) == 0
    return sorted(E, key=lambda v: (sum(map(abs, v)), v))

BASIS = dict(r4=0, r3=0, r2=0, pw_same_b1=0, pw_same_basis=0)
CHAINREC = []                 # Q101: (u, r0, route, a, D) per chain call

def relation_basis(x):
    """Q101: the signed frozen basis. r = 4, 3: zrd4.relation_basis (L72; asserts LLL/Lagrange, x^perp, rank r-1).
    r = 2 (zr_stress only): rank-1 saturated kernel m2_first.int_kernel, unique up to sign."""
    r = len(x)
    if r in (3, 4):
        R = [list(b) for b in Z.relation_basis(list(x))]; BASIS['r%d' % r] += 1
        if os.environ.get('PT019_DIAG_PW') == '1':              # Q178 (D1): diagnostic only, off the priced path by default
            P = reduced_relations(x)                           # diagnostic comparison only (Q095 basis)
            BASIS['pw_same_b1'] += int(P[0] == R[0] or [-c for c in P[0]] == R[0]); BASIS['pw_same_basis'] += int(P == R)
        return R
    if r == 2:
        BASIS['r2'] += 1; return [list(e) for e in M.int_kernel([list(x)], 2)]
    raise ValueError(r)

def ext_unit(x):
    """integer y with y.x = 1 (x primitive), by iterated extended Euclid"""
    y = [0] * len(x); g = 0; coef = []
    for i, xi in enumerate(x):
        if g == 0: g = abs(xi); y = [0] * len(x); y[i] = 1 if xi >= 0 else -1; continue
        a, b = g, xi; s0, s1, t0, t1 = 1, 0, 0, 1
        while b: qq = a // b; a, b = b, a - qq * b; s0, s1 = s1, s0 - qq * s1; t0, t1 = t1, t0 - qq * t1
        if a < 0: a, s0, t0 = -a, -s0, -t0
        y = [s0 * c for c in y]; y[i] += t0; g = a
    assert g == 1 and dot(y, x) == 1
    return y

def zr_readout(x, th0, rho, Mrel):
    """IDEA (sec 7): theta in R x + Z^r  <=>  Mrel.theta in Z^(r-1).  Try the <= 2^(r-1) integer vectors k around Mrel.theta0
    (floor/ceil per coordinate); on each coset line theta_k + s x minimise |theta - theta0|_inf exactly over s (1-D, convex,
    piecewise linear); accept if < rho.  Then t = y.theta mod 1 with y.x = 1.  No denominator search."""
    r = len(x); target = [dot(m, th0) for m in Mrel]
    J = next(J for J in itertools.combinations(range(r), r - 1) if M.rank_exact([[m[c] for c in J] for m in Mrel]) == r - 1)
    best = None
    for k in itertools.product(*[(floor(z), floor(z) + 1) for z in target]):
        # particular solution theta_k with support J
        aug = [[F(m[c]) for c in J] + [F(kk)] for m, kk in zip(Mrel, k)]
        for c in range(r - 1):
            p = next(i for i in range(c, r - 1) if aug[i][c] != 0); aug[c], aug[p] = aug[p], aug[c]
            for i in range(r - 1):
                if i != c and aug[i][c] != 0:
                    f = aug[i][c] / aug[c][c]; aug[i] = [a - f * b for a, b in zip(aug[i], aug[c])]
        thk = [F(0)] * r
        for c, col in enumerate(J): thk[col] = aug[c][r - 1] / aug[c][c]
        a0 = [thk[c] - th0[c] for c in range(r)]
        cand = {F(0)}
        for i, j in itertools.combinations(range(r), 2):
            for sg in (1, -1):
                den = x[i] - sg * x[j]
                if den: cand.add(F(sg * a0[j] - a0[i], den))
        for i in range(r):
            if x[i]: cand.add(F(-a0[i], x[i]))
        for s in cand:
            dlt = max(abs(a0[c] + s * x[c]) for c in range(r))
            if best is None or dlt < best[0]: best = (dlt, [thk[c] + s * x[c] for c in range(r)])
    if best[0] < rho:
        th = best[1]; y = ext_unit(x); t = dot(y, th); t -= floor(t)
        assert all((t * x[c] - th[c]).denominator == 1 for c in range(r))
        return t, best[0]
    return None, best[0]

# ---------------- Q095: ZR failure check (Q054-A00 sec 1-2; Q052 sec 1, 2, 4) ----------------
def gso(Bs):
    """exact Gram-Schmidt: mu[q][j], D2[q] = |b_q*|^2"""
    bs = []; mu = [[F(0)] * len(Bs) for _ in Bs]; D2 = []
    for q, b in enumerate(Bs):
        v = [F(c) for c in b]
        for j in range(q):
            mu[q][j] = F(dot(b, bs[j])) / D2[j] if D2[j] else F(0); v = [p - mu[q][j] * s_ for p, s_ in zip(v, bs[j])]
        bs.append(v); D2.append(sum(c * c for c in v))
    return mu, D2

def signed_conditions(Bs):
    """rank 4 (3 vectors): (S) |mu_qj| <= 1/2 and (Lv) D_k^2 >= (3/4 - mu_{k,k-1}^2) D_{k-1}^2 (Q052 sec 1).
    rank 3 (2 vectors): Lagrange-reduced: |mu_21| <= 1/2 and |b1|_2 <= |b2|_2."""
    mu, D2 = gso(Bs); m = len(Bs)
    S = all(abs(mu[q][j]) <= F(1, 2) for q in range(m) for j in range(q))
    if m == 3:
        Lv = all(D2[k] >= (F(3, 4) - mu[k][k - 1] ** 2) * D2[k - 1] for k in range(1, m)); return S, Lv
    n2 = lambda b: sum(c * c for c in b)
    return S, n2(Bs[0]) <= n2(Bs[1])

def lll34(x):
    """TEST re-implementation of the Q052 sec 2 reduction text (int_kernel saturated basis, exact delta = 3/4 LLL, q =
    floor(mu + 1/2)); for rank 3 (2 vectors) the same loop with delta = 1 is the Lagrange reduction. NOT the frozen zrd4.py."""
    Bs = [list(e) for e in M.int_kernel([list(x)], len(x))]; k = 1; swaps = 0
    delta = F(1) if len(Bs) == 2 else F(3, 4)          # rank 3 (2 vectors): Lagrange (delta = 1); rank 4: LLL delta = 3/4
    while k < len(Bs):
        for j in range(k - 1, -1, -1):
            mu, D2 = gso(Bs); q = floor(mu[k][j] + F(1, 2))
            if q: Bs[k] = [p - q * s_ for p, s_ in zip(Bs[k], Bs[j])]
        mu, D2 = gso(Bs)
        if D2[k] >= (delta - mu[k][k - 1] ** 2) * D2[k - 1]: k += 1
        else: Bs[k], Bs[k - 1] = Bs[k - 1], Bs[k]; k = max(k - 1, 1); swaps += 1
    return Bs, swaps

def rel_valid(Bs, x):
    """rows integer, nonzero, in x^perp, rank r-1, det(B B^T) = |x|_2^2 (basis of the saturated lattice), b1 primitive"""
    r = len(x)
    if not all(any(b) and dot(b, x) == 0 for b in Bs) or M.rank_exact(Bs) != r - 1: return False
    _, D2 = gso(Bs); det = F(1)
    for d in D2: det *= d
    return det == sum(c * c for c in x) and gcd(*Bs[0]) == 1

def bound_ok(r, L, b1):
    h = max(map(abs, b1)); n2 = sum(c * c for c in b1)
    if r == 4: return h < 130 * L, n2 <= 16875 * L * L, '|b1|_inf<130L'
    return h <= 30 * L, n2 <= 900 * L * L, '|b1|_inf<=30L'

def fail_check(where, u, x, r, th0, rho, L, Mrel):
    assert rho == F(1, 30 * L)
    b1 = Mrel[0]; bi, b2, txt = bound_ok(r, L, b1); S, Lv = signed_conditions(Mrel)
    rec = dict(where=where, u=u, x=tuple(x), r=r, L=L, h=max(map(abs, b1)), n2=sum(c * c for c in b1),
               rel=int(rel_valid(Mrel, x)), S=int(S), Lv=int(Lv), basis_signed=int(S and Lv), bound=int(bi), l2=int(b2),
               bound_txt=txt, drop=None)
    zok, zratio = Z.failure_ok(r, rho, b1)                   # Q101: frozen L83
    rec.update(zfail_ok=int(zok), zratio=zratio)
    Bs, sw = lll34(x); S2, Lv2 = signed_conditions(Bs)
    t2, dist2 = zr_readout(x, th0, rho, Bs)
    sb, sl2, _ = bound_ok(r, L, Bs[0])
    rec.update(s_ok=int(S2 and Lv2 and rel_valid(Bs, x)), s_swaps=sw, s_close=int(t2 is not None), s_h=max(map(abs, Bs[0])),
               s_bound=int(sb), s_l2=int(sl2), same_b1=int(Bs[0] == b1 or [-c for c in Bs[0]] == b1),
               same_basis=int(Bs == Mrel))
    if t2 is not None:
        uu = [abs(z) for z in u]
        rec['s_cert'] = int(t2.numerator > 0 and M.ok_closed(uu, t2.numerator, t2.denominator))
    FCHK.append(rec)
    return rec

def fchk_summary(tag):
    for where in ('chain', 'stress'):
        for r in (4, 3):
            R = [f for f in FCHK if f['where'] == where and f['r'] == r]
            if not R: continue
            sm = lambda k: sum(1 for f in R if f[k])
            wr = max(f['h'] / ((130 if r == 4 else 30) * f['L']) for f in R)
            print('Q095 FAILCHK %s %s rank %d: ZR failures %d; relation valid %d; used basis meets signed cond %d (S %d, %s %d); '
                  'rank-drop ok %s; |b1|_inf bound %d; l2 bound %d; worst h/bound %.4f | sandbox signed-type basis: valid+cond %d, '
                  'same b1 %d, same basis %d, ZR closes %d, bound %d'
                  % (tag, where, r, len(R), sm('rel'), sm('basis_signed'), sm('S'), 'Lv' if r == 4 else 'Lagr', sm('Lv'),
                     ('%d/%d' % (sum(1 for f in R if f['drop']), sum(1 for f in R if f['drop'] is not None))) if where == 'chain' else 'n/a',
                     sm('bound'), sm('l2'), wr, sm('s_ok'), sm('same_b1'), sm('same_basis'), sm('s_close'), sm('s_bound')))
    for where in ('chain', 'stress'):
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
            for u_, r0_, how_, a_, D_ in CHAINREC: fh.write('%s\t%d\t%s\t%d\t%d\n' % (','.join(map(str, u_)), r0_, how_, a_, D_))
    for f in FCHK:
        if f['s_close']:
            print('Q095 DIAG ZR-closes-under-sandbox-basis %s rank %d u=%s x=%s (used-basis |b1|_inf=%d, sandbox |b1|_inf=%d, cert %s)'
                  % (f['where'], f['r'], ','.join(map(str, f['u'])), ','.join(map(str, f['x'])), f['h'], f['s_h'], f.get('s_cert')))
    if NOZR:
        print('Q095 NOZR %s: descents with ZR off %d (rank4 %d, rank3 %d); |b1|_inf within 130L/30L %d; ZR would close (diagnostic, '
              'path unchanged): used basis %d, sandbox signed-type basis %d -- not ZR failures, diagnostic only'
              % (tag, len(NOZR), sum(1 for z in NOZR if z['r'] == 4), sum(1 for z in NOZR if z['r'] == 3), sum(1 for z in NOZR if z['bound']),
                 sum(z['zr_close'] for z in NOZR), sum(z['s_close'] for z in NOZR)))
        for z in NOZR:
            if z['zr_close'] or z['s_close']:
                print('Q095 DIAG ZR-off descent where ZR would close: rank %d u=%s (used basis %d, sandbox basis %d)'
                      % (z['r'], ','.join(map(str, z['u'])), z['zr_close'], z['s_close']))
    tsv = os.environ.get('Q095_FTSV')
    if tsv:
        keys = ['where', 'r', 'L', 'h', 'n2', 'rel', 'S', 'Lv', 'bound', 'l2', 'drop', 's_ok', 's_swaps', 's_close', 's_h', 's_bound', 'same_b1', 'same_basis', 'zfail_ok']
        with open(tsv, 'w') as fh:
            for f in FCHK:
                fh.write('\t'.join([','.join(map(str, f['u'])), ','.join(map(str, f['x']))] + [str(f[k]) for k in keys]) + '\n')

def chain(u, A, x, log):
    r0 = len(x); res = _chain(u, A, x, log)
    CHAINREC.append((tuple(u), r0, res[2], res[0], res[1]))
    return res

def _chain(u, A, x, log):
    r = len(x)
    while r >= 3:
        th0, rho, L, tau = umn_r(A); Mrel = relation_basis(x)
        STATS['zr_try'] += 1
        t, dist = zr_readout(x, th0, rho, Mrel) if USE_ZR else (None, F(-1))
        b1 = Mrel[0]; h1 = max(map(abs, b1))
        if t is not None:
            STATS['zr_fire'] += 1
            assert M.ok_closed(u, t.numerator, t.denominator) and check6(u, t.numerator, t.denominator)
            log.append('rank %d: ZR readout fired (dist %s < rho=1/%s), t=%s/%s' % (r, _ff(dist), _fi(rho.denominator), _fi(t.numerator), _fi(t.denominator)))
            return t.numerator, t.denominator, 'ZR'
        STATS['zr_fail'] += 1; STATS['zr_fail_ratio'].append(_fl(rho * sum(map(abs, b1))))
        if USE_ZR:
            fc = fail_check('chain', tuple(u), x, r, th0, rho, L, Mrel)
            log.append('rank %d: UMN-r rho=1/%s (tau=%d); ZR failed (dist %s); shortest reduced relation |b1|_inf=%s, rho|b1|_1=%s; '
                       'FAILCHK rel=%d basis(signed cond)=%d bound(%s)=%d'
                       % (r, _fi(rho.denominator), tau, _ff(dist), _fi(h1), _ff(rho * sum(map(abs, b1))), fc['rel'], fc['basis_signed'],
                          fc['bound_txt'], fc['bound']))
            if not fc['bound']:
                raise ZRBound('rank %d ZR failure with |b1|_inf=%d outside %s' % (r, h1, fc['bound_txt']))
        else:
            tz, _ = zr_readout(x, th0, rho, Mrel); Bs, _ = lll34(x); ts, _ = zr_readout(x, th0, rho, Bs)   # diagnostic only
            NOZR.append(dict(u=tuple(u), r=r, L=L, h=h1, bound=(h1 < 130 * L if r == 4 else h1 <= 30 * L),
                             zr_close=int(tz is not None), s_close=int(ts is not None)))
            log.append('rank %d: UMN-r rho=1/%d (tau=%d); ZR not run (sample-signed); shortest reduced relation |b1|_inf=%d, rho|b1|_1=%.3g'
                       % (r, rho.denominator, tau, h1, float(rho * sum(map(abs, b1)))))
        ok146, _r146 = Z.failure_ok(r, rho, b1)                    # Q161: frozen zrd4.chain_noscan L146 guard
        assert ok146, ('frozen zrd4 L146 failure_ok violated before local C3', r, tuple(u), tuple(b1))
        L146CHK[r] += 1
        x_old, A_old = list(x), [list(rw) for rw in A]
        c = list(b1); g = 0
        for z in c: g = gcd(g, z)
        c = [z // g for z in c]
        B = M.int_kernel([c], r); Bm = [[B[q][i] for q in range(r - 1)] for i in range(r)]
        A = [[sum(A[row][i] * Bm[i][q] for i in range(r)) for q in range(r - 1)] for row in range(n)]
        x = solve(A, u); r -= 1; STATS['descents'] += 1
        g = 0
        for z in x: g = gcd(g, z)
        assert g == 1 and all(any(rw) for rw in A) and M.rank_exact(A) == r
        drop = (g == 1 and all(any(rw) for rw in A) and M.rank_exact(A) == r and [dot(rw, x) for rw in A] == list(u)
                and gcd(*c) == 1 and dot(c, x_old) == 0)
        if USE_ZR: FCHK[-1]['drop'] = int(drop)
    how, a_, D_, L = certify2(u, A, x)
    log.append('rank 2: %s witness %s/%s (L=%s |x|_1=%s 15L=%s)' % (how, _fi(a_), _fi(D_), _fi(L), _fi(abs(x[0]) + abs(x[1])), _fi(15 * L)))
    return a_, D_, how

# ---------------- dispatch for every dim L ----------------
def handle(u, cl):
    if not __debug__: raise RuntimeError('chain6_v9.handle: assertions are disabled (-O); refused')   # Q170 (V3)
    lv = cl['lifts']; d = cl['dimL']; log = []
    if d == 0: raise AssertionError('E0(6) violated: %s' % u)
    if d == 4:
        g = 0
        for v in u: g = gcd(g, v)
        assert sum(v * v for v in u) // (g * g) <= K1BOUND ** 4                   # K1(6): ||g||_2 <= 634^2
        Bl = M.basis_rows(lv); assert len(Bl) == 4
        three = Bl[:R12DROP]; assert len(three) == 3 and M.rank_exact(three) == 3          # Q137: delete Bl[3] only
        Kk = M.int_kernel(three, n); A = [[Kk[q][i] for q in range(2)] for i in range(n)]; x = solve(A, u)
        assert M.rank_exact(A) == 2 and [dot(rw, x) for rw in A] == list(u)
        how, a_, D_, L = certify2(u, A, x)
        assert M.ok_closed(u, a_, D_)
        R12REC.append((tuple(u), [tuple(b) for b in Bl], R12DROP, tuple(Bl[R12DROP]), M.rank_exact(A), how, a_, D_))
        _t = os.environ.get('Q137_R12TSV')
        if _t:
            with open(_t, 'a') as f:
                f.write('%s\t%s\t%d\t%s\t%d\t%s\t%d\t%d\n' % (','.join(map(str, u)), ';'.join(','.join(map(str, b)) for b in Bl),
                        R12DROP, ','.join(map(str, Bl[R12DROP])), M.rank_exact(A), how, a_, D_))
        log.append('dim 4: K1 ok (|g|^2=%d <= 634^4); R12 single drop (canonical order, drop=%d last): %s witness %d/%d'
                   % (sum(v * v for v in u) // (g * g), R12DROP, how, a_, D_))
        return log, how
    Bl = M.basis_rows(lv); r = n - d
    Kk = M.int_kernel(Bl, n); A = [[Kk[q][i] for q in range(r)] for i in range(n)]; x = solve(A, u)
    a_, D_, how = chain(u, A, x, log)
    assert M.ok_closed(u, a_, D_) and check6(u, a_, D_)
    return log, how

def sample(seed, per):
    rng = random.Random(seed); out = {}; e0n = 0
    for target in (4, 3, 2, 1):
        r = n - target; got = tries = 0
        while got < per and tries < 6000:
            tries += 1
            if r == 1:
                u = sorted(rng.sample(range(33, 400), 5))
            else:
                A0 = [[rng.randint(0, 3) for _ in range(r)] for _ in range(n)]
                x0 = [rng.randint(60, 1500) for _ in range(r)]
                u = sorted(dot(rw, x0) for rw in A0)
            if u[0] <= 0 or len(set(u)) < 5 or u[-1] <= 32: continue
            g = 0
            for v in u: g = gcd(g, v)
            if g != 1: continue
            e, _ = M.entry(u)
            if not e: continue
            lv = M.lifts(u); dl = M.rank_exact(lv) if lv else 0
            h = e0_lift(u, 0); assert h in set(lv); e0n += 1                    # E0(6) constructive check
            if dl != target: continue
            df, _ = M.d_all_fail(u)
            if not df: continue
            try:
                log, how = handle(u, dict(lifts=lv, dimL=dl))
            except A49Fail as e:
                log, how = ['A49FAIL %s' % e], 'A49FAIL'
            except F5Fail as e:
                log, how = ['F5FAIL %s' % e], 'F5FAIL'
            except ZRBound as e:
                log, how = ['ZRBOUND %s' % e], 'ZRBOUND'
            got += 1; out[(target, how)] = out.get((target, how), 0) + 1
            print('u=%s dimL=%d | %s' % (','.join(map(str, u)), dl, ' ; '.join(log)), flush=True)
    print('CHAIN6 seed=%d: R6 inputs certified, by (dim L, final route): %s' % (seed, dict(sorted(out.items()))))
    print('E0(6) constructive lift checked on %d E_6 inputs (pair (1,5)), all nonzero and in L(u)' % e0n)
    fr = STATS['zr_fail_ratio']
    print('ZR (IDEA): tried %d, fired %d, failed %d; on failure rho*|b1|_1 max %.4g; descents %d'
          % (STATS['zr_try'], STATS['zr_fire'], STATS['zr_fail'], max(fr) if fr else float('nan'), STATS['descents']))
    a49_summary(); fchk_summary('seed=%d' % seed)

def a49_summary():
    br = {}
    for _, _, _, b in A49TAB: br[b] = br.get(b, 0) + 1
    print('Q089 A49: sub-threshold calls %d (distinct u %d), A49 branches %s, A49 fail/raise %d; CHECK6 pass %d fail %d'
          % (len(A49TAB), len({t[0] for t in A49TAB}), dict(sorted(br.items())), len(A49FAIL), CHK['ok'], CHK['bad']))
    for u, e in A49FAIL: print('Q089 A49FAIL u=%s %s' % (','.join(map(str, u)), e))
    f5_summary()
    tsv = os.environ.get('Q089_TSV')
    if tsv:
        with open(tsv, 'w') as f:
            for u, a_, D_, b in A49TAB: f.write('%s\t%d\t%d\t%s\n' % (','.join(map(str, u)), a_, D_, b))

def f5_summary():
    site = {}; br = {}; ks = {}
    for s_, v, b, d, a, st, cv in F5TAB:
        site[s_] = site.get(s_, 0) + 1; br[b] = br.get(b, 0) + 1
        k = len(set(map(abs, v))); ks[k] = ks.get(k, 0) + 1
    maxd = max((t[3] for t in F5TAB), default=0); nstrict = sum(1 for t in F5TAB if t[5])
    print('Q092 F5: F5-INT centre calls %d (distinct v %d), by site %s, branches %s, #distinct|v| %s, strict %d, max d %d; '
          'out-of-domain %d, fail/raise %d; CHECK5 pass %d fail %d'
          % (len(F5TAB), len({tuple(sorted(set(map(abs, t[1])))) for t in F5TAB}), dict(sorted(site.items())),
             dict(sorted(br.items())), dict(sorted(ks.items())), nstrict, maxd, len(F5OOD), len(F5FAIL), CHK5['ok'], CHK5['bad']))
    for s_, v, why in F5OOD: print('Q092 F5OOD %s v=%s %s' % (s_, ','.join(map(str, v)), why))
    for s_, v, e in F5FAIL: print('Q092 F5FAIL %s v=%s %s' % (s_, ','.join(map(str, v)), e))
    print('Q095 F5-adapter: calls %d, dedupe removed rows %d, sign normalised %d, idempotent %d; passed lengths %s'
          % (ADAPT['calls'], ADAPT['deduped'], ADAPT['signflip'], ADAPT['idem'],
             dict(sorted(collections_count(len(t[6]) for t in F5TAB).items()))))
    tsv = os.environ.get('Q092_F5TSV')
    if tsv:
        with open(tsv, 'w') as f:
            for s_, v, b, d, a, st, cv in F5TAB: f.write('%s\t%s\t%d\t%d\t%s\t%s\t%s\n' % (s_, ','.join(map(str, v)), a, d, b, 'strict' if st else 'closed', ','.join(map(str, cv))))

def collections_count(it):
    c = {}
    for k in it: c[k] = c.get(k, 0) + 1
    return c

def e0(seed, count):
    """E0(6) on random E_6 inputs (not restricted to R_6): for every max-speed pair (i,5) the folded relation lifts"""
    rng = random.Random(seed); done = zero = 0
    while done < count:
        u = sorted(rng.sample(range(1, 3000), 5))
        e, _ = M.entry(u)
        if not e: continue
        lv = set(M.lifts(u))
        for i in range(n - 1): assert e0_lift(u, i) in lv
        done += 1
    print('E0(6) TEST seed=%d: %d random E_6 inputs, all 4 max-speed pairs give a nonzero lift in L(u); dim L = 0 never' % (seed, done))

def edge(seed, fams):
    """rank-2 threshold regression: random rank-2 five-row families; members with |x|_1 in {15L-1, 15L, 15L+1, 15L+2}
    in the open positive cone: LR2-SQ is used only for |x|_1 > 15L; the equality layer goes to the table; all accepted."""
    rng = random.Random(seed); tot = {}
    for _ in range(fams):
        while True:
            A = [(rng.randint(-3, 3), rng.randint(-3, 3)) for _ in range(n)]
            if all(a or b for a, b in A) and M.rank_exact([list(a) for a in A]) == 2: break
        L = max(abs(a) + abs(b) for a, b in A); T = 15 * L
        for X in (T - 1, T, T + 1, T + 2):
            for s in range(-X, X + 1):
                for sg in (1, -1):
                    p = sg * (X - abs(s))
                    if gcd(s, p) != 1: continue
                    u = [a * s + b * p for a, b in A]
                    if min(u) <= 0 or len(set(u)) < 5: continue
                    u = sorted(u)
                    try:
                        how, a_, D_, _ = certify2(u, A_sorted(A, s, p), (s, p))
                    except A49Fail:
                        how = 'A49FAIL'
                    except F5Fail:
                        how = 'F5FAIL'
                    tot[(X - T, how)] = tot.get((X - T, how), 0) + 1
    for (dx, how), c in sorted(tot.items()):
        assert how in ('A49FAIL', 'F5FAIL') or (how == 'LR2-SQ') == (dx > 0)
    print('EDGE seed=%d families=%d: |x|_1 - 15L -> route counts %s (LR2-SQ only above, equality layer to table, all accepted)'
          % (seed, fams, dict(sorted(tot.items()))))
    a49_summary()

def A_sorted(A, s, p):
    return sorted(A, key=lambda ab: ab[0] * s + ab[1] * p)

def zr_stress(seed, per):
    """IDEA TEST for ZR on random families (rank 2, 3, 4; five nonzero rows; entries in [-3,3]) and random primitive x.
    Records: fire rate; on failure the value rho*|b1|_1 (b1 = shortest reduced relation); rank 2: LR2-SQ condition => ZR fires."""
    rng = random.Random(seed)
    for r in (2, 3, 4):
        fire = fail = imp_bad = 0; worst = 0.0
        while fire + fail < per:
            A = [[rng.randint(-3, 3) for _ in range(r)] for _ in range(n)]
            if not all(any(rw) for rw in A) or M.rank_exact(A) != r: continue
            try:
                if r == 2:
                    w, v = umn.construct([tuple(a) for a in A]); t0 = f5_time(v, 'zr_stress2'); th0 = [t0 * w[0], t0 * w[1]]
                    L = max(sum(map(abs, a)) for a in A); rho = F(1, 30 * L)
                else:
                    th0, rho, L, _ = umn_r(A)
            except F5Fail:
                continue
            sc = 10 ** rng.randint(1, 5)
            x = [rng.randint(-sc, sc) for _ in range(r)]
            g = 0
            for z in x: g = gcd(g, z)
            if g != 1: continue
            u = [abs(dot(a, x)) for a in A]
            if 0 in u: continue
            Mrel = relation_basis(x); t, dist = zr_readout(x, th0, rho, Mrel)
            if t is not None:
                fire += 1; assert M.ok_closed(u, t.numerator, t.denominator) if t.numerator else False
            else:
                fail += 1; worst = max(worst, float(rho * sum(map(abs, Mrel[0]))))
                if r >= 3: fail_check('stress', tuple(u), x, r, th0, rho, L, Mrel)
                if r == 2 and 2 * rho * (abs(x[0]) + abs(x[1])) > 1: imp_bad += 1
        extra = ('; LR2-SQ condition held but ZR failed: %d' % imp_bad) if r == 2 else ''
        print('ZR-STRESS seed=%d rank %d: %d families/x, fired %d, failed %d, on failure max rho*|b1|_1 = %.4f%s'
              % (seed, r, per, fire, fail, worst, extra), flush=True)
    f5_summary(); fchk_summary('zr seed=%d' % seed)

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'sample-signed': USE_ZR = False; a[0] = 'sample'
    {'sample': lambda: sample(int(a[1]), int(a[2])), 'e0': lambda: e0(int(a[1]), int(a[2])),
     'edge': lambda: edge(int(a[1]), int(a[2])), 'zr': lambda: zr_stress(int(a[1]), int(a[2]))}[a[0]]()
