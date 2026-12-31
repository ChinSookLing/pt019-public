"""PT019-Q224 (Hesper, A03) fp224.py -- FP1 exact per-input fast path in front of LR7-IP (Q222-A00 sec. 2).  TEST.  No frozen file is
changed: cl7chain_v6-lr7 is loaded by q218/swap218.setup (SHA-checked), and ONE module attribute is rebound in memory:
    lr7bind6.lr7_read  ->  fp224.lr7_read_fp        (the callee of d4cl7.witness L28 `r = LB.lr7_read(A, x, u)`, looked up at run time)
Everything downstream (d4cl7 L29-33, threefcl7 L57, dispatch7 L55-57, ...) is unchanged and still re-checks the certificate.

lr7_read_fp(A, x, u):
  FP1 gate   (only when u is given; d4cl7 L28 always gives it):  for v in u: if v % 7 == 0 -> MISS (stop at the first multiple of 7)
  on MISS    return lr7bind6.lr7_read(A, x, u)  (the frozen adapter, unchanged: domain checks, lr7ip.solve, L37 assert)
  on gate pass:
     the SAME domain checks as lr7bind6 L21-28 (copied verbatim: plane7.check_family, x primitive, u = A x nonzero, u == A x),
     then the closed acceptance C_ok(uu, 1, 7) = 0 < a < D and all(7*min(a*v % D, D - a*v % D) >= D)   (a=1, D=7, as lr7bind6 L37)
     accepted -> return (1, 7) without calling lr7ip.solve (HIT); rejected -> fall through to lr7bind6.lr7_read (never happens:
     if 7 does not divide v then v mod 7 in 1..6, min(r, 7-r) >= 1 and 7*1 >= 7 -- the acceptance is still executed every time).
FP1b (t = k/7, k = 1..3) is NOT added: for gcd(k, 7) = 1, k*v = 0 mod 7 iff v = 0 mod 7, so every k/7 is accepted iff 1/7 is (sum224.py
checks this on every MISS input of the job set).
Op cost per call (Python integer primitives, counted exactly by construction and cross-checked with a counting int class by --selftest):
  MISS: gate k mod + k cmp, k = 1-based index of the first multiple of 7 in u (1 <= k <= 6)
  HIT : gate 6 mod + 6 cmp, + C_ok(1,7) 18 mul / 12 mod / 6 sub / 14 cmp (same expression as the five C_ok sites, Q221 sec. 1),
        + the lr7bind6 L21-28 domain checks the frozen adapter would also have run (not FP overhead; not counted here).
Use: python3.12 -I -B fp224.py SCRIPT [ARGS]  (run SCRIPT as __main__ with FP1 installed; for q132/run132.py swap218.setup() is called
first, exactly as swap218.py SCRIPT does; scripts that call swap218.setup themselves get FP1 installed right after that call).
     python3.12 -I -B fp224.py --selftest
Counters: written at exit to the JSON file named by environment variable FP224_CNT (if set) and as one 'FP224 ...' line on stderr."""
import sys, os, json, atexit, runpy, hashlib, collections
from math import gcd
R = '/tmp/pt019a/02-m2/q029'
sys.path.insert(0, R + '/q218')
import swap218
CNT = collections.Counter()
_INST = []

def gate(u):
    """FP1 gate: (passed, k) -- k = number of residues examined (1 mod + 1 cmp each)."""
    k = 0
    for v in u:
        k += 1
        if v % 7 == 0: return False, k
    return True, k

def cok17(uu):
    a, D = 1, 7
    return 0 < a < D and all(7 * min(a * v % D, D - a * v % D) >= D for v in uu)

def install():
    if _INST: return _INST[0]
    import lr7bind6 as LB, plane7 as P7
    assert os.path.realpath(LB.__file__) == R + '/q218/cl7chain_v6-lr7/lr7bind6.py'
    _orig = LB.lr7_read
    def lr7_read_fp(A, x, u=None):
        CNT['calls'] += 1
        if u is None:
            CNT['u_none_passthrough'] += 1; CNT['miss'] += 1; return _orig(A, x, u)
        ok, k = gate(list(u)); CNT['gate_mod'] += k; CNT['gate_cmp'] += k; CNT['gate_k%d' % k] += 1
        if not ok:
            CNT['miss'] += 1; CNT['miss_gate'] += 1; return _orig(A, x, u)
        # ---- lr7bind6.py L21-28, verbatim ----
        P7.check_family(A)
        if len(x) != 2 or not all(isinstance(v, int) for v in x) or gcd(x[0], x[1]) != 1:
            raise P7.R7DomainError('x must be a primitive integer pair')
        uu = [a * x[0] + b * x[1] for a, b in A]
        if any(v == 0 for v in uu):
            raise P7.R7DomainError('u = A x has a zero component')
        if u is not None and list(u) != uu:
            raise P7.R7DomainError('u != A x (binding mismatch)')
        # ---- end verbatim ----
        CNT['acc_calls'] += 1; CNT['acc_mul'] += 18; CNT['acc_mod'] += 12; CNT['acc_sub'] += 6; CNT['acc_cmp'] += 14
        if cok17(uu):
            CNT['hit'] += 1; LB.LAST[:] = []; return 1, 7
        CNT['miss'] += 1; CNT['miss_acc_reject'] += 1; return _orig(A, x, u)
    lr7_read_fp.fp224 = True
    LB.lr7_read = lr7_read_fp
    _INST.append(LB); return LB

_setup = swap218.setup
def setup(*a, **k):
    r = _setup(*a, **k); install(); return r
swap218.setup = setup                      # every later swap218.setup(...) call (test218, test218t, mode218) installs FP1 after it

def dump():
    out = os.environ.get('FP224_CNT')
    d = dict(sorted(CNT.items()))
    if out: json.dump(d, open(out, 'w'), indent=1, sort_keys=True)
    sys.stderr.write('FP224 %s\n' % ' '.join('%s=%d' % kv for kv in d.items()))
atexit.register(dump)

class C:
    """counting int (as q218/test218.py class C): mul, mod, sub, cmp (incl. ==, <, <=, >=)."""
    N = collections.Counter()
    def __init__(s, v): s.v = v
    def _o(s, o): return o.v if isinstance(o, C) else o
    def __mul__(s, o): C.N['mul'] += 1; return C(s.v * s._o(o))
    __rmul__ = __mul__
    def __mod__(s, o): C.N['mod'] += 1; return C(s.v % s._o(o))
    def __rmod__(s, o): C.N['mod'] += 1; return C(o % s.v)
    def __sub__(s, o): C.N['sub'] += 1; return C(s.v - s._o(o))
    def __rsub__(s, o): C.N['sub'] += 1; return C(o - s.v)
    def __lt__(s, o): C.N['cmp'] += 1; return s.v < s._o(o)
    def __le__(s, o): C.N['cmp'] += 1; return s.v <= s._o(o)
    def __gt__(s, o): C.N['cmp'] += 1; return s.v > s._o(o)
    def __ge__(s, o): C.N['cmp'] += 1; return s.v >= s._o(o)
    def __eq__(s, o): C.N['cmp'] += 1; return s.v == s._o(o)
    def __ne__(s, o): C.N['cmp'] += 1; return s.v != s._o(o)
    def __hash__(s): return hash(s.v)

def selftest():
    assert sys.flags.optimize == 0 and sys.flags.isolated == 1
    def cok_c(uu):
        a, D = C(1), C(7)
        return C(0) < a and a < D and all(7 * min(a * v % D, D - a * v % D) >= D for v in uu)
    def gate_c(u):
        k = 0
        for v in u:
            k += 1
            if v % C(7) == 0: return False, k
        return True, k
    cases = [[1, 2, 3, 4, 5, 6], [7, 1, 2, 3, 4, 5], [1, 2, 3, 4, 5, 14], [1, 2, 14, 3, 4, 5], [-3, 8, 9, 10, 11, 12],
             [2 ** 100 + 1, 3, 5, 9, 10, 11]]
    for u in cases:
        C.N.clear(); okc, kc = gate_c([C(v) for v in u]); g = dict(C.N)
        ok, k = gate(u); assert (ok, k) == (okc, kc) and g == {'mod': k, 'cmp': k}, (u, g, k)
        line = 'u=%s gate %s k=%d ops %s' % (u, 'pass' if ok else 'MISS', k, g)
        if ok:
            C.N.clear(); r = cok_c([C(v) for v in u]); a = dict(C.N); assert r and r == cok17(u)
            assert a == {'mul': 18, 'mod': 12, 'sub': 6, 'cmp': 14}, a
            line += ' | C_ok(1,7) %s ops %s' % (r, a)
        print(line)
    # FP1b redundancy on all residues: for k in 1..3, k*v = 0 mod 7 iff v = 0 mod 7
    for k in (1, 2, 3):
        assert all(((k * r) % 7 == 0) == (r == 0) for r in range(7))
    print('FP1b: for k in 1..3 and every residue r mod 7, k*r = 0 mod 7 iff r = 0: True (k/7 accepted iff 1/7 accepted)')
    print('selftest OK')

if __name__ == '__main__':
    assert sys.flags.optimize == 0 and sys.flags.isolated == 1, 'run with python3.12 -I (assertions on, no -O)'
    if sys.argv[1] == '--selftest':
        selftest(); sys.exit(0)
    tgt = os.path.abspath(sys.argv[1]); sys.argv = [tgt] + sys.argv[2:]
    if os.path.basename(tgt) == 'run132.py': setup()
    runpy.run_path(tgt, run_name='__main__')
