"""PT019-Q230 (Hesper A03) lr7probe230.py -- read-only counters on the frozen LR7-IP solver q214/a02/lr7ip.py (752caa21...), for the
Q225-A02 sec 3.1-3.2 line-by-line reconciliation (Q227-A00 sec 6).  TEST instrumentation: sys.monitoring (tool id 4) LINE events on a
fixed set of source lines (every other line location is DISABLEd on first sight) and PY_START on three nested code objects; lll and
search are wrapped through the module attributes the solver itself looks up (results passed through unchanged).

  lll (L99-122):     per call d, swaps, while-iterations (L117 Lovasz test executions), round() calls (L114), size-reduction updates
                     (L116), GSO calls (PY_START of the nested gso, L102) split into L111 initial / L116 after an update / L119 after a swap
  search (L189-306): per node d; inP (L196) calls from L218 (vertex candidates) and L285 (Babai point); after L295 (L296 event):
                     len(ts), sort-key evaluations (PY_START of the L295 lambda), comparisons made by sorted() (re-sorted with a
                     counting wrapper on the same list), ties on |t - t0|, widths of t0 and |t - t0|; L302 executions with the widths
                     of last.Jb products, the sum S, t*S, the pre-reduction value j0 + t*S and N
  TRACE mode (env Q230_GSO_TRACE=1): inside each lll call, every Python-level call into fractions.py made while a gso frame is open is
                     counted by function name, per gso call; gives the exact Fraction-operation count of one gso() by d."""
import sys, os, functools, fractions, itertools, math
from fractions import Fraction
FRF = fractions.__spec__.origin
assert os.path.realpath(FRF) == os.path.realpath(fractions.__file__)
bl = lambda v: abs(v).bit_length()
def fbits(q): return (bl(q.numerator), q.denominator.bit_length()) if isinstance(q, Fraction) else (bl(q), 1)
def Brd(d):                                          # Lemma BR as in q225 k225.py Brd (same integer formula)
    x = 1
    while x * x < 4 * d ** 3 * (d + 1) ** 2 * 2 ** (d - 1): x += 1
    return x + 1
def lg(n): return max(0, (n - 1).bit_length())
R = {}
def rec(key, **kw):
    d = R.setdefault(key, {'n': 0}); d['n'] += 1
    for k, v in kw.items():
        if k.startswith('min_'): d[k] = min(d.get(k, v), v)
        elif k.startswith('sum_'): d[k] = d.get(k, 0) + v
        else: d[k] = max(d.get(k, 0), v)

def install(lr7ip, trace=False):
    mon = sys.monitoring; TID = 4; mon.use_tool_id(TID, 'q230')
    c_lll = lr7ip.lll.__code__; c_search = lr7ip.search.__code__
    c_gso = next(c for c in c_lll.co_consts if hasattr(c, 'co_name') and c.co_name == 'gso')
    lams = {c.co_firstlineno: c for c in c_search.co_consts if hasattr(c, 'co_name') and c.co_name == '<lambda>'}
    c_inP, c_key = lams[196], lams[295]
    assert c_gso.co_firstlineno == 102
    LLL_L = {111: 'L111', 114: 'L114', 116: 'L116', 117: 'L117', 119: 'L119'}
    SRCH_L = {193: 'L193', 218: 'L218', 285: 'L285', 296: 'L296', 302: 'L302'}
    LST = []; NST = []                               # open lll calls / open search nodes (innermost last)
    def line(code, ln):
        if code is c_lll:
            if ln not in LLL_L: return mon.DISABLE
            if LST: LST[-1][LLL_L[ln]] += 1
            return None
        if code is c_search:
            if ln not in SRCH_L: return mon.DISABLE
            if not NST: return None
            NST[-1][SRCH_L[ln]] += 1
            if ln == 296: after_sort(sys._getframe(1))
            elif ln == 302: at302(sys._getframe(1))
            return None
        return mon.DISABLE
    def start(code, off):
        if code is c_gso:
            if LST: LST[-1]['gso'] += 1
        elif code is c_inP:
            if NST: NST[-1]['inP'] += 1
        elif code is c_key:
            if NST: NST[-1]['key'] += 1
        return None
    mon.register_callback(TID, mon.events.LINE, line); mon.register_callback(TID, mon.events.PY_START, start)
    mon.set_local_events(TID, c_lll, mon.events.LINE); mon.set_local_events(TID, c_search, mon.events.LINE)
    for c in (c_gso, c_inP, c_key): mon.set_local_events(TID, c, mon.events.PY_START)

    def after_sort(f):
        assert f.f_code is c_search
        L = f.f_locals; ts = L['ts']; t0 = L['t0']; d = len(L['B'])
        cnt = [0, 0]
        class K:
            __slots__ = ('k',)
            def __init__(s, k): s.k = k
            def __lt__(s, o):
                cnt[0] += 1
                if s.k[0] == o.k[0]: cnt[1] += 1
                return s.k < o.k
        rs = sorted(range(L['tmin'], L['tmax'] + 1), key=lambda t: K((abs(t - t0), t)))
        assert rs == ts
        n = len(ts); br = Brd(d); t0n, t0d = fbits(t0)
        dif = [fbits(abs(t - t0)) for t in ts] or [(0, 0)]
        rec('sort|d=%d' % d, len_ts=n, sum_len_ts=n, Br=br, over_Br=int(n > br), sum_over_Br=int(n > br), cmp=cnt[0], sum_cmp=cnt[0],
            ties=cnt[1], sum_ties=cnt[1], k225_cmp_cap=br * lg(br + 1), over_k225_cap=int(cnt[0] > br * lg(br + 1)),
            t0_num=t0n, t0_den=t0d, dif_num=max(x for x, _ in dif), dif_den=max(y for _, y in dif),
            t_bits=max([bl(t) for t in ts] + [0]))
    def at302(f):
        L = f.f_locals; t = L['t']; last = L['last']; Jb = L['Jb']; d = len(L['B']); N = L['N']; j0 = L['j0']
        prods = [last[l] * Jb[l] for l in range(d)]; S = sum(prods); tS = t * S; pre = j0 + tS
        rec('L302|d=%d' % d, sum_exec=1, int_mul=d + 1, int_add=d + 1, mod=1, t_bits=bl(t), last_bits=max(bl(v) for v in last),
            Jb_bits=max(bl(v) for v in Jb), prod_bits=max(bl(v) for v in prods), S_bits=bl(S), tS_bits=bl(tS), pre_mod_bits=bl(pre),
            N_bits=bl(N), j0_bits=bl(j0))

    GT = []                                          # trace mode: open gso records
    def gtr(frame, ev, arg):
        co = frame.f_code
        if co is c_gso:
            GT.append(collections_counter()); return gloc
        if GT and co.co_filename == FRF: GT[-1][co.co_name] += 1
        return None
    def gloc(frame, ev, arg):
        if ev == 'return':
            c = GT.pop(); d = len(frame.f_locals['Bs'])
            key = 'gsoops|d=%d' % d
            rec(key, **{'min_' + k: v for k, v in c.items()}, **{'max_' + k: v for k, v in c.items()})
            rec(key + '|total', min_core=sum(c[k] for k in ('_add', '_sub', '_mul', '_div')),
                max_core=sum(c[k] for k in ('_add', '_sub', '_mul', '_div')))
        return gloc
    import collections
    collections_counter = collections.Counter

    _lll = lr7ip.lll
    @functools.wraps(_lll)
    def lll(G):
        c = dict(L111=0, L114=0, L116=0, L117=0, L119=0, gso=0); LST.append(c)
        old = sys.gettrace()
        if trace: sys.settrace(gtr)
        try: res = _lll(G)
        finally:
            if trace: sys.settrace(old)
            LST.pop()
        d = len(G); sw = res[3]; it = c['L117']
        rec('lll|d=%d' % d, swaps=sw, sum_swaps=sw, iters=it, sum_iters=it, gso=c['gso'], sum_gso=c['gso'], sum_round=c['L114'],
            sum_sizered=c['L116'], sum_gso_init=c['L111'], sum_gso_after_update=c['L116'], sum_gso_after_swap=c['L119'],
            gso_identity_bad=int(c['gso'] != c['L111'] + c['L116'] + c['L119']), sum_gso_identity_bad=int(c['gso'] != c['L111'] + c['L116'] + c['L119']),
            iters_over_2sw_d_1=int(it > 2 * sw + d - 1), sum_iters_over_2sw_d_1=int(it > 2 * sw + d - 1),
            gso_over_k225=int(c['gso'] > (2 * sw + d) * d + 1), sum_gso_over_k225=int(c['gso'] > (2 * sw + d) * d + 1),
            max_gso_per_iter_x1000=(1000 * (c['gso'] - 1)) // it if it else 0)
        return res
    lr7ip.lll = lll
    _search = lr7ip.search
    @functools.wraps(_search)
    def search(v0, j0, B, Jb, lo, hi, N, st, depth=1):
        c = dict(L193=0, L218=0, L285=0, L296=0, L302=0, inP=0, key=0); NST.append(c)
        try: res = _search(v0, j0, B, Jb, lo, hi, N, st, depth)
        finally: NST.pop()
        d = len(B); nV = math.comb(6, d) * 2 ** d if d >= 2 else 0
        rec('node|d=%d' % d, sum_nodes=1, inP_L218=c['L218'], sum_inP_L218=c['L218'], nV_cap=nV, over_nV=int(c['L218'] > nV),
            inP_L285=c['L285'], sum_inP_L285=c['L285'], inP_identity_bad=int(c['inP'] != c['L218'] + c['L285']),
            sum_inP_identity_bad=int(c['inP'] != c['L218'] + c['L285']), L193=c['L193'], sum_L193=c['L193'],
            sorts=c['L296'], sum_sorts=c['L296'], keys=c['key'], sum_keys=c['key'], L302=c['L302'], sum_L302=c['L302'],
            depth=depth)
        return res
    lr7ip.search = search
    return R
