"""PT019-Q124 (Hesper, A03) q124prof.py -- dynamic call graph + per-invocation loop audit of the frozen ZR/kernel code on the
CL6 (Q109 chain6_v6, frozen q052 tree) and CL7 (Q111 cl7chain, frozen q058 tree) natural runs, and on directed inputs.
TEST harness, sandbox only; frozen files are read, never edited, nothing in them is patched.
sys.monitoring (PROFILER tool id): PY_START counts every named function of the frozen scope exactly (genexpr / listcomp /
lambda code objects are DISABLEd); code outside the scope is DISABLEd at first sight. Audit targets get LOCAL LINE events
(only the listed lines; every other line is recorded once for coverage and then DISABLEd) and PY_RETURN. The callee frame
is read with sys._getframe. Events raised while the harness itself runs a check are ignored (BUSY flag).
Targets and the checked code-derived bounds (card PT019-Q124-A03 sec 3):
  m2_first.int_kernel L136 / g7.int_kernel L88  per row: T <= max(1, 2*bitlen(m_1)), m_1 = first pivot |.|; m_{k+2} < m_k/2
  zrd4.lagrange L65                              T <= 2 (or 3^floor((T-1)/2) < S_0), S_j = |b1|^2 at iteration j; 3 S_j < S_{j-2}
  zrd4.lll L50                                   swaps <= log_{4/3} phi0 (4^sw <= 3^sw phi0); iterations <= 2 sw + n - 1
  chain6.zr_readout L171/L187, chain6_v6.zr_readout L318/L334   cosets == 2^(r-1) with len(Mrel) == r-1; |cand| <= r^2+1
  f5int.v5 (return)                              5^k | x, 5 does not divide x/5^k; k <= log_5 x; <= 1 v5 call per F5int
  chain6_v6._chain L496 (CL6 only)               C3 binding: the frozen zrd4.chain_noscan lines L149-155 (read from the
                                                 frozen file, dedented, exec'd) on (b1, r, A_old, u) give the same A, x, r
                                                 as the local C3 L489-495; frozen L146 failure_ok asserted
usage: python3 -I q124prof.py cl6 ARG... OUT | cl7 chain|stress|edge SEED N OUT | direct SECONDS OUT"""
import sys, os, json, time, collections, io, contextlib, runpy, math, random, textwrap, itertools
from fractions import Fraction as F
sys.dont_write_bytecode = True
Q109 = '/workspace/work/pt019/q109'; RUN = Q109 + '/run'; CC = '/tmp/pt019a/02-m2/q029/q111/cl7chain'
F52 = os.path.realpath(RUN + '/frozen/q052'); F58 = os.path.realpath('/workspace/work/pt019/q029/q099/frozen/q058')
V6 = os.path.realpath(RUN + '/chain6_v6.py')
def scope(co):
    p = os.path.realpath(co.co_filename)
    for tag, d in (('q052', F52), ('q058', F58)):
        if p.startswith(d + os.sep): return tag, os.path.basename(p)[:-3]
    if os.path.basename(p) == 'f5int.py': return 'f5', 'f5int'
    if p == V6: return 'h', 'chain6_v6'
    return None
LINES = {('m2_first', 'int_kernel'): {136}, ('g7', 'int_kernel'): {88}, ('zrd4', 'lagrange'): {65}, ('zrd4', 'lll'): {50},
         ('chain6', 'zr_readout'): {171, 187}, ('chain6_v6', 'zr_readout'): {318, 334}, ('chain6_v6', '_chain'): {496},
         ('f5int', 'v5'): set(), ('f5int', 'F5int'): set()}
MON = sys.monitoring; TID = MON.PROFILER_ID; MON.use_tool_id(TID, 'q124mon'); E = MON.events
CALLS = collections.Counter(); COV = collections.defaultdict(set); INFO = {}; ST = {}; INV = []; BUSY = [False]
CHK = collections.Counter(); MAX = collections.defaultdict(int); F5STK = []; TGT = {}
def bl(x): return abs(int(x)).bit_length()
def n2(v): return sum(c * c for c in v)
def node(co):
    s = scope(co); return '%s:%s.%s' % (s[0], s[1], co.co_qualname.replace('.<locals>.', '.'))
def ps(code, off):
    if BUSY[0]: return
    s = scope(code)
    if s is None or code.co_name.startswith('<'): return MON.DISABLE
    nd = node(code); CALLS[nd] += 1; INFO.setdefault(nd, (code.co_filename, code.co_firstlineno))
    key = (s[1], code.co_qualname)
    if key not in LINES:
        return MON.DISABLE if s[0] == 'h' else None
    if code not in TGT:
        TGT[code] = key; MON.set_local_events(TID, code, E.LINE | E.PY_RETURN)
    fr = sys._getframe(1); a = fr.f_locals; st = dict(key=key, node=nd)
    if key[1] == 'int_kernel':
        st.update(rows=[list(r) for r in a['rows']], m=a['m'], piv=collections.defaultdict(list), au=0)
    elif key[1] == 'lagrange': st.update(S=[], inb=max(bl(c) for c in list(a['b1']) + list(a['b2'])))
    elif key[1] == 'lll': st.update(it=0, n=len(a['B']))
    elif key[1] == 'zr_readout': st.update(r=len(a['x']), nrel=len(a['Mrel']), cos=0, cand=0, xb=max(bl(c) for c in a['x']))
    elif key[1] == 'v5':
        st.update(x=a['x'])
        if F5STK: F5STK[-1] += 1
    elif key[1] == 'F5int': F5STK.append(0)
    ST[id(fr)] = st
def ln(code, line):
    if BUSY[0]: return
    key = TGT.get(code); nd = node(code); COV[nd].add(line)
    if key is None or line not in LINES[key]: return MON.DISABLE
    fr = sys._getframe(1); st = ST.get(id(fr))
    if st is None: return
    L = fr.f_locals; k = key[1]
    if k == 'int_kernel':
        A, U, r = L['A'], L['U'], L['r']; pc = L['piv_col'] if 'piv_col' in L else L['pc']; row = A[r]
        nz = [abs(row[c]) for c in range(pc, st['m']) if row[c]]; st['piv'][r].append(min(nz) if nz else 0)
        st['au'] = max(st['au'], max((bl(v) for M_ in (A, U) for rw in M_ for v in rw), default=0))
    elif k == 'lagrange': st['S'].append(n2(L['b1']))
    elif k == 'lll': st['it'] += 1
    elif k == 'zr_readout':
        if line in (171, 318): st['cos'] += 1
        else: st['cand'] = max(st['cand'], len(L['cand']))
    elif k == '_chain': c3check(L)
def c3check(L):
    BUSY[0] = True
    try:
        Z = sys.modules['zrd4']; r = L['r'] + 1; b1 = list(L['b1'])
        ok146, _ = Z.failure_ok(r, L['rho'], b1)
        src = open(Z.__file__).read().split('\n'); seg = textwrap.dedent('\n'.join(src[148:155]))
        ns = dict(gcd=math.gcd, M=Z.M, C=Z.C, b1=b1, r=r, A=[list(rw) for rw in L['A_old']], u=L['u'])
        try:
            exec(compile(seg, '<zrd4-L149-155>', 'exec'), ns); err = ''
        except AssertionError as e: err = 'assert'
        same = (not err and [list(rw) for rw in ns['A']] == [list(rw) for rw in L['A']] and list(ns['x']) == list(L['x'])
                and ns['r'] == L['r'])
        cg = 0
        for z in b1: cg = math.gcd(cg, z)
        INV.append(dict(f='C3bind', r=r, L146=int(ok146), seg_ok=int(not err), same=int(same), b1_prim=int(cg == 1),
                        c_eq_b1=int(list(L['c']) == b1), u=','.join(map(str, L['u']))))
        CHK['C3bind.total'] += 1; CHK['C3bind.same'] += same; CHK['C3bind.L146'] += ok146
    finally: BUSY[0] = False
def pr(code, off, ret):
    if BUSY[0]: return
    key = TGT.get(code)
    if key is None: return MON.DISABLE
    st = ST.pop(id(sys._getframe(1)), None)
    if st is None: return
    k = key[1]; rec = dict(f=st['node'])
    if k == 'int_kernel':
        okT = okH = True; Ts = []
        for r, p in sorted(st['piv'].items()):
            T = len(p); bnd = 1 if p[0] == 0 else 2 * bl(p[0]); Ts.append((T, bnd))
            okT &= T <= max(1, bnd); okH &= all(2 * p[j + 2] < p[j] for j in range(T - 2)) and all(p[j + 1] < p[j] for j in range(T - 1))
            MAX[st['node'] + '.T'] = max(MAX[st['node'] + '.T'], T)
        inb = max((bl(v) for rw in st['rows'] for v in rw), default=0); outb = max((bl(v) for z in ret for v in z), default=0)
        row0 = [abs(v) for v in st['rows'][0] if v] if st['rows'] else []
        rec.update(k=len(st['rows']), m=st['m'], T=';'.join('%d/%d' % t for t in Ts), okT=int(okT), okH=int(okH), inb=inb, outb=outb,
                   aub=st['au'], minb=bl(min(row0)) if row0 else 0, kerrows=len(ret))
        g = 'single' if len(st['rows']) == 1 else 'multi'
        CHK['%s.%s.n' % (st['node'], g)] += 1; CHK['%s.%s.okT' % (st['node'], g)] += okT; CHK['%s.%s.okH' % (st['node'], g)] += okH
        MAX['%s.%s.out-in' % (st['node'], g)] = max(MAX['%s.%s.out-in' % (st['node'], g)], outb - inb)
        MAX['%s.%s.au-in' % (st['node'], g)] = max(MAX['%s.%s.au-in' % (st['node'], g)], st['au'] - inb)
        MAX['%s.%s.inb' % (st['node'], g)] = max(MAX['%s.%s.inb' % (st['node'], g)], inb)
        if inb: MAX['%s.%s.out/in x1000' % (st['node'], g)] = max(MAX['%s.%s.out/in x1000' % (st['node'], g)], 1000 * outb // inb)
    elif k == 'lagrange':
        S = st['S']; T = len(S); kk = (T - 1) // 2; ok = T <= 2 or 3 ** kk < S[0]
        okS = all(3 * S[j] < S[j - 2] for j in range(2, T)) and all(S[j + 1] < S[j] for j in range(T - 1))
        bound = 2 * math.log(S[0], 3) + 2 if S[0] > 1 else 2
        rec.update(T=T, S0b=bl(S[0]), inb=st['inb'], bound='%.2f' % bound, ok=int(ok), okS=int(okS))
        CHK[st['node'] + '.n'] += 1; CHK[st['node'] + '.ok'] += ok; CHK[st['node'] + '.okS'] += okS
        MAX[st['node'] + '.T'] = max(MAX[st['node'] + '.T'], T)
        MAX[st['node'] + '.ratio x1000'] = max(MAX[st['node'] + '.ratio x1000'], int(1000 * T / bound))
    elif k == 'lll':
        B, sw, phi0 = ret; ok = 4 ** sw <= phi0 * 3 ** sw if phi0 >= 1 else sw == 0; okI = st['it'] <= 2 * sw + st['n'] - 1
        rec.update(n=st['n'], it=st['it'], swaps=sw, phi0b=bl(phi0), ok=int(ok), okI=int(okI))
        CHK[st['node'] + '.n'] += 1; CHK[st['node'] + '.ok'] += ok; CHK[st['node'] + '.okI'] += okI
        MAX[st['node'] + '.it'] = max(MAX[st['node'] + '.it'], st['it'])
    elif k == 'zr_readout':
        r = st['r']; ok = st['cos'] == 2 ** (r - 1) and st['nrel'] == r - 1; okc = st['cand'] <= r * r + 1
        rec.update(r=r, cosets=st['cos'], cand=st['cand'], xb=st['xb'], fired=int(ret[0] is not None), ok=int(ok), okc=int(okc))
        CHK['%s.r%d.n' % (st['node'], r)] += 1; CHK['%s.r%d.ok' % (st['node'], r)] += ok; CHK['%s.r%d.okc' % (st['node'], r)] += okc
        CHK['%s.r%d.fired' % (st['node'], r)] += ret[0] is not None
        MAX['%s.r%d.cand' % (st['node'], r)] = max(MAX['%s.r%d.cand' % (st['node'], r)], st['cand'])
    elif k == 'v5':
        x = st['x']; kk = ret; ok = x > 0 and x % 5 ** kk == 0 and (x // 5 ** kk) % 5 != 0 and 5 ** kk <= x
        rec.update(xb=bl(x), k=kk, ok=int(ok)); CHK['v5.n'] += 1; CHK['v5.ok'] += ok; MAX['v5.k'] = max(MAX['v5.k'], kk)
    elif k == 'F5int':
        c = F5STK.pop() if F5STK else 0; CHK['F5int.n'] += 1; CHK['F5int.v5<=1'] += c <= 1; MAX['F5int.v5calls'] = max(MAX['F5int.v5calls'], c)
        CHK['F5int.br.' + ret[0]] += 1; return
    INV.append(rec)
MON.register_callback(TID, E.PY_START, ps); MON.register_callback(TID, E.LINE, ln); MON.register_callback(TID, E.PY_RETURN, pr)
MON.set_events(TID, E.PY_START)

def direct(secs, seed=124):
    """directed inputs straight into the frozen q058 functions (byte-identical m2_first / zrd4 / chain6 to q052)"""
    sys.path.insert(0, F58); import g7, g1, zrd4 as Z, chain6 as C6
    import importlib.util as IU
    sp = IU.spec_from_file_location('f5int', RUN + '/ext/f5int/PT008-TFN-F5-INT-v1.0/F5INT/f5int.py'); F5 = IU.module_from_spec(sp)
    sp.loader.exec_module(F5); M = Z.M; rng = random.Random(seed); t0 = time.time(); cnt = collections.Counter()
    fib = [1, 1]
    while len(fib) < 400: fib.append(fib[-1] + fib[-2])
    def rnd(b): return rng.choice([-1, 1]) * rng.randint(1, 2 ** b)
    def prim(r, b):
        while True:
            x = [rnd(b) for _ in range(r)]; g = 0
            for z in x: g = math.gcd(g, z)
            if g == 1: return x
    cats = ['ik1', 'ikfib', 'ikmulti', 'g7multi', 'lag', 'lagfib', 'rb4', 'rb5', 'zr', 'v5', 'f5']
    end = t0 + secs; i = 0
    while time.time() < end:
        c = cats[i % len(cats)]; i += 1; b = rng.choice([3, 8, 16, 32, 64, 128, 256])
        if c == 'ik1':
            r = rng.randint(2, 6); x = [rnd(b) if rng.random() < 0.85 else 0 for _ in range(r)]
            if not any(x): x[0] = 1
            M.int_kernel([x], r)
        elif c == 'ikfib':
            n = rng.randint(5, 300); r = rng.randint(2, 5); x = [fib[n], fib[n - 1]] + [rnd(8) for _ in range(r - 2)]
            x = [v * rng.choice([-1, 1]) for v in x]; rng.shuffle(x); M.int_kernel([x], r)
        elif c in ('ikmulti', 'g7multi'):
            m = 5 if c == 'ikmulti' else 6; k = rng.randint(2, m - 1); hb = rng.choice([19, 19, 1000, 2 ** 20])
            rows = [[rng.randint(-hb, hb) for _ in range(m)] for _ in range(k)]
            if rng.random() < 0.2: rows[-1] = [a + b_ for a, b_ in zip(rows[0], rows[1])]        # dependent row: empty-nz route
            (M.int_kernel if c == 'ikmulti' else g7.int_kernel)(rows, m)
        elif c == 'lag':
            Z.relation_basis(prim(3, b))
            v1 = [rnd(b) for _ in range(3)]; v2 = [rnd(b) for _ in range(3)]
            if any(v1) and any(v2) and M.rank_exact([v1, v2]) == 2: Z.lagrange(v1, v2)
        elif c == 'lagfib':                       # nearly parallel pairs (continued-fraction worst case)
            n = rng.randint(5, 300); v1 = [fib[n], fib[n - 1], rng.randint(0, 3)]; v2 = [fib[n - 1], fib[n - 2], rng.randint(0, 3)]
            if M.rank_exact([v1, v2]) == 2: Z.lagrange(v1, v2)
        elif c == 'rb4': Z.relation_basis(prim(4, min(b, 64)))
        elif c == 'rb5': g1.relation_basis5(prim(5, min(b, 32)))
        elif c == 'zr':
            r = rng.choice([3, 4, 5]); x = prim(r, min(b, 32)); R = g1.relation_basis5(x)[0] if r == 5 else Z.relation_basis(x)
            th0 = [F(rng.randint(0, 999), 1000) for _ in range(r)]; rho = F(1, rng.choice([2, 10, 100, 10 ** 6]))
            C6.zr_readout(x, th0, rho, R)
        elif c == 'v5':
            F5.v5(5 ** rng.randint(0, 300) * rng.choice([1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13]) * rng.randint(1, 10 ** 6) * 5 ** 0 // 1 or 1)
        elif c == 'f5':
            kind = rng.randint(0, 4); A = set()
            while len(A) < 4:
                v = rng.randint(1, 2 ** min(b, 40))
                A.add(v * 5 ** rng.randint(1, 6) if len(A) < kind else v)
            try: F5.F5int(list(A))
            except AssertionError: cnt['f5.assert'] += 1
        cnt[c] += 1
    return 'direct %.0fs: %s' % (time.time() - t0, dict(cnt))

lane, pre = sys.argv[1], sys.argv[-1]; t0 = time.time(); buf = io.StringIO()
if lane == 'cl6':
    sys.path.insert(0, RUN); sys.argv = [V6] + sys.argv[2:-1]
    with contextlib.redirect_stdout(buf): runpy.run_path(V6, run_name='__main__')
    foot = 'cl6 ' + ' '.join(sys.argv[1:])
elif lane == 'cl7':
    sub, seed, n = sys.argv[2], int(sys.argv[3]), int(sys.argv[4]); sys.path.insert(0, CC)
    import g2cl7 as G
    with contextlib.redirect_stdout(buf): {'chain': G.mode_chain, 'stress': G.mode_stress, 'edge': G.mode_edge}[sub](seed, n)
    foot = 'cl7 %s %d %d' % (sub, seed, n)
else:
    foot = direct(float(sys.argv[2]))
MON.set_events(TID, 0)
for co in TGT: MON.set_local_events(TID, co, 0)
open(pre + '.out', 'w').write(buf.getvalue() + '\n# %s; wall %.0fs\n' % (foot, time.time() - t0))
json.dump(dict(calls={k: dict(calls=v, file=INFO[k][0], line=INFO[k][1]) for k, v in sorted(CALLS.items())},
               cov={k: sorted(v) for k, v in COV.items()}, chk=dict(sorted(CHK.items())), max=dict(sorted(MAX.items()))),
          open(pre + '.calls.json', 'w'), indent=0)
keys = sorted({k for r in INV for k in r})
with open(pre + '.inv.tsv', 'w') as fh:
    fh.write('\t'.join(keys) + '\n')
    for r in INV: fh.write('\t'.join(str(r.get(k, '')) for k in keys) + '\n')
bad = {k: v for k, v in CHK.items() if not k.endswith('.n') and not k.endswith('fired') and '.br.' not in k and 'total' not in k}
print(foot, 'inv', len(INV), json.dumps(dict(sorted(CHK.items()))), file=sys.stderr)
