"""PT019-Q224 sum224.py: python3.12 -I sum224.py RUNDIR -> deterministic summary of a RUN224.sh run (hashed copy kept as sum224_hX.txt).
 Q  Q221 job set under v6-lr7 + FP1: FP1 counters (hit rate, gate ops, acceptance ops), lr7ip.solve = misses, family_prep / r7_read /
    _CACHE = 0; table-exit rows (u, A, x) vs Q221 h1 v6 (same sequence), (a, D) same / differs, every certificate closed-accepted here;
    other run132 outputs (normalised by cmp211.norm) vs Q221 h1 v6; xs0 stdout vs Q221 h1 v6; FP1b check on every MISS input.
 R  Q218 regression set (a/, t/, r/) vs Q218 h1 (v6-lr7 without FP1): per file same / differs (normalised as hash218); every
    certificate in r/*.r7.tsv and r/*.tsv re-checked closed; FP1 counters per job; q218/cmp218.py (vs Q211 v5 archive) TOTAL line."""
import sys, os, json, glob, ast, subprocess, collections
RD = sys.argv[1]; R = '/tmp/pt019a/02-m2/q029'; Q221 = R + '/q221/runs/h1/r/v6'; Q218 = R + '/q218/runs/h1'
src = open(R + '/q211/cmp211.py').read(); ns = {}
exec(compile(src.split("def h(s)")[0].replace("RD = sys.argv[1]; ", ""), 'cmp211-norm', 'exec'), ns); norm = ns['norm']
def closed(u, a, D): return 0 < a < D and all(7 * min(a * v % D, D - a * v % D) >= D for v in u)
def rd(p): return open(p).read() if os.path.exists(p) else None
def nrm(p):
    b = os.path.basename(p); t = rd(p)
    if t is None: return None
    for ext in ('.fam.tsv', '.r7.tsv', '.tsv', '.stats', '.log', '.out'):
        if b.endswith(ext): return norm(b[:-len(ext)], ext, t)
    return t
def r7rows(p):
    L = [l.split('\t') for l in open(p).read().split('\n')[1:] if l]
    return [(ast.literal_eval(a), ast.literal_eval(b), ast.literal_eval(c), int(d), int(e)) for a, b, c, d, e in L]
TOT = collections.Counter()
print('== Q: Q221 job set, cl7chain_v6-lr7 + FP1 (rt224.py)')
for job in ('edge', 'replay45'):
    c = json.load(open('%s/q/%s.cnt.json' % (RD, job))); f = c['fp1']; k = c['counts']
    calls, hit, miss = f.get('calls', 0), f.get('hit', 0), f.get('miss', 0)
    assert calls == hit + miss and k.get('lr7ip.solve', 0) == miss and k.get('lr7ip.solve status OK', 0) == miss
    assert k.get('plane7.family_prep', 0) == 0 and k.get('plane7.r7_read', 0) == 0 and k.get('plane7._CACHE_at_exit', 0) == 0
    mg = f.get('gate_mod', 0) - 6 * hit
    print('%-8s table-exit calls %d | FP1 HIT %d (%.2f%%) MISS %d (gate %d, acceptance-reject %d) | lr7ip.solve %d (all OK) | family_prep %d r7_read %d _CACHE %d' % (
        job, calls, hit, 100.0 * hit / calls, miss, f.get('miss_gate', 0), f.get('miss_acc_reject', 0), k.get('lr7ip.solve', 0),
        k.get('plane7.family_prep', 0), k.get('plane7.r7_read', 0), k.get('plane7._CACHE_at_exit', 0)))
    print('         gate k-histogram (residues examined) %s | gate ops total mod %d cmp %d; on MISS mod %d cmp %d (%.3f per miss); on HIT 6 mod 6 cmp each'
          ' | FP acceptance C_ok(1,7) %d calls: mul %d mod %d sub %d cmp %d' % (
        {i: f.get('gate_k%d' % i, 0) for i in range(1, 7)}, f.get('gate_mod', 0), f.get('gate_cmp', 0), mg, mg, mg / miss if miss else 0,
        f.get('acc_calls', 0), f.get('acc_mul', 0), f.get('acc_mod', 0), f.get('acc_sub', 0), f.get('acc_cmp', 0)))
    new, old = r7rows('%s/q/%s.r7.tsv' % (RD, job)), r7rows('%s/%s.r7.tsv' % (Q221, job))
    assert [r[:3] for r in new] == [r[:3] for r in old], 'table-exit call sequence differs'
    same = sum(1 for a, b in zip(new, old) if a[3:] == b[3:]); fp17 = sum(1 for r in new if r[3:] == (1, 7))
    old17 = sum(1 for r in old if r[3:] == (1, 7)); cl = sum(1 for r in new if closed(r[0], r[3], r[4]))
    gpass = sum(1 for r in new if all(v % 7 for v in r[0])); assert gpass == hit and fp17 >= hit
    fp1b = sum(1 for r in new if not all(v % 7 for v in r[0]) and any(closed(r[0], kk, 7) for kk in (1, 2, 3)))
    print('         r7 rows %d, (u, A, x) sequence = Q221 h1 v6: True | (a, D) same %d, differs %d (all differing rows are FP1 1/7: %s) | rows with 1/7 now %d (Q221 %d)'
          ' | closed-accepted %d/%d | FP1b: MISS inputs where some k/7 (k=1..3) is accepted: %d' % (
        len(new), same, len(new) - same, all(a[3:] == (1, 7) for a, b in zip(new, old) if a[3:] != b[3:]), fp17, old17, cl, len(new), fp1b))
    TOT['certs'] += len(new); TOT['closed'] += cl; TOT['diffAD'] += len(new) - same; TOT['hit'] += hit; TOT['calls'] += calls
    for ext in ('.log', '.out', '.tsv', '.stats', '.fam.tsv'):
        a, b = nrm('%s/q/%s%s' % (RD, job, ext)), nrm('%s/%s%s' % (Q221, job, ext))
        if a is None and b is None: continue
        if a == b: print('         %-9s = Q221 h1 v6' % ext); continue
        msg = 'DIFFERS'
        if ext == '.stats':
            da, db = json.loads(a), json.loads(b); msg += ' keys %s' % sorted(x for x in set(da) | set(db) if da.get(x) != db.get(x))
            if 'calls' in da: msg += ' calls %s' % {x: (da['calls'].get(x), db['calls'].get(x)) for x in set(da['calls']) | set(db['calls']) if da['calls'].get(x) != db['calls'].get(x)}
        elif ext == '.tsv':
            ra = [l.split('\t') for l in a.split('\n') if l]; rb = [l.split('\t') for l in b.split('\n') if l]; hd = ra[0]
            dif = [i for i in range(1, max(len(ra), len(rb))) if (ra[i] if i < len(ra) else None) != (rb[i] if i < len(rb) else None)]
            okc = all(closed(ast.literal_eval(dict(zip(hd, ra[i]))['u']), int(dict(zip(hd, ra[i]))['a']), int(dict(zip(hd, ra[i]))['D'])) for i in dif if dict(zip(hd, ra[i])).get('status') == 'ok')
            msg += ' rows %d/%d, every differing ok-row closed-accepted %s' % (len(dif), len(ra) - 1, okc)
        else:
            la, lb = a.split('\n'), b.split('\n'); dif = [i for i in range(max(len(la), len(lb))) if (la[i] if i < len(la) else None) != (lb[i] if i < len(lb) else None)]
            msg += ' lines %d/%d %s' % (len(dif), max(len(la), len(lb)), dif[:8])
        print('         %-9s vs Q221 h1 v6: %s' % (ext, msg))
for e in (55, 60, 100):
    c = json.load(open('%s/q/xs0_%d.cnt.json' % (RD, e))); f = c['fp1']; k = c['counts']
    same = rd('%s/q/xs0_%d.txt' % (RD, e)) == rd('%s/xs0_%d.txt' % (Q221, e))
    print('xs0_%-4d table-exit calls %d | FP1 HIT %d MISS %d gate %s | lr7ip.solve %d | family_prep %d _CACHE %d | stdout = Q221 h1 v6: %s' % (
        e, f.get('calls', 0), f.get('hit', 0), f.get('miss', 0), {i: f['gate_k%d' % i] for i in range(1, 7) if f.get('gate_k%d' % i)},
        k.get('lr7ip.solve', 0), k.get('plane7.family_prep', 0), k.get('plane7._CACHE_at_exit', 0), same))
    TOT['calls'] += f.get('calls', 0); TOT['hit'] += f.get('hit', 0)
print('Q TOTAL table-exit calls %d FP1 HIT %d | edge+replay45 certificates %d closed %d | (a, D) differs from Q221 v6 %d' % (
    TOT['calls'], TOT['hit'], TOT['certs'], TOT['closed'], TOT['diffAD']))
if os.path.isdir(RD + '/r') and os.path.exists(RD + '/rc.txt') and 'DONE' in open(RD + '/rc.txt').read():
    print('== R: Q218 regression set (a/, t/, r/) under v6-lr7 + FP1 vs Q218 h1 (v6-lr7)')
    S = collections.Counter(); diffs = []
    for p in sorted(glob.glob(RD + '/a/*.txt') + glob.glob(RD + '/t/*.txt') + [x for x in glob.glob(RD + '/r/*') if not x.endswith('.err') and not x.endswith('.fp.json')]):
        rel = os.path.relpath(p, RD); q = Q218 + '/' + rel
        if not os.path.exists(q): S['new'] += 1; diffs.append(rel + ' (not in Q218)'); continue
        if nrm(p) == nrm(q): S['same'] += 1
        else: S['differs'] += 1; diffs.append(rel)
    print('files same %d differs %d %s' % (S['same'], S['differs'], ' | differs: ' + ', '.join(diffs) if diffs else ''))
    rc = rr = 0
    for p in sorted(glob.glob(RD + '/r/*.r7.tsv')):
        rows = r7rows(p); rr += len(rows); rc += sum(1 for r in rows if closed(r[0], r[3], r[4]))
    tc = tr = 0
    for p in sorted(glob.glob(RD + '/r/*.tsv')):
        if p.endswith('.r7.tsv') or p.endswith('.fam.tsv'): continue
        L = [l.split('\t') for l in open(p).read().split('\n') if l]; hd = L[0]
        for x in L[1:]:
            d = dict(zip(hd, x))
            if d.get('status') == 'ok': tr += 1; tc += closed(ast.literal_eval(d['u']), int(d['a']), int(d['D']))
    print('r/*.r7.tsv table-exit certificates %d, closed-accepted %d | r/*.tsv ok rows %d, closed-accepted %d' % (rr, rc, tr, tc))
    F = collections.Counter()
    for p in sorted(glob.glob(RD + '/*/*.fp.json')):
        d = json.load(open(p))
        for x in ('calls', 'hit', 'miss'): F[os.path.relpath(p, RD).split('/')[0] + '.' + x] += d.get(x, 0)
    print('FP1 counters by part: %s' % ' '.join('%s=%d' % kv for kv in sorted(F.items())))
    for p in sorted(glob.glob(RD + '/r/*.fp.json')):
        d = json.load(open(p)); print('  %-22s calls %5d hit %5d miss %5d' % (os.path.basename(p)[:-8], d.get('calls', 0), d.get('hit', 0), d.get('miss', 0)))
    out = subprocess.run(['python3.12', '-I', R + '/q218/cmp218.py', RD], capture_output=True, text=True).stdout
    open(RD + '/cmp218_fp1.txt', 'w').write(out)
    print('cmp218.py (vs Q211 v5 archive): ' + [l for l in out.split('\n') if l.startswith('== TOTAL')][0])
