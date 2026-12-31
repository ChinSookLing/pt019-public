"""PT019-Q235 (Hesper, A03) k235.py -- B5/B7 per-call gso count table for chain6_v10.py 33ab17e7 (Q234-A00 sec. 4).  TEST.
usage: python3.12 -I -B k235.py REPO > k235.out      (REPO = clone root of pt019-archive; WEB OFF; single lane; ~ tens of seconds)

What it does (read-only on every frozen file; nothing is edited):
  1. Reads chain6_v10.py (SHA asserted), takes the ORIGINAL text of L181 (dot) and L401-441 (gso, signed_conditions, lll34,
     rel_valid) and compiles it with blank-line padding so that every code object keeps its original line numbers; execs it in a
     clean namespace with F = fractions.Fraction, floor, gcd, M = frozen m2_first (ef21a943, Q101-PKG frozen/q052 = FPIN of v10).
  2. Lists every caller of gso in the whole file by AST (call sites of the name 'gso').
  3. Replays the B5 gso-bearing part of fail_check L448-466 on the REAL fail_check inputs x recorded by the Q223 coverage run of
     the Q178 commands (q223/cov/{chain6,chain6b}.fchk.tsv where=chain, zr7.fchk.tsv where=stress), Mrel = frozen
     zrd4.relation_basis(x) (175ab6d4) exactly as chain6_v10.relation_basis L344, in source order:
        S,Lv = signed_conditions(Mrel)  [L450] ; rel_valid(Mrel,x) [L452] ; Bs,sw = lll34(x) [L456] ; signed_conditions(Bs) [L456] ;
        S2 and Lv2 and rel_valid(Bs,x) [L459, short-circuit as in source]
     and checks rel, S, Lv, s_swaps, s_ok, same_basis against the recorded row (replay == chain record).
  4. Counts, per gso call, every Python-level call into fractions.py (sys.setprofile, attributed to the innermost tagged frame:
     gso / signed_conditions / rel_valid / lll34) and every math.gcd C call made from fractions.py; Fraction.__new__ is split
     into int-1arg, Rational-copy-1arg (the L407 F(F) copy) and 2-arg.  Integer (int) primitives are C-level and are not seen;
     they are given by the source formula only.
  5. Checks the per-gso counts against the closed formulas in (m, n) = (rows, ambient dim) and prints the per-site table.
B7 (L541) runs lll34(x) only; its per-call structure is the same function, so the replay of lll34 here covers it as a function;
its chain-level call numbers are read from the archived Q230 probe JSON (q230/runs/h1,h2/c6/chain6s.json), checked h1 == h2."""
import sys, os, ast, json, hashlib, collections, fractions, math
from fractions import Fraction
REPO = os.path.realpath(sys.argv[1]); Q = REPO + '/02-m2/q029'
assert sys.flags.optimize == 0, 'assertions must be on'
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
V10 = Q + '/q178/chain6_v10.py'; V10SHA = '33ab17e79e666543dcdce9a5928b38540bc546a7b74b5d80d7006d7f38bf7f60'
FROZ = Q + '/q101/PT019-Q101-PKG/frozen/q052'
PIN = {'m2_first.py': 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39',
       'zrd4.py': '175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011',
       'chain6.py': '53a9bfe5f5f84002ddd18441003223fac82f84d6566487e05f00cbe675cf5c53',
       'umn.py': 'e1e0daeb2468f9c9a7883f45d655673ffde4a130138e48f330ef895d7c9e03c0'}
assert sha(V10) == V10SHA
for f, h in PIN.items(): assert sha(FROZ + '/' + f) == h, f
sys.path.insert(0, FROZ)
import m2_first as M, zrd4 as Z
assert Z.M is M
print('== inputs')
print('  python %s  fractions %s' % (sys.version.split()[0], sha(fractions.__file__)[:16]))
print('  chain6_v10.py %s ; m2_first %s ; zrd4 %s' % (V10SHA[:16], PIN['m2_first.py'][:16], PIN['zrd4.py'][:16]))

# ---------------- 1. original text, original line numbers
src = open(V10).read().split('\n')
def seg(a, b): return src[a - 1:b]
assert seg(181, 181)[0].startswith('def dot(') and seg(401, 401)[0].startswith('def gso(') and seg(411, 411)[0].startswith('def signed_conditions(')
assert seg(421, 421)[0].startswith('def lll34(') and seg(435, 435)[0].startswith('def rel_valid(') and seg(441, 441)[0].lstrip().startswith('return det ==')
assert seg(442, 442)[0] == '' and seg(443, 443)[0].startswith('def bound_ok(')
text = '\n' * 180 + seg(181, 181)[0] + '\n' * (401 - 181) + '\n'.join(seg(401, 441)) + '\n'
for a, b in ((181, 181), (401, 409), (411, 419), (421, 433), (435, 441)):
    print('  L%d-%d sha16 %s' % (a, b, hashlib.sha256('\n'.join(seg(a, b)).encode()).hexdigest()[:16]))
NS = dict(F=Fraction, floor=math.floor, gcd=math.gcd, M=M, __name__='chain6_v10_k235')
exec(compile(text, V10, 'exec'), NS)
assert NS['gso'].__code__.co_firstlineno == 401 and NS['lll34'].__code__.co_firstlineno == 421

# ---------------- 2. every caller of gso in the file (AST)
tree = ast.parse(open(V10).read())
callers = []
for fn in ast.walk(tree):
    if isinstance(fn, ast.FunctionDef):
        for nd in ast.walk(fn):
            if isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name) and nd.func.id == 'gso':
                callers.append((fn.name, nd.lineno))
print('== gso call sites in chain6_v10.py (AST, all functions): %s' % ', '.join('%s:L%d' % c for c in sorted(callers, key=lambda c: c[1])))
users = collections.defaultdict(list)
for fn in ast.walk(tree):
    if isinstance(fn, ast.FunctionDef):
        for nd in ast.walk(fn):
            if isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name) and nd.func.id in ('signed_conditions', 'rel_valid', 'lll34'):
                users[nd.func.id].append('%s:L%d' % (fn.name, nd.lineno))
for k in ('signed_conditions', 'rel_valid', 'lll34'): print('  callers of %s: %s' % (k, ', '.join(sorted(set(users[k]), key=lambda s: int(s.split(':L')[1])))))

# ---------------- 3/4. profiler with tag stack
FRF = fractions.__file__; GCD = math.gcd
TAG = ['-']; CNT = collections.Counter()
def prof(frame, ev, arg):
    if ev == 'call':
        co = frame.f_code
        if co.co_filename != FRF: return
        nm = co.co_name
        if nm == '__new__':
            loc = frame.f_locals; num = loc.get('numerator'); den = loc.get('denominator')
            nm = '__new__/2arg' if den is not None else ('__new__/int' if type(num) is int else ('__new__/copy' if isinstance(num, Fraction) else '__new__/other'))
        CNT[(TAG[-1], nm)] += 1
    elif ev == 'c_call' and arg is GCD and frame.f_code.co_filename == FRF:
        CNT[(TAG[-1], 'gcd')] += 1

def tagged(name, fn):
    def w(*a, **k):
        TAG.append(name)
        try: return fn(*a, **k)
        finally: TAG.pop()
    return w
orig = {k: NS[k] for k in ('gso', 'signed_conditions', 'rel_valid', 'lll34')}
GSOREC = []                                   # (caller function, caller line, m, n, counts dict)
def gso_w(Bs):
    f = sys._getframe(1); site = (f.f_code.co_name, f.f_lineno)
    before = {k: v for k, v in CNT.items() if k[0] == 'gso'}
    TAG.append('gso')
    try: r = orig['gso'](Bs)
    finally: TAG.pop()
    d = {k[1]: v - before.get(k, 0) for k, v in CNT.items() if k[0] == 'gso' and v - before.get(k, 0)}
    GSOREC.append((site[0], site[1], len(Bs), len(Bs[0]), d)); return r
NS['gso'] = gso_w
for k in ('signed_conditions', 'rel_valid', 'lll34'): NS[k] = tagged(k, orig[k])

def formula(m, n):                            # per gso call, (m rows, n columns), from the source text L403-408
    P = m * (m - 1) // 2
    return {'__new__/int': m + m * n + P * (n + 1) + m, '__new__/copy': P, '_mul': 2 * n * P + m * n, '_add': n * P + m * n,
            '_sub': n * P, '_div': P, '__bool__': P}

def rows(fn, where):
    out = []
    for ln in open(fn):
        c = ln.rstrip('\n').split('\t')
        if c[2] != where: continue
        keys = ['where', 'r', 'L', 'h', 'n2', 'rel', 'S', 'Lv', 'bound', 'l2', 'drop', 's_ok', 's_swaps', 's_close', 's_h', 's_bound', 'same_b1', 'same_basis', 'zfail_ok']
        rec = dict(zip(keys, c[2:])); rec['x'] = [int(v) for v in c[1].split(',')]; out.append(rec)
    return out

INV = []                                      # per fail_check invocation summary
def replay(tag, rec):
    x = rec['x']; r = len(x); assert int(rec['r']) == r
    Mrel = [list(b) for b in Z.relation_basis(list(x))]          # = chain6_v10.relation_basis L344 (r in 3, 4)
    n0 = len(GSOREC); sys.setprofile(prof)
    try:
        S, Lv = NS['signed_conditions'](Mrel)                   # L450
        rel = int(NS['rel_valid'](Mrel, x))                     # L452
        Bs, sw = NS['lll34'](x)                                 # L456
        S2, Lv2 = NS['signed_conditions'](Bs)                   # L456
        s_ok = int(S2 and Lv2 and NS['rel_valid'](Bs, x))       # L459 (short-circuit as in the source)
    finally: sys.setprofile(None)
    assert (rel, int(S), int(Lv), sw, s_ok, int(Bs == Mrel)) == tuple(int(rec[k]) for k in ('rel', 'S', 'Lv', 's_swaps', 's_ok', 'same_basis')), ('replay != record', tag, x)
    g = GSOREC[n0:]; by = collections.Counter((s[0], s[1]) for s in g)
    m = r - 1; L428 = by[('lll34', 428)]; L430 = by[('lll34', 430)]
    a_it = 2 * L430 - L428 if m == 3 else L430; b_it = L428 - L430 if m == 3 else 0     # iterations at k=1 / k=2
    INV.append(dict(tag=tag, m=m, n=r, sw=sw, sc=by[('signed_conditions', 414)], rv=by[('rel_valid', 439)], L428=L428, L430=L430,
                    tot=len(g), a=a_it, b=b_it, S2Lv2=int(S2 and Lv2)))

SRC = [('chain6', Q + '/q223/cov/chain6.fchk.tsv', 'chain'), ('chain6b', Q + '/q223/cov/chain6b.fchk.tsv', 'chain'),
       ('zr7', Q + '/q223/cov/zr7.fchk.tsv', 'stress')]
print('== replay inputs (Q223 coverage run of the Q178 commands; fchk tsv = one row per fail_check invocation)')
for tag, fn, where in SRC:
    rr = rows(fn, where); print('  %-8s %s  sha16 %s  rows %d (where=%s)' % (tag, os.path.relpath(fn, REPO), sha(fn)[:16], len(rr), where))
    for rec in rr: replay(tag, rec)
print('  replay == record (rel, S, Lv, s_swaps, s_ok, same_basis): %d / %d invocations' % (len(INV), len(INV)))

# ---------------- 5a. per-gso counts vs formula
print('== per gso call: measured fractions.py calls vs source formula (m rows, n = m+1 columns, P = C(m,2))')
bad = 0; seen = collections.defaultdict(collections.Counter); gcdmax = collections.Counter(); gcdmin = {}
for fn_, ln_, m, n, d in GSOREC:
    f = formula(m, n)
    for k, v in f.items():
        if d.get(k, 0) != v: bad += 1
    for k in d: seen[(m, n)][k] = max(seen[(m, n)][k], d[k])
    gcdmax[(m, n)] = max(gcdmax[(m, n)], d.get('gcd', 0)); gcdmin[(m, n)] = min(gcdmin.get((m, n), 10 ** 9), d.get('gcd', 0))
print('  gso calls replayed: %d ; formula mismatches: %d' % (len(GSOREC), bad))
for (m, n) in sorted(seen):
    f = formula(m, n); P = m * (m - 1) // 2
    print('  m=%d n=%d P=%d  formula: %s' % (m, n, P, ' '.join('%s=%d' % kv for kv in sorted(f.items()))))
    print('            measured max: %s ; gcd per call min/max %d/%d' % (' '.join('%s=%d' % kv for kv in sorted(seen[(m, n)].items())), gcdmin[(m, n)], gcdmax[(m, n)]))
    core = f['_add'] + f['_sub'] + f['_mul'] + f['_div']
    print('            core ops (_add+_sub+_mul+_div) = P(4n+1)+2mn = %d ; constructions int %d + copy(D1) %d ; __bool__(D2) %d' % (core, f['__new__/int'], f['__new__/copy'], f['__bool__']))

# ---------------- 5b. site-own (non-gso) fractions calls per invocation
print('== site-own fractions.py calls (outside gso), summed over the replay, by site and m')
own = collections.defaultdict(collections.Counter)
for (t, nm), v in CNT.items():
    if t in ('signed_conditions', 'rel_valid', 'lll34'): own[t][nm] += v
for t in ('signed_conditions', 'rel_valid', 'lll34'):
    print('  %-17s %s' % (t, ' '.join('%s=%d' % kv for kv in sorted(own[t].items()))))

# ---------------- 5c. per-invocation table
print('== B5 per fail_check invocation: gso calls by site (measured), and lll34 structure')
for tag in ('chain6', 'chain6b', 'zr7'):
    for m in (3, 2):
        I = [v for v in INV if v['tag'] == tag and v['m'] == m]
        if not I: continue
        chk = all(v['L428'] == (v['a'] + 2 * v['b'] if m == 3 else v['a']) and v['L430'] == v['a'] + v['b'] and v['sw'] == v['a'] - 1 + (0 if m == 3 else 0) for v in I)
        f2 = all((v['L428'] + v['L430']) == (2 * v['a'] + 3 * v['b'] if m == 3 else 2 * (v['sw'] + 1)) for v in I)
        f3 = all(v['b'] >= 1 for v in I) if m == 3 else True
        ext = all(v['tot'] == v['sc'] + v['rv'] + v['L428'] + v['L430'] for v in I) and all(v['sc'] == 2 and v['rv'] == 1 + v['S2Lv2'] for v in I)
        P = m * (m - 1) // 2
        tot = sum(v['tot'] for v in I); mx = max(v['tot'] for v in I); lmx = max(v['L428'] + v['L430'] for v in I)
        print('  %-7s m=%d invocations %d: signed_conditions L414 %d, rel_valid L439 %d, lll34 L428 %d, L430 %d; gso total %d (max/inv %d; lll34 max %d); '
              'swaps sum %d max %d; checks: L428/L430 = iteration split %s, lll34 gso = %s %s, site sum %s; D1 copies = D2 bools = P*gso = %d'
              % (tag, m, len(I), sum(v['sc'] for v in I), sum(v['rv'] for v in I), sum(v['L428'] for v in I), sum(v['L430'] for v in I), tot, mx, lmx,
                 sum(v['sw'] for v in I), max(v['sw'] for v in I), chk, ('2a+3b' if m == 3 else '2(sw+1)'), f2 and f3, ext, P * tot))
# swap split for m=3: s2 = b-1 swaps at k=2, s1 = a-b swaps at k=1 ; gso(lll34) = 2 s1 + 5 s2 + 5
I3 = [v for v in INV if v['m'] == 3]
print('  m=3 swap split (all sources): gso(lll34) == 2*s1 + 5*s2 + 5 with s1 = a-b, s2 = b-1, s1+s2 = swaps : %s ; max s1 %d, max s2 %d'
      % (all(v['L428'] + v['L430'] == 2 * (v['a'] - v['b']) + 5 * (v['b'] - 1) + 5 and (v['a'] - v['b']) + (v['b'] - 1) == v['sw'] for v in I3),
         max(v['a'] - v['b'] for v in I3), max(v['b'] - 1 for v in I3)))

# ---------------- 5d. measured totals inside gso, by caller site and m (summed over all replayed invocations)
print('== measured totals inside gso by caller site (all sources): calls, core ops, int constructions, D1 copies, D2 bools, gcd')
agg = collections.defaultdict(collections.Counter)
for fn_, ln_, m, n, d in GSOREC:
    a = agg[(fn_, ln_, m)]; a['calls'] += 1
    a['core'] += d.get('_add', 0) + d.get('_sub', 0) + d.get('_mul', 0) + d.get('_div', 0)
    a['cons_int'] += d.get('__new__/int', 0); a['D1'] += d.get('__new__/copy', 0); a['D2'] += d.get('__bool__', 0); a['gcd'] += d.get('gcd', 0)
for (fn_, ln_, m) in sorted(agg, key=lambda k: (k[2], k[1])):
    a = agg[(fn_, ln_, m)]
    print('  m=%d %s:L%d  calls %d  core %d  cons_int %d  D1 %d  D2 %d  gcd %d' % (m, fn_, ln_, a['calls'], a['core'], a['cons_int'], a['D1'], a['D2'], a['gcd']))

# ---------------- 6. B7 from the archived Q230 probe (CL6 chain6s, USE_ZR False)
print('== B7 (L541 lll34 only) from archived Q230 probe JSON (q230/runs/h{1,2}/c6/chain6s.json); B5 cross-check chain6.json')
for f in ('chain6s.json', 'chain6.json'):
    p1, p2 = Q + '/q230/runs/h1/c6/' + f, Q + '/q230/runs/h2/c6/' + f
    same = sha(p1) == sha(p2); d = json.load(open(p1))
    for k in sorted(d):
        if k.startswith('red|') and 'lll34' in k:
            v = d[k]; print('  %s (h1==h2 %s) %s: calls %d, gso sum %d (max/call %d), swaps sum %d (max %d)' % (f, same, k.split('|', 2)[2], v['n'], v['sum_gso_calls'], v['gso_calls'], v['sum_swaps'], v['swaps']))
    for k in sorted(d):
        if k.startswith('gso|') and 'chain6_v10.gso' in k:
            print('     %s: %d gso calls' % (k.split('|', 3)[3], d[k]['n']))
print('== done')
