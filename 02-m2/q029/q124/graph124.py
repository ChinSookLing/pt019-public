"""PT019-Q124 (Hesper) graph124.py -- merge static124 (AST) and q124prof (sys.monitoring) into the ZR/kernel call-graph TSV and
the bound-check summary. usage: python3 graph124.py   (reads logs/, writes PT019-Q124-ZRK-CALLGRAPH.tsv, logs/boundcheck.out)"""
import json, glob, os, collections
H = os.path.dirname(os.path.abspath(__file__)); L = H + '/logs'
S = json.load(open(L + '/static_callgraph.json'))
runs = {os.path.basename(p)[:-11]: json.load(open(p)) for p in sorted(glob.glob(L + '/*.calls.json'))}
nat = {'cl6': [r for r in runs if r.startswith('nat6')], 'cl7': [r for r in runs if r.startswith('nat7')]}
dirr = [r for r in runs if r.startswith('dir')]
rows = []; summ = {}
for lane, cfg in S['lanes'].items():
    tag = 'q052' if lane == 'cl6' else 'q058'
    fns = [f for f in cfg['functions'] if f.startswith(tag + ':') or f.startswith('f5:')]
    c = collections.Counter()
    for f in fns:
        st = 'read' if f in cfg['reach_read'] else ('load' if f in cfg['reach_load'] else 'no')
        nc = {r: runs[r]['calls'].get(f, {}).get('calls', 0) for r in nat[lane]}
        dc = sum(runs[r]['calls'].get(f, {}).get('calls', 0) for r in dirr) if lane == 'cl7' or f.startswith('f5:') else 0
        tot = sum(nc.values())
        if tot: cls = 'natural'
        elif dc: cls = 'directed-only'
        elif st == 'no': cls = 'static-unreachable'
        else: cls = 'static-reachable-not-run'
        if tot and st == 'no': cls = 'natural (STATIC MISS)'
        c[cls] += 1
        rows.append([lane, f, str(S['functions'][f]['line']), st, cls, str(tot), str(dc)] + ['%s=%d' % kv for kv in nc.items()]
                    + [','.join(e for e in S['edges'].get(f, []))])
    summ[lane] = dict(c, functions=len(fns))
with open(H + '/PT019-Q124-ZRK-CALLGRAPH.tsv', 'w') as fh:
    fh.write('# lane\tfunction\tdef_line\tstatic(read/load/no)\tclass\tnatural_calls\tdirected_calls\tper-run natural calls\tstatic callees\n')
    for r in rows: fh.write('\t'.join(r[:7]) + '\t' + ' '.join(r[7:-1]) + '\t' + r[-1] + '\n')
out = ['ZR/kernel call graph: ' + json.dumps(summ)]
agg = collections.Counter(); mx = collections.defaultdict(int)
for r, d in runs.items():
    out.append('RUN %s chk %s' % (r, json.dumps(d['chk'])))
    out.append('RUN %s max %s' % (r, json.dumps(d['max'])))
    grp = 'natural' if r.startswith('nat') else 'directed'
    for k, v in d['chk'].items(): agg[grp + '|' + k.replace('q052:', '').replace('q058:', '')] += v
    for k, v in d['max'].items():
        kk = grp + '|' + k.replace('q052:', '').replace('q058:', ''); mx[kk] = max(mx[kk], v)
out.append('AGG chk ' + json.dumps(dict(sorted(agg.items())), indent=0))
out.append('AGG max ' + json.dumps(dict(sorted(mx.items())), indent=0))
viol = []
for k, v in agg.items():
    g, kk = k.split('|', 1)
    if kk.endswith('.n') or 'fired' in kk or '.br.' in kk or kk.endswith('total'): continue
    base = kk.rsplit('.', 1)[0] + '.n'
    if kk.startswith('C3bind'): base = 'C3bind.total'
    if kk == 'F5int.v5<=1': base = 'F5int.n'
    n = agg.get(g + '|' + base)
    if n is not None and v != n: viol.append('%s: %d of %d' % (k, v, n))
out.append('VIOLATIONS: %d %s' % (len(viol), viol))
for lane in ('cl6', 'cl7'):
    cov = collections.defaultdict(set)
    for r in nat[lane]:
        for k, v in runs[r]['cov'].items(): cov[k] |= set(v)
    out.append('COVERAGE natural %s: %s' % (lane, json.dumps({k: v for k, v in sorted((k, sorted(v)) for k, v in cov.items())})))
open(L + '/boundcheck.out', 'w').write('\n'.join(out) + '\n'); print('\n'.join(out[:1] + out[-4:-2]))
