"""PT019-Q230 (Hesper A03) gsoprobe230.py -- shared, read-only width probe for the exact GSO / LLL / Lagrange slots of the
relation-basis family (Q228-A05 slots R2, B5, B7).  TEST instrumentation only: every wrapped function is called unchanged and its
result is passed through unchanged (identity checked); nothing in a frozen file is edited.

What is recorded (all deterministic: integers, counts, maxima; no wall clock):
  per GSO call (zrd4.gso L25 / chain6_v10.gso L401), keyed by SITE (R2 / B5 / B7, from the Python call stack) and ROLE (caller line):
    k = rows (lattice rank), m = ambient dimension, s = max bit length of the integer basis entries on entry to this call;
    d_j = prod_{i<=j} D_i (the j-th leading Gram minor, an integer), env_j = 2 j s + ceil(j log2 m)   (Q227-A00 sec 4 start);
    bitlen(d_j) vs env_j (count of violations, minimum slack), widths of mu_ij and D_j (numerator / denominator),
    integrality checks d_j * mu_ij in Z and d_j / D_j = d_{j-1};
    Fraction transients inside the call (CPython 3.12 fractions._add/_sub/_mul/_div operands and pre-reduction result width,
    same formula as q223/wp/wprobe.py), by source line.
  per reduction call (zrd4.lll L41, zrd4.lagrange L61, chain6_v10.lll34 L421, g1.relation_basis5 L26):
    s on entry, max s during the updates (every intermediate basis passes through a GSO call; Lagrange: line trace of b1, b2),
    s of the output, swaps, number of GSO calls by caller line."""
import sys, os, math, fractions, functools, collections
from fractions import Fraction
FRF = os.path.realpath(fractions.__file__)
bl = lambda v: abs(v).bit_length()
def fb(q): return (bl(q.numerator), q.denominator.bit_length()) if isinstance(q, Fraction) else (bl(q), 1)
def clog(j, m):                         # ceil(j * log2 m) exactly: least L with 2^L >= m^j
    t = m ** j; L = max(0, (t - 1).bit_length())
    while L > 0 and (1 << (L - 1)) >= t: L -= 1
    return L
def envj(j, s, m): return 2 * j * s + clog(j, m)
def smax(B): return max([bl(c) for b in B for c in b] + [0])

R = {}                                   # key -> dict of counters / maxima
def rec(key, **kw):
    d = R.setdefault(key, {'n': 0}); d['n'] += 1
    for k, v in kw.items():
        if k.startswith('min_'): d[k] = min(d.get(k, v), v)
        elif k.startswith('sum_'): d[k] = d.get(k, 0) + v
        else: d[k] = max(d.get(k, 0), v)

FILES = {}                               # realpath -> short label, set by the driver
def stack_sites(depth=12):
    """list of 'file:function:Lline' for frames in the watched files, innermost first"""
    out = []; f = sys._getframe(2)
    while f is not None and len(out) < depth:
        fn = os.path.realpath(f.f_code.co_filename)
        if fn in FILES: out.append('%s:%s:L%d' % (FILES[fn], f.f_code.co_name, f.f_lineno))
        f = f.f_back
    return out
def classify(st):
    """slot label from the stack (outermost decisive frame): B5 = inside fail_check; B7 = lll34 / zr called from _chain L541;
    R2 = relation basis (zrd4.relation_basis / g1.relation_basis5 reached from a chain relation_basis call)"""
    names = [s.split(':')[1] for s in st]
    if 'fail_check' in names: return 'B5'
    for s in st:
        if s.startswith('chain6_v10:_chain:L541'): return 'B7'
    if 'relation_basis' in names or 'relation_basis5' in names or 'rel_basis' in names: return 'R2'
    return 'other'

# ---------------- Fraction transient trace (scoped to the wrapped GSO call)
TRK = []                                 # stack of current (slot, func label) for attribution
def _tr(frame, ev, arg):
    co = frame.f_code
    if co.co_filename != FRF or co.co_name not in ('_add', '_sub', '_mul', '_div'): return None
    a = frame.f_locals.get('a'); b = frame.f_locals.get('b')
    if not (isinstance(a, Fraction) and isinstance(b, Fraction)) or not TRK: return None
    na, da, nb, db = a.numerator, a.denominator, b.numerator, b.denominator
    if co.co_name in ('_add', '_sub'):
        g = math.gcd(da, db)
        if g == 1: tb = max(max(bl(na) + bl(db), bl(da) + bl(nb)) + 1, bl(da) + bl(db))
        else:
            s_ = da // g; t = na * (db // g) + nb * s_; tb = max(bl(t) + 1, bl(s_) + bl(db))
    elif co.co_name == '_mul':
        g1 = math.gcd(na, db); g2 = math.gcd(nb, da); tb = max(bl(na // g1) + bl(nb // g2), bl(db // g1) + bl(da // g2))
    else:
        g1 = math.gcd(na, nb); g2 = math.gcd(db, da); tb = max(bl(na // g1) + bl(db // g2), bl(nb // g1) + bl(da // g2))
    caller = frame.f_back
    while caller is not None and caller.f_code.co_filename == FRF: caller = caller.f_back
    ln = ('%s:%s:L%d' % (os.path.basename(caller.f_code.co_filename).replace('.py', ''), caller.f_code.co_name, caller.f_lineno)
          if caller is not None else 'L?')
    slot, lab = TRK[-1]
    rec('frac|%s|%s|%s|%s' % (slot, lab, ln, co.co_name), operand_bits=max(bl(na), bl(da), bl(nb), bl(db)), transient_bits_le=tb)
    return None

RED = []                                 # stack of open reduction-call records (s during updates)
def wrap_gso(mod, name, label):
    fn = getattr(mod, name)
    @functools.wraps(fn)
    def w(B, *a, **k):
        st = stack_sites(); slot = classify(st); role = st[0] if st else '?'
        s = smax(B); kk = len(B); m = len(B[0]) if B else 0
        for r in RED:
            r['s_during'] = max(r['s_during'], s); r['gso'][role] = r['gso'].get(role, 0) + 1
            if r['s_first'] is None: r['s_first'] = s
        old = sys.gettrace(); TRK.append((slot, label)); sys.settrace(_tr)
        try: res = fn(B, *a, **k)
        finally:
            sys.settrace(old); TRK.pop()
        mu, D = res
        p = Fraction(1); kw = {}; viol = 0; slack = None; integ_bad = 0
        for j in range(1, kk + 1):
            p_prev = p; p = p * D[j - 1]
            if p.denominator != 1: integ_bad += 1
            dj = p.numerator; e = envj(j, s, m); b_ = bl(dj)
            if b_ > e: viol += 1
            slack = (e - b_) if slack is None else min(slack, e - b_)
            kw['d%d_bits' % j] = b_; kw['env%d' % j] = e
            dn, dd = fb(D[j - 1]); kw['D%d_num' % j] = dn; kw['D%d_den' % j] = dd
            for i in range(j, kk):                       # mu_{i,j-1}: row i, column j-1 (0-based), denominator divides d_j
                q = mu[i][j - 1]; qn, qd = fb(q)
                kw['mu_c%d_num' % j] = max(kw.get('mu_c%d_num' % j, 0), qn); kw['mu_c%d_den' % j] = max(kw.get('mu_c%d_den' % j, 0), qd)
                if dj and (q * dj).denominator != 1: integ_bad += 1
        rec('gso|%s|%s|%s|k=%d m=%d' % (slot, label, role, kk, m), s=s, sum_viol=viol, sum_integ_bad=integ_bad,
            min_slack=(slack if slack is not None else 0), **kw)
        rec('gsoenv|%s|k=%d m=%d' % (slot, kk, m), s=s, sum_viol=viol, min_slack=(slack if slack is not None else 0),
            **{x: v for x, v in kw.items() if x[0] in 'de'})
        return res
    setattr(mod, name, w); return w

def wrap_reduce(mod, name, label, lagr_code=None):
    """wrap an LLL / Lagrange / relation_basis5 entry: s on entry, max s seen by GSO calls (or Lagrange line trace) during it, s out"""
    fn = getattr(mod, name)
    @functools.wraps(fn)
    def w(*a, **k):
        st = stack_sites(); slot = classify(st) if st else 'other'
        if name == 'lll34': Bin = None; s_in = None; x = a[0]
        elif name == 'lagrange': Bin = [list(a[0]), list(a[1])]; s_in = smax(Bin)
        elif name == 'relation_basis5': Bin = None; s_in = None
        else: Bin = a[0]; s_in = smax(Bin)
        r = dict(s_during=s_in or 0, gso={}, s_first=s_in); RED.append(r)
        old = sys.gettrace(); lt = None
        if lagr_code is not None:
            def loc(frame, ev, arg):
                if ev == 'line':
                    for nm in ('b1', 'b2'):
                        v = frame.f_locals.get(nm)
                        if isinstance(v, list): r['s_during'] = max(r['s_during'], smax([v]))
                return loc
            def glob_(frame, ev, arg):
                if frame.f_code is lagr_code: return loc
                return _tr(frame, ev, arg) if frame.f_code.co_filename == FRF and TRK else None
            TRK.append((slot, label)); sys.settrace(glob_); lt = True
        try: res = fn(*a, **k)
        finally:
            if lt: sys.settrace(old); TRK.pop()
            RED.pop()
            for o in RED:
                o['s_during'] = max(o['s_during'], r['s_during'])
        out = res[0] if name in ('lll', 'lll34', 'relation_basis5') else res
        sw = res[1] if name in ('lll', 'lll34', 'relation_basis5') else 0
        s_out = smax(out); k_ = len(out); m_ = len(out[0]) if out else 0
        s_in_v = r['s_first'] if r['s_first'] is not None else -1
        kw = dict(s_in=s_in_v, s_during=max(r['s_during'], s_out), s_out=s_out, swaps=sw, sum_swaps=sw,
                  gso_calls=sum(r['gso'].values()), sum_gso_calls=sum(r['gso'].values()))
        for role, c in r['gso'].items(): kw['gso@' + role] = c
        rec('red|%s|%s|k=%d m=%d' % (slot, label, k_, m_), **kw)
        return res
    setattr(mod, name, w); return w

def dump():
    return {k: dict(sorted(v.items())) for k, v in sorted(R.items())}
