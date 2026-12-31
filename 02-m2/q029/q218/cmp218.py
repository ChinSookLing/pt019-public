"""PT019-Q218 cmp218.py: python3.12 -I cmp218.py RUNDIR -> deterministic comparison of a RUN218.sh run (cl7chain_v6-lr7) with the
archived cl7chain_v5-test outputs of Q211 (q211/reg/run1 for r/, q211/t1 for t/).  Wall fields removed as in cmp211.norm.
Rule (Q218 step 2c): every output unit (line / tsv row / r7 row / stats key) that does NOT touch the replaced table exit must be
byte-identical (else MISMATCH); a unit that touches it (v5 text names the table route) may differ only in the certificate, and then
every certificate that can be parsed from it is re-checked here with the closed integer acceptance 7 min >= D."""
import sys, os, re, json, glob, ast, importlib.util
RD = sys.argv[1]; V5 = '/tmp/pt019a/02-m2/q029/q211/reg/run1'; T5 = '/tmp/pt019a/02-m2/q029/q211/t1'
src = open('/tmp/pt019a/02-m2/q029/q211/cmp211.py').read(); ns = {}
exec(compile(src.split("def h(s)")[0].replace("RD = sys.argv[1]; ", ""), 'cmp211-norm', 'exec'), ns); norm = ns['norm']
def closed(u, a, D): return 0 < a < D and all(7 * min(a * v % D, D - a * v % D) >= D for v in u)
def rd(p): return open(p).read() if os.path.exists(p) else None
TAB = re.compile(r"\btable\b")
TOT = dict(units=0, same=0, table_same=0, table_diff_ok=0, table_diff_unchecked=0, table_new=0, mismatch=0)
NF = re.compile(r'MemoryError table route')
def line_u(l):
    m = re.search(r'u=([\d,]+)', l); return [int(v) for v in m.group(1).split(',')] if m else None
def cmp_lines(name, a6, a5):
    L6, L5 = a6.split('\n'), a5.split('\n'); res = dict(same=0, table_same=0, table_diff_ok=0, table_diff_unchecked=0, table_new=0, mismatch=0); bad = []
    if len(L6) != len(L5): res['mismatch'] += 1; bad.append('line count %d vs %d' % (len(L6), len(L5)))
    for i, (x, y) in enumerate(zip(L6, L5)):
        t = bool(TAB.search(y))
        if x == y: res['table_same' if t else 'same'] += 1; continue
        if not t and TAB.search(x) and NF.search(a5): res['table_new'] += 1; continue   # v5 never returned from the table exit (MemoryError)
        if not t: res['mismatch'] += 1; bad.append(i); continue
        u = line_u(y); fr = re.findall(r'table (\d+)/(\d+)', x)
        if u and fr and all(closed(u, int(a), int(D)) for a, D in fr): res['table_diff_ok'] += 1
        else: res['table_diff_unchecked'] += 1
    for k in res: TOT[k] += res[k]
    TOT['units'] += max(len(L6), len(L5))
    print('  %-22s lines %d | identical (no table) %d | table-route identical %d | table-route cert differs, re-checked closed %d | '
          'table-route differs, not parseable %d | v5 stopped in table exit, v6 line names it %d | MISMATCH %d %s' % (name, max(len(L6), len(L5)), res['same'], res['table_same'],
                                                                     res['table_diff_ok'], res['table_diff_unchecked'], res['table_new'], res['mismatch'], bad[:10]))
def cmp_tsv(name, a6, a5):
    R6 = [l.split('\t') for l in a6.split('\n') if l]; R5 = [l.split('\t') for l in a5.split('\n') if l]
    hd = R5[0] if R5 else []; res = dict(same=0, table_same=0, table_diff_ok=0, table_diff_unchecked=0, mismatch=0)
    if len(R6) != len(R5): res['mismatch'] += 1
    for x, y in zip(R6[1:], R5[1:]):
        dx, dy = dict(zip(hd, x)), dict(zip(hd, y)); t = dy.get('how') == 'table' or bool(TAB.search(dy.get('log', '')))
        if x == y: res['table_same' if t else 'same'] += 1; continue
        if not t: res['mismatch'] += 1; continue
        keys = [k for k in hd if dx.get(k) != dy.get(k)]
        okk = set(keys) <= {'a', 'D', 'eq', 'log', 'same_line_as_q126'} and dx.get('status') == dy.get('status') == 'ok'
        u = ast.literal_eval(dx['u']); cl = closed(u, int(dx['a']), int(dx['D']))
        res['table_diff_ok' if okk and cl and dx.get('closed') == 'True' else 'mismatch'] += 1
    for k in res: TOT[k] += res[k]
    TOT['units'] += max(len(R6), len(R5)) - 1
    print('  %-22s rows %d | identical (no table) %d | table identical %d | table cert differs, closed %d | MISMATCH %d' % (
        name, max(len(R6), len(R5)) - 1, res['same'], res['table_same'], res['table_diff_ok'], res['mismatch']))
def cmp_r7(name, a6, a5):
    R6 = [l.split('\t') for l in a6.split('\n') if l][1:]; R5 = [l.split('\t') for l in a5.split('\n') if l][1:]
    keyeq = [x[:3] for x in R6] == [y[:3] for y in R5]; same = sum(x == y for x, y in zip(R6, R5))
    cl = sum(closed(ast.literal_eval(x[0]), int(x[3]), int(x[4])) for x in R6)
    TOT['units'] += len(R5); TOT['table_same'] += same; TOT['table_diff_ok'] += min(cl, len(R6)) - same if keyeq else 0
    TOT['mismatch'] += 0 if keyeq and cl == len(R6) else 1
    print('  %-22s LR7-exit rows v6 %d / v5 %d | same (u, A, x) sequence %s | same (a, D) %d | v6 closed %d' % (name, len(R6), len(R5), keyeq, same, cl))
    return len(R6), same
def cmp_stats(name, a6, a5):
    d6, d5 = json.loads(a6), json.loads(a5); keys = sorted(set(d6) | set(d5)); diff = [k for k in keys if d6.get(k) != d5.get(k)]
    def flat(d, p=''):
        out = {}
        for k, v in d.items():
            if isinstance(v, dict): out.update(flat(v, p + k + '.'))
            else: out[p + k] = v
        return out
    f6, f5 = flat(d6), flat(d5); fd = sorted(k for k in set(f6) | set(f5) if f6.get(k) != f5.get(k))
    print('  %-22s stats keys differing: %s' % (name, ', '.join('%s %s->%s' % (k, f5.get(k), f6.get(k)) for k in fd) or 'none'))
    return fd
print('== cmp218: cl7chain_v6-lr7 (RUNDIR) vs cl7chain_v5-test (q211/reg/run1, q211/t1); wall fields removed')
print('== r/: RUN211R regression (run132.py jobs)')
R7N = [0, 0]; STD = {}
for j in ['replay45', 'replay46', 'edge', 'w6', 'stress', 'dir4', 'dir5', 'chain46', 'chain45']:
    print(' job %s' % j)
    for ext in ('.out', '.log', '.tsv', '.r7.tsv', '.fam.tsv', '.stats'):
        a6, a5 = rd(os.path.join(RD, 'r', j + ext)), rd(os.path.join(V5, j + ext))
        if a6 is None and a5 is None: continue
        if a6 is None or a5 is None: print('  %s%s missing on one side (v6 %s, v5 %s)' % (j, ext, a6 is not None, a5 is not None)); TOT['mismatch'] += 1; continue
        a6, a5 = norm(j, ext, a6), norm(j, ext, a5)
        if ext == '.r7.tsv': n, s = cmp_r7(j + ext, a6, a5); R7N[0] += n; R7N[1] += s
        elif ext == '.fam.tsv': print('  %-22s plane7 families built: v6 %d, v5 %d' % (j + ext, len([l for l in a6.split('\n') if l]) - 1, len([l for l in a5.split('\n') if l]) - 1))
        elif ext == '.stats': STD[j] = cmp_stats(j + ext, a6, a5)
        elif ext == '.tsv': cmp_tsv(j + ext, a6, a5)
        else: cmp_lines(j + ext, a6, a5)
print('== r/: g2cl7 mode jobs, v6 (mode218) vs archived v5 (m_v5_*)')
for p in sorted(glob.glob(os.path.join(RD, 'r', 'm_v6_*.out'))):
    q = os.path.join(V5, os.path.basename(p).replace('m_v6_', 'm_v5_')); cmp_lines(os.path.basename(p)[5:-4], rd(p), rd(q) or '')
print('== t/: Q211 T4/T5 jobs (test218t = test211 under swap218) vs q211/t1')
for p in sorted(glob.glob(os.path.join(RD, 't', '*.txt'))):
    a6, a5 = rd(p), rd(os.path.join(T5, os.path.basename(p))) or ''
    v = [l for l in a6.split('\n') if l.startswith('T4 ') or l.startswith('T5 ')]; w = [l for l in a5.split('\n') if l.startswith('T4 ') or l.startswith('T5 ')]
    hd = a6.split('\n')[0][:70]
    print(' %s %s | v6 verdict %s | v5 verdict %s' % (os.path.basename(p), hd, v[0] if v else None, w[0] if w else None))
    cmp_lines('t/' + os.path.basename(p), a6, a5)
print('== TOTAL units %d | identical outside the table exit %d | table-exit identical %d | table-exit certificate differs and re-checked closed %d | '
      'table-exit differs, not parseable here %d | v5 stopped in the table exit (MemoryError), v6 line names it %d | MISMATCH outside the table exit or failed re-check %d | LR7-exit r7 rows %d (same (a,D) as old %d)' % (
      TOT['units'], TOT['same'], TOT['table_same'], TOT['table_diff_ok'], TOT['table_diff_unchecked'], TOT['table_new'], TOT['mismatch'], R7N[0], R7N[1]))
