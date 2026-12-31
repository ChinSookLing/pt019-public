"""PT019-Q122 (Hesper) graph122.py -- merge static122 + q122prof (natural) + q122loops (long / directed) into the A49 call graph
and the bound-check summary. usage: python3 graph122.py  (reads logs/, writes PT019-Q122-A49-CALLGRAPH.tsv, logs/boundcheck.out)"""
import json, os, collections
L = 'logs'; A49 = '/workspace/work/pt019/q109/run/ext/a49v2/'
S = json.load(open(os.path.join(L, 'static_callgraph.json')))
RUNS = [('nat6_edge', 'CL6 edge 2/20'), ('nat6_chain49', 'CL6 sample 49x12'), ('nat6_chain49s', 'CL6 sample-signed 49x12'),
        ('nat7_edge', 'CL7 edge 3/20'), ('nat7_chain45', 'CL7 chain 45x8'), ('nat7_stress', 'CL7 stress 2/300'),
        ('loop_natural', 'replay of all natural A49 inputs (incl. Q109 run/out)'), ('loop_long', 'Q090 fib 56 + plane-low 35 + pllong 70'),
        ('loop_search', 'directed random search 150 s')]
dyn = {}
for k, _ in RUNS:
    p = os.path.join(L, k + '.calls.json')
    if not os.path.exists(p): dyn[k] = None; continue
    d = collections.Counter()
    for r in json.load(open(p)):
        if not os.path.realpath(r['file']).startswith(A49): continue
        m = os.path.basename(r['file'])[:-3]; d['%s.%s' % (m, r['name'].replace('<locals>.', ''))] += r['calls']
    dyn[k] = d
fn = sorted(set(S['functions']) | set(k for k in S['edges'] if k.endswith('<module>')))
rows = []
for f in fn:
    info = S['functions'].get(f, dict(line=1, kind='module'))
    sr, sl = f in S['reach_read'], f in S['reach_load']
    cnt = {k: (dyn[k].get(f, 0) if dyn[k] is not None else None) for k, _ in RUNS}
    base = dyn['nat7_edge'].get(f, 0) if f.endswith('<module>') else 0
    nat = sum((cnt[k] or 0) for k in cnt if k.startswith('nat'))
    dirc = sum((cnt[k] or 0) for k in ('loop_long', 'loop_search'))
    if f.endswith('<module>') or info['kind'] == 'ClassDef':
        cls = 'LOAD-TIME (module/class body)' if sl or f.endswith('<module>') else 'CLASS (instantiated via generated __init__)'
    elif nat: cls = 'REACHED(natural)'
    elif dirc: cls = 'REACHED(directed/long only)'
    elif sr: cls = 'STATIC-ONLY (not observed)'
    else: cls = 'UNREACHABLE (static)'
    rows.append([f, info['line'], info['kind'], int(sr), int(sl)] + [cnt[k] if cnt[k] is not None else '-' for k, _ in RUNS] +
                [cls, ';'.join(S['edges'].get(f, []))])
with open('PT019-Q122-A49-CALLGRAPH.tsv', 'w') as fo:
    fo.write('# PT019-Q122 A49 call graph (poly45 v2 package zip a67b381d..., selector 43310791..., lattice da729a71..., poly45 a9ce1a4c...). '
             'static = AST closure from selector.select (static122.py); dynamic = sys.monitoring PY_START counts (q122prof.py natural; '
             'q122loops.py replay/long/directed). nested defs as outer.inner\n')
    fo.write('\t'.join(['function', 'line', 'kind', 'static_from_select', 'static_load'] + [k for k, _ in RUNS] + ['class', 'static_callees']) + '\n')
    for r in rows: fo.write('\t'.join(map(str, r)) + '\n')
cc = collections.Counter(r[-2] for r in rows)
out = ['class counts (%d entries = functions/classes + module bodies): %s' % (len(rows), dict(cc))]
for r in rows:
    if r[-2].startswith(('STATIC-ONLY', 'REACHED(directed', 'UNREACH')): out.append('%s: %s' % (r[-2], r[0]))
for k in ('loop_natural', 'loop_long', 'loop_search'):
    p = os.path.join(L, k + '.out')
    if os.path.exists(p): out.append('== %s: ' % k + open(p).read().split('\n# ')[0].replace('\n', ' | '))
    p = os.path.join(L, k + '.inv.tsv')
    if os.path.exists(p):
        agg = collections.defaultdict(lambda: [0, 0, 0, None])
        for l in open(p):
            if l.startswith('#'): continue
            t = l.rstrip('\n').split('\t'); key = t[1] + (' ' + t[2] if t[1] == 'centre_grid' else '')
            a = agg[key]; a[0] += 1; a[1] += t[5] != '1'
            if t[1] in ('centre_grid', 'poly45.egcd'):
                a[2] = max(a[2], int(t[3])); a[3] = t[4] if t[1] == 'centre_grid' else max(int(t[4]), a[3] or 0)
            if t[1] == 'polygons':
                T, N5 = [int(x.split('=')[1]) for x in t[3].split()]; a[2] = max(a[2], T); a[3] = max(a[3] or 0, N5)
        for kk, a in sorted(agg.items()):
            out.append('  %s: invocations %d, violations %d, max count %s, %s %s' % (kk, a[0], a[1], a[2],
                       'max N5' if kk == 'polygons' else 'bound', a[3]))
    p = os.path.join(L, k + '.loopmax.json')
    if os.path.exists(p):
        j = json.load(open(p)); out.append('  lattice.egcd iter <= 2*bitlen(b)+2 violations: %d; lll max iter %s' % (
            j['lattice_egcd_viol'], j['lll_max_iter']))
        out.append('  loop-header max hits per invocation: ' + ', '.join('%s=%d' % x for x in j['gmax'].items()))
open(os.path.join(L, 'boundcheck.out'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
