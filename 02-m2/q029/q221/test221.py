"""PT019-Q221 (Hesper, A03) test221.py -- Q220-A00 sec. 4: dim 5 per-site C_ok directed TEST on the G6 TEST candidate
cl7chain_v6-lr7 (loader q218/swap218.py, unchanged; no frozen or Q218 file is edited -- all instrumentation is by wrappers /
sys.settrace in this process only).  WEB OFF, stdlib only, assertions ON:  python3.12 -I -B -u test221.py [N]
Inputs: the 30 u of the Q218 run132 'dir 5 130 30 dir5 600' job (q218/runs/h1/r/dir5.tsv, SHA pinned), each driven from the
ORIGINAL dispatch entry dispatch7.dispatch7(u).  Per call (stdout, deterministic; wall times on stderr only):
  dim / route / how, LR7 solve calls + status + m + tried + nodes, (A, x) at the table exit, certificate (a, D), closed, eq,
  C_ok per site (file:line of the acceptance; each C_ok re-evaluated on the ACTUAL arguments with counting integers -> mul/mod/sub/cmp),
  dispatch7:56 minsafe (counted apart, op counts on the actual arguments) + the L57 equality flag 7*m == D (counted apart),
  lr7ip solver box checks (L193 d=0 leaf, L196 inP polytope test, L203 zero-row test, L207 d=1 assert, L325 final box) and
  congruence checks (L325 second conjunct, L159 lambda_basis closure assert), each with exact comparison counts (short-circuit
  semantics simulated on the frame locals at the line event), family_prep calls and plane7._CACHE size (must be 0 / 0),
  comparison with the Q218 h1 certificate (dir5.tsv a, D) and the Q218 h1 table-exit row (dir5.r7.tsv u, A, x, a, D)."""
import sys, os, hashlib, collections, time, ast
R = '/tmp/pt019a/02-m2/q029'; Q218 = R + '/q218'
sys.path.insert(0, Q218)
import swap218
G, U2 = swap218.setup(banner=False)
import dispatch7 as DP, plane7 as P7, d4cl7 as D4, lr7bind6 as LB, threefcl7 as T
LIP = LB.lr7ip
assert sys.flags.optimize == 0 and sys.flags.isolated == 1, 'run with python3.12 -I (assertions on, no -O)'
try:
    assert False; ASSERTS = False
except AssertionError: ASSERTS = True
assert ASSERTS
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def h16(s): return hashlib.sha256(str(s).encode()).hexdigest()[:16]
IN_TSV = Q218 + '/runs/h1/r/dir5.tsv'; IN_R7 = Q218 + '/runs/h1/r/dir5.r7.tsv'
PIN = {IN_TSV: 'd8d999007a7ea1806e917626f95db08ec160fd9616cad92584476c5819fe8d60', IN_R7: '4adc0b1af22038161543174543ab3a0ebb70fe91494bc0c9f79a9e96b16d7d4d'}
print('config cl7chain_v6-lr7 | python %s | flags isolated=%d optimize=%d asserts=%s | d4cl7 %s | lr7bind6 %s | lr7ip %s | plane7 %s | dispatch7 %s' % (
    sys.version.split()[0], sys.flags.isolated, sys.flags.optimize, ASSERTS,
    *(sha(m.__file__)[:16] for m in (D4, LB, LIP, P7, DP))))
print('inputs %s sha %s | %s sha %s' % (os.path.relpath(IN_TSV, R), sha(IN_TSV)[:16], os.path.relpath(IN_R7, R), sha(IN_R7)[:16]))

# ---- counting integer (same class as q218/test218.py C)
class C(int):
    N = {'mul': 0, 'mod': 0, 'sub': 0, 'add': 0, 'cmp': 0, 'eq': 0, 'floordiv': 0}
    def _r(k, f):
        def g(s, o): C.N[k] += 1; return C(f(int(s), int(o)))
        return g
    def _c(k, f):
        def g(s, o): C.N[k] += 1; return f(int(s), int(o))
        return g
    __mul__ = _r('mul', lambda a, b: a * b); __rmul__ = _r('mul', lambda a, b: b * a)
    __mod__ = _r('mod', lambda a, b: a % b); __rmod__ = _r('mod', lambda a, b: b % a)
    __sub__ = _r('sub', lambda a, b: a - b); __rsub__ = _r('sub', lambda a, b: b - a)
    __add__ = _r('add', lambda a, b: a + b); __radd__ = _r('add', lambda a, b: b + a)
    __floordiv__ = _r('floordiv', lambda a, b: a // b)
    __neg__ = lambda s: C(-int(s))
    __lt__ = _c('cmp', lambda a, b: a < b); __le__ = _c('cmp', lambda a, b: a <= b)
    __gt__ = _c('cmp', lambda a, b: a > b); __ge__ = _c('cmp', lambda a, b: a >= b)
    __eq__ = _c('eq', lambda a, b: a == b); __ne__ = _c('eq', lambda a, b: a != b)
    __hash__ = int.__hash__
def cnt(f):
    for k in C.N: C.N[k] = 0
    v = f(); return v, tuple((k, n) for k, n in C.N.items() if n)
def opstr(t): return '/'.join('%s %d' % kv for kv in t)

# ---- per-call state
S = {}
def reset():
    S.clear(); S.update(cok=[], minsafe=[], solve=[], fp=0, exit=[], box=collections.Counter(), boxcmp=collections.Counter(),
                        cong=collections.Counter(), congops=collections.Counter(), unknown_line=collections.Counter())
reset()
def _site(f): return '%s:%d' % (os.path.basename(f.f_code.co_filename), f.f_lineno)

_ok = D4.ok
def ok_counted(u, a, D):                      # d4cl7.ok at every caller (d4cl7 L32, threefcl7 L57, dispatch7 L55, g2cl7_v4 L124 ...)
    k = _site(sys._getframe(1)); r = _ok(u, a, D)
    _, n = cnt(lambda: _ok([C(v) for v in u], C(a), C(D))); S['cok'].append((k, r, n)); return r
D4.ok = ok_counted
_acc = LIP.accept
def acc_counted(u, a, D, n=7):                # lr7ip.accept (solve L330)
    k = _site(sys._getframe(1)); r = _acc(u, a, D, n)
    _, m = cnt(lambda: _acc([C(v) for v in u], C(a), C(D), C(n))); S['cok'].append((k, r, m)); return r
LIP.accept = acc_counted
_ms = DP.minsafe
def minsafe_counted(u, a, D):                 # dispatch7 L56 (min remainder) -- counted apart from C_ok
    k = _site(sys._getframe(1)); r = _ms(u, a, D)
    _, n = cnt(lambda: _ms([C(v) for v in u], C(a), C(D))); S['minsafe'].append((k, r, n)); return r
DP.minsafe = minsafe_counted
_fp = P7.family_prep
def family_prep(A):
    S['fp'] += 1; return _fp(A)
P7.family_prep = family_prep
_solve = LIP.solve
def solve_counted(u, *a, **k):
    r = _solve(u, *a, **k); S['solve'].append(r); return r
LIP.solve = solve_counted

def line_of(path, pat, exact=False):
    L = open(path).read().split('\n'); i = [k for k, l in enumerate(L) if (l.strip() == pat if exact else pat in l)]; assert len(i) == 1, (pat, i); return i[0] + 1
LBF = os.path.realpath(LB.__file__); LIPF = os.path.realpath(LIP.__file__)
L37 = line_of(LBF, 'assert 0 < a < D and all(7 * min(')
L37EXPR = open(LBF).read().split('\n')[L37 - 1].strip()[len('assert '):]
L159 = line_of(LIPF, 'assert all(x == 0 for x in R) and Rj % N == 0')
L193 = line_of(LIPF, 'return (j0, v0) if all(lo <= x <= hi for x in v0) else None')
L196 = line_of(LIPF, 'inP = lambda c: all(lov[i] <= sum(rows[i][l] * c[l] for l in range(d)) <= hiv[i] for i in range(6))')
L203 = line_of(LIPF, 'elif not (lov[i] <= 0 <= hiv[i]): return None')
L207 = line_of(LIPF, 'assert all(lo <= x <= hi for x in z)', exact=True)
L325 = line_of(LIPF, 'assert all(lo <= x <= hi for x in z) and all((j * w[i] - z[i]) % N == 0 for i in range(6))')
L330 = line_of(LIPF, "assert accept(us, a, D, n), 'certificate rejected'")
assert (L37, L159, L193, L196, L203, L207, L325, L330) == (37, 159, 193, 196, 203, 207, 325, 330), (L37, L159, L193, L196, L203, L207, L325, L330)
def boxcmp(vals, lo, hi):                     # all(lo <= x <= hi for x in vals): exact comparisons, short-circuit; returns (cmps, result)
    c = 0
    for x in vals:
        c += 1
        if not lo <= x: return c, False
        c += 1
        if not x <= hi: return c, False
    return c, True

def make_local(code):
    last = [None]
    def lt(frame, ev, arg):
        if ev != 'line': return lt
        ln = frame.f_lineno
        if ln == last[0]: return lt              # same line re-entered without another line in between (not a new execution)
        last[0] = ln; nm = frame.f_code.co_name; L = frame.f_locals
        if code == 'LB' and nm == 'lr7_read' and ln == L37:
            v, n = cnt(lambda: eval(L37EXPR, {'all': all, 'min': min, 'a': C(L['a']), 'D': C(L['D']), 'uu': [C(t) for t in L['uu']]}))
            S['cok'].append(('lr7bind6.py:%d' % L37, v, n))
        elif code == 'LIP' and nm == 'search' and ln == L193:
            c, ok = boxcmp(L['v0'], L['lo'], L['hi']); S['box']['lr7ip.py:%d d=0 leaf' % L193] += 1; S['boxcmp']['lr7ip.py:%d d=0 leaf' % L193] += c
        elif code == 'LIP' and nm == 'search' and ln == L203:
            i = L['i']; c = 1 + (L['lov'][i] <= 0); S['box']['lr7ip.py:%d d=1 zero row' % L203] += 1; S['boxcmp']['lr7ip.py:%d d=1 zero row' % L203] += c
        elif code == 'LIP' and nm == 'search' and ln == L207:
            c, ok = boxcmp(L['z'], L['lo'], L['hi']); S['box']['lr7ip.py:%d d=1 assert' % L207] += 1; S['boxcmp']['lr7ip.py:%d d=1 assert' % L207] += c
        elif code == 'LIP' and nm == 'solve' and ln == L325:
            z, lo, hi, j, w, N = L['z'], L['lo'], L['hi'], L['j'], L['w'], L['N']
            c, ok = boxcmp(z, lo, hi); S['box']['lr7ip.py:%d final box' % L325] += 1; S['boxcmp']['lr7ip.py:%d final box' % L325] += c
            if ok:
                _, n = cnt(lambda: all((C(j) * C(w[i]) - C(z[i])) % C(N) == 0 for i in range(6)))
                S['cong']['lr7ip.py:%d congruence' % L325] += 1
                for k, m in n: S['congops']['lr7ip.py:%d congruence %s' % (L325, k)] += m
        elif code == 'LIP' and nm == 'lambda_basis' and ln == L159:
            R_, Rj, N = L['R'], L['Rj'], L['N']
            _, n = cnt(lambda: all(C(x) == 0 for x in R_) and C(Rj) % C(N) == 0)
            S['cong']['lr7ip.py:%d lambda_basis closure' % L159] += 1
            for k, m in n: S['congops']['lr7ip.py:%d lambda_basis closure %s' % (L159, k)] += m
        return lt
    return lt
def gtrace(frame, ev, arg):
    if ev != 'call': return None
    f = frame.f_code.co_filename
    if f == LBF: return make_local('LB')
    if f == LIPF:
        if frame.f_code.co_name == '<lambda>' and frame.f_code.co_firstlineno == L196:
            L = frame.f_locals; c_, d = L['c'], L['d']; cm = 0
            for i in range(6):
                s = sum(L['rows'][i][l] * c_[l] for l in range(d)); cm += 1
                if not L['lov'][i] <= s: break
                cm += 1
                if not s <= L['hiv'][i]: break
            S['box']['lr7ip.py:%d inP' % L196] += 1; S['boxcmp']['lr7ip.py:%d inP' % L196] += cm
            return None
        return make_local('LIP')
    return None
_lr = LB.lr7_read
def lr7_read_traced(A, x, u=None):            # d4cl7.witness looks LB.lr7_read up at run time; trace is on only inside this call
    S['exit'].append(([tuple(r) for r in A], tuple(x), list(u) if u is not None else None))
    sys.settrace(gtrace)
    try: return _lr(A, x, u)
    finally: sys.settrace(None)
LB.lr7_read = lr7_read_traced

def load_q218():
    assert sha(IN_TSV) == PIN[IN_TSV] and sha(IN_R7) == PIN[IN_R7], 'Q218 h1 dir5 outputs changed'
    L = [l.rstrip('\n').split('\t') for l in open(IN_TSV)]; hd = L[0]; rows = [dict(zip(hd, c)) for c in L[1:] if len(c) > 1]
    R7 = [l.rstrip('\n').split('\t') for l in open(IN_R7)][1:]
    R7 = [(ast.literal_eval(c[0]), [tuple(t) for t in ast.literal_eval(c[1])], tuple(ast.literal_eval(c[2])), int(c[3]), int(c[4])) for c in R7 if len(c) == 5]
    return rows, R7

def main(nmax):
    rows, R7 = load_q218(); assert len(rows) == 30 and len(R7) == 30
    agg = collections.Counter(); full = 0; same_cert = 0; same_row = 0; n = 0
    for idx, (row, r7) in enumerate(zip(rows, R7)):
        if idx >= nmax: break
        u = ast.literal_eval(row['u']); assert r7[0] == u
        reset(); P7._CACHE.clear(); t0 = time.perf_counter()
        r = DP.dispatch7(u)
        sys.stderr.write('TIME call %d dispatch7 %.4f s\n' % (idx + 1, time.perf_counter() - t0))
        _, eqops = cnt(lambda: C(7) * C(_ms(u, r['a'], r['D'])) == C(r['D']))      # dispatch7 L57 equality flag 7*m == D_
        a, D = r['a'], r['D']; closed = _ok(u, a, D); sites = collections.Counter(k for k, _, _ in S['cok'])
        cokops = collections.Counter(n_ for _, _, n_ in S['cok'])
        sv = S['solve']; st = sv[0] if sv else None
        exit_ = S['exit'][0] if S['exit'] else None
        q_cert = (int(row['a']), int(row['D'])); s_cert = (q_cert == (a, D)); same_cert += s_cert
        s_row = (exit_ is not None and (exit_[2], exit_[0], exit_[1], a, D) == r7); same_row += s_row
        exp5 = {'lr7ip.py:330', 'lr7bind6.py:37', 'd4cl7.py:32', 'threefcl7.py:57', 'dispatch7.py:55'}
        good = (r['dim'] == 5 and r['how'] == 'table' and len(sv) == 1 and st['status'] == 'OK' and len(S['exit']) == 1
                and set(sites) == exp5 and all(v == 1 for v in sites.values()) and all(ok_ for _, ok_, _ in S['cok']) and closed
                and len(S['minsafe']) == 1 and S['minsafe'][0][0] == 'dispatch7.py:56' and S['fp'] == 0 and len(P7._CACHE) == 0
                and cokops == collections.Counter({(('mul', 18), ('mod', 12), ('sub', 6), ('cmp', 14)): 5}))
        full += good; n += 1
        for k, v in sites.items(): agg['C_ok ' + k] += v
        for k, v in S['box'].items(): agg['box ' + k] += v
        for k, v in S['boxcmp'].items(): agg['box cmp ' + k] += v
        for k, v in S['cong'].items(): agg['cong ' + k] += v
        for k, v in S['congops'].items(): agg['cong ops ' + k] += v
        agg['minsafe dispatch7.py:56'] += len(S['minsafe']); agg['lr7 solve calls'] += len(sv); agg['family_prep'] += S['fp']
        print('== call %02d u=%s dim %d route %s how %s | table exit (A, x) A sha %s x=%s | LR7 solve calls %d status %s m=%s tried=%s nodes(d1..6)=%s width=%s'
              % (idx + 1, u, r['dim'], r['route'], r['how'], h16(exit_[0]) if exit_ else None, exit_[1] if exit_ else None, len(sv),
                 st['status'] if st else None, st.get('m') if st else None, st.get('tried') if st else None,
                 st['stats'].nodes[1:7] if st else None, st.get('width') if st else None))
        print('   cert a/D=%d/%d closed %s eq %s | Q218 h1 cert %d/%d same %s | Q218 h1 r7 row (u, A, x, a, D) same %s' % (
            a, D, closed, r['eq'], q_cert[0], q_cert[1], s_cert, s_row))
        print('   C_ok %d: %s' % (len(S['cok']), ', '.join('%s %d' % kv for kv in sorted(sites.items()))))
        for k, ok_, n_ in S['cok']: print('     C_ok site %s -> %s ops %s' % (k, ok_, opstr(n_)))
        for k, m, n_ in S['minsafe']: print('   minsafe (apart from C_ok) %s -> m=%d ops %s | L57 eq flag 7*m == D ops %s -> %s' % (k, m, opstr(n_), opstr(eqops), r['eq']))
        print('   solver box checks: %s' % ', '.join('%s %d (cmp %d)' % (k, v, S['boxcmp'][k]) for k, v in sorted(S['box'].items())))
        print('   congruence checks: %s | ops %s' % (', '.join('%s %d' % kv for kv in sorted(S['cong'].items())),
                                                    ', '.join('%s %d' % kv for kv in sorted(S['congops'].items()))))
        print('   family_prep %d plane7._CACHE %d | full receipt (dim 5, LR7, 5 sites x1 each 18/12/6/14, closed, dispatch7:56 apart, family_prep 0): %s'
              % (S['fp'], len(P7._CACHE), good))
    print('== SUMMARY calls %d | full receipts %d/%d | cert same as Q218 h1 %d/%d | table-exit row (u, A, x, a, D) same as Q218 h1 %d/%d' % (
        n, full, n, same_cert, n, same_row, n))
    for k in sorted(agg): print('   total %s %d' % (k, agg[k]))

if __name__ == '__main__':
    main(int(sys.argv[1]) if len(sys.argv) > 1 else 30)
