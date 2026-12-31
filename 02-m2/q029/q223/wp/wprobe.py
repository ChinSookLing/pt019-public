"""PT019-Q223 (Hesper A03) width probe, TEST only. Imports chain6_v10.py unchanged (as a module, so its __main__ block does
not run), wraps module functions in-process (results passed through unchanged) and, only while handle()/certify2() run,
traces CPython 3.12 fractions._add/_sub/_mul/_div to record operand / pre-reduction transient / stored widths per call site.
Usage: wprobe.py TARGET OUT.json MODE SEED PER   (MODE = sample | sample-signed | edge)"""
import sys, os, json, math, importlib.util, functools
from fractions import Fraction
import fractions
tgt = os.path.realpath(sys.argv[1]); out = sys.argv[2]; mode, seed, per = sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
assert sys.flags.optimize == 0
spec = importlib.util.spec_from_file_location('chain6_v10', tgt); C = importlib.util.module_from_spec(spec)
sys.modules['chain6_v10'] = C; spec.loader.exec_module(C)
FRF = os.path.realpath(fractions.__file__); FRZ = os.path.realpath(os.path.join(os.path.dirname(tgt), 'frozen'))
bl = lambda v: abs(v).bit_length()
def mb(o):
    if isinstance(o, bool): return 0
    if isinstance(o, int): return bl(o)
    if isinstance(o, Fraction): return max(bl(o.numerator), bl(o.denominator))
    if isinstance(o, (list, tuple)): return max([mb(z) for z in o] + [0])
    if hasattr(o, 'time') and isinstance(getattr(o, 'time'), Fraction): return mb(o.time)
    return 0
R = {}
def rec(key, **kw):
    d = R.setdefault(key, {'n': 0}); d['n'] += 1
    for k, v in kw.items(): d[k] = max(d.get(k, 0), v)
ANCH = {'_chain', 'handle', 'certify2', 'edge'}
def site(f):
    g = f.f_back; inner = None
    while g is not None:
        fn = os.path.realpath(g.f_code.co_filename)
        if fn == tgt or fn.startswith(FRZ):
            here = '%s:%s:L%d' % (os.path.basename(fn), g.f_code.co_name, g.f_lineno)
            if inner is None:
                inner = here
                if g.f_code.co_name in ANCH and fn == tgt: return inner
            elif fn == tgt and g.f_code.co_name in ANCH: return inner + ' <- ' + here
        g = g.f_back
    return inner or 'other'
def tr(frame, ev, arg):
    co = frame.f_code
    if co.co_filename != FRF or co.co_name not in ('_add', '_sub', '_mul', '_div'): return None
    a = frame.f_locals.get('a'); b = frame.f_locals.get('b')
    if not (isinstance(a, Fraction) and isinstance(b, Fraction)): return None
    na, da, nb, db = a.numerator, a.denominator, b.numerator, b.denominator
    if co.co_name in ('_add', '_sub'):
        g = math.gcd(da, db)
        if g == 1: tb = max(max(bl(na) + bl(db), bl(da) + bl(nb)) + 1, bl(da) + bl(db))
        else:
            s = da // g; t = na * (db // g) + nb * s; tb = max(bl(t) + 1, bl(s) + bl(db))
    elif co.co_name == '_mul':
        g1 = math.gcd(na, db); g2 = math.gcd(nb, da); tb = max(bl(na // g1) + bl(nb // g2), bl(db // g1) + bl(da // g2))
    else:
        g1 = math.gcd(na, nb); g2 = math.gcd(db, da); tb = max(bl(na // g1) + bl(db // g2), bl(nb // g1) + bl(da // g2))
    rec('frac|%s|%s' % (co.co_name, site(frame)), operand_bits=max(bl(na), bl(da), bl(nb), bl(db)), transient_bits_le=tb)
    return None
DEPTH = [0]
def traced(fn):
    @functools.wraps(fn)
    def w(*a, **k):
        if DEPTH[0] == 0: sys.settrace(tr)
        DEPTH[0] += 1
        try: return fn(*a, **k)
        finally:
            DEPTH[0] -= 1
            if DEPTH[0] == 0: sys.settrace(None)
    return w
def caller():
    f = sys._getframe(2)
    while f is not None and os.path.realpath(f.f_code.co_filename) != tgt: f = f.f_back
    return 'L%d' % f.f_lineno if f else 'L?'
def probe(name, ns, argn):
    fn = getattr(ns, name)
    @functools.wraps(fn)
    def w(*a, **k):
        r = fn(*a, **k); kw = {'in_%s' % nm: mb(v) for nm, v in zip(argn, a)}; kw['out'] = mb(r)
        rec('fn|%s.%s|from %s' % (ns.__name__, name, caller()), **kw); return r
    setattr(ns, name, w)
for nm, ar in (('solve', ('A', 'u')), ('umn_r', ('A',)), ('f5_time', ('v', 'site')), ('certify2', ('u', 'A', 'x')),
               ('zr_readout', ('x', 'th0', 'rho', 'Mrel')), ('relation_basis', ('x',)), ('lll34', ('x',)), ('fail_check', ())):
    probe(nm, C, ar)
for nm, ar in (('int_kernel', ('rows', 'm')), ('basis_rows', ('vecs',)), ('rank_exact', ('vecs',)), ('lr2sq_time', ('theta', 'rho', 's', 'p')), ('ok_closed', ('u', 'a', 'd'))):
    probe(nm, C.M, ar)
for nm, ar in (('relation_basis', ('x',)), ('failure_ok', ('r', 'rho', 'b1'))):
    probe(nm, C.Z, ar)
C.handle = traced(C.handle); C.certify2_t = None
if mode == 'edge': C.certify2 = traced(C.certify2)
if mode == 'sample-signed': C.USE_ZR = False
{'sample': lambda: C.sample(seed, per), 'sample-signed': lambda: C.sample(seed, per), 'edge': lambda: C.edge(seed, per)}[mode]()
json.dump(dict(sorted(R.items())), open(out, 'w'), indent=0, sort_keys=True)
