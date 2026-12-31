"""PT019-Q211 (Hesper, A03) swap211.py -- loader for the TEST configuration cl7chain_v5-test (no file of cl7chain_v4 is changed):
  cl7chain_v5-test = frozen q132/cl7chain_v4 (all modules unchanged, read-only) with, IN MEMORY only,
    (S1) module name 'g2cl7' bound to q210/g2cl7_v4.py (e8770642..., exact angle order in umn_r7; Q210-A03), and
    (S2) the frozen Q058 umn module object (e1e0daeb...) with construct rebound to q172/a02/umn_v2.construct (60cd0040...),
         the same in-memory method as Q172 hesper-swap/swap_v2.py and T6 hesper-run1/swap_v2.py; umn.lrc_time stays frozen
         (umn_v2 changes construct only).  umn.construct is read by threefcl7.certify (the CL7 rank-2 tail) and by d4cl7.main
         (a stand-alone CLI, never called by the chain).
  Shadow diagnostics (stderr only, never stdout, never the returned values): each umn.construct call is also run on the frozen
  construct, each umn_r7 call is classified by frozen float order vs exact order; counts printed at exit as 'Q211 V5 BIND ...'.
usage:  python3 -I swap211.py SCRIPT [ARGS]      run SCRIPT (e.g. q132/run132.py) as __main__ under cl7chain_v5-test
        import swap211; G, U2 = swap211.setup()  (from test211.py)"""
import sys, os, hashlib, importlib.util, runpy, atexit, itertools, math
from fractions import Fraction as F
R = '/tmp/pt019a/02-m2/q029'
V4DIR = R + '/q132/cl7chain_v4'
SHA = {V4DIR + '/g2cl7.py': '9c0c4d1b6487846772f5df5936d14fdffd059c5df365e1183c36f42b7a0f58fe',
       V4DIR + '/threefcl7.py': '9f7f23c557045704824a3fce0c9b2bdc2d87d685a8f770f0dc6aa36a9dca5802',
       V4DIR + '/d4cl7.py': '91d2f18acf1fb00a98635155b594c1a1ab9343d6cb65c18a15bef57e5ca07807',
       V4DIR + '/dispatch7.py': '8b43b6158c88bd0d599988394f62202f3aea2920b162acceb5be9c4be0b166d4',
       V4DIR + '/plane7.py': '6f9d792d68e634c9c48a4bc64dbd31316f45a1d3fef5342e4cbe4b6011034c1c',
       V4DIR + '/dom7.py': 'b61348c49d1e221cbb6d320a4a94e8f0df30ee6ea150834a49941170492e1936',
       V4DIR + '/cl7bind.py': 'd0d86517118ffd5e22557ae248a949c8d522725f5de0c44d8c5f2fe727f5a822',
       R + '/q210/g2cl7_v4.py': 'e87706427e75f15974c24b83238ec016488927589e601eea8526751cf5eceebb',
       R + '/q172/a02/umn_v2.py': '60cd0040e8d1a97d8aa75a18e0341fa818f6c3f9b90189d20591649c5abc7824'}
UMN_SHA = 'e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def ld(n, p):
    s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
CNT = dict(construct=0, construct_frozen_fail=0, construct_frozen_differs=0, umn_r7=0, umn_r7_float_misorder=0)
_DONE = []

def _float_vs_exact(A):                  # classification only: frozen L61 float order vs exact cross-product order (as test210.py)
    import dom7; rk = dom7.rank; n = len(A)
    i, j = next((i, j) for i, j in itertools.combinations(range(n), 2) if rk([A[i], A[j]]) == 2)
    inP = [k for k in range(n) if rk([A[i], A[j], A[k]]) == 2]; fl = []; ex = []
    for k in inP:
        for c1, c2 in itertools.combinations(range(len(A[0])), 2):
            D = A[i][c1] * A[j][c2] - A[i][c2] * A[j][c1]
            if D: a, b = F(A[k][c1] * A[j][c2] - A[k][c2] * A[j][c1], D), F(A[i][c1] * A[k][c2] - A[i][c2] * A[k][c1], D); break
        s = 1 if (b > 0 or (b == 0 and a > 0)) else -1
        fl.append((math.atan2(float(s * b), float(s * a)), k)); ex.append((((0, F(0)) if b == 0 else (1, F(-s * a) / (s * b))), k))
    return [k for _, k in sorted(fl)] != [k for _, k in sorted(ex)]

def setup(swap_construct=True, banner=True):
    """returns (G, U2): G = the g2cl7_v4 module object registered as 'g2cl7'; U2 = umn_v2 module.  swap_construct=False gives
    the Q210 configuration (g2cl7_v4 only; used by test211 mode q210v2, which then rebinds threef.umn itself as Q210 T4 did)."""
    if _DONE: return _DONE[0]
    for p, h in SHA.items(): assert sha(p) == h, ('sha mismatch', p)
    sys.path.insert(0, V4DIR); sys.path.insert(1, R + '/q210')
    assert 'g2cl7' not in sys.modules and 'umn' not in sys.modules
    G = importlib.import_module('g2cl7_v4')                     # g2cl7_v4 imports threefcl7, d4cl7, dom7, umn, ... from v4 / Q058
    assert os.path.realpath(G.__file__) == R + '/q210/g2cl7_v4.py'
    sys.modules['g2cl7'] = G                                    # (S1) dispatch7 / run132 'import g2cl7' now get v4
    import umn, threefcl7 as T, d4cl7 as D4, dispatch7 as DP
    assert sha(umn.__file__) == UMN_SHA and T.umn is umn and D4.umn is umn and G.threef is T and DP.G is G
    assert os.path.dirname(os.path.realpath(T.__file__)) == V4DIR
    U2 = ld('umn_v2', R + '/q172/a02/umn_v2.py')
    if swap_construct:
        _frozen = umn.construct
        def construct(A):                                       # (S2)
            CNT['construct'] += 1; out = U2.construct(A)
            try:
                if _frozen(A) != out: CNT['construct_frozen_differs'] += 1
            except Exception: CNT['construct_frozen_fail'] += 1
            return out
        umn.construct = construct
    _r7 = G.umn_r7
    def umn_r7(A):
        CNT['umn_r7'] += 1
        try: CNT['umn_r7_float_misorder'] += _float_vs_exact(A)
        except Exception: pass
        return _r7(A)
    G.umn_r7 = umn_r7                                           # chain_zr / mode_* look umn_r7 up in the module: same function result
    if banner:
        atexit.register(lambda: sys.stderr.write('Q211 V5 BIND g2cl7=g2cl7_v4 %s umn.construct=%s %s | %s\n' % (
            SHA[R + '/q210/g2cl7_v4.py'][:16], 'umn_v2' if swap_construct else 'frozen', SHA[R + '/q172/a02/umn_v2.py'][:16],
            ' '.join('%s=%d' % kv for kv in CNT.items()))))
    _DONE.append((G, U2)); return G, U2

if __name__ == '__main__':
    setup()
    tgt = os.path.abspath(sys.argv[1]); sys.argv = [tgt] + sys.argv[2:]
    runpy.run_path(tgt, run_name='__main__')
