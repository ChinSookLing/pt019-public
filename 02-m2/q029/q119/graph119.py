"""PT019-Q119 (Hesper) graph119.py -- merge static119 + q119prof outputs into the C45 call graph table and the loop-bound check.
usage: python3 graph119.py  (reads logs/, writes PT019-Q119-C45-CALLGRAPH.tsv and logs/boundcheck.out)"""
import json, os, csv, collections, math
L = 'logs'
S = json.load(open(os.path.join(L, 'static_callgraph.json')))
RUNS = [('nat_chain45', 'natural chain 45x8'), ('nat_chain46', 'natural chain 46x8'), ('nat_edge', 'natural edge 3/20'),
        ('nat_stress', 'natural stress 2/300'), ('force', 'forced c45 500 (seed 7/452/20000)'), ('dir', 'directed (iii) 166')]
dyn = {}
for k, _ in RUNS:
    p = os.path.join(L, k + '.calls.json')
    if not os.path.exists(p): dyn[k] = None; continue
    d = collections.Counter()
    for r in json.load(open(p)):
        if not r['c45']: continue
        m = os.path.basename(r['file'])[:-3]
        nm = r['name'].replace('<locals>.', '')
        d['%s.%s' % (m, nm)] += r['calls']
    dyn[k] = d
# semantic (guarded) unreachability inside the static t7.read closure: selector7.small_runner_time L66 count == 6 needs
# len(reduced) == 5, but safe_center asserts len(reduced) <= r + 1 (L92) and to_rank3 calls it only for r <= 3 (L27/L30).
G1 = 'only via selector7.small_runner_time L66-67 (count==6 needs |reduced|=5); L92 asserts |reduced|<=r+1<=4 since to_rank3 calls safe_center only for r<=3 (q41_layers L27/L30): guarded-unreachable'
G2 = "only in q41_layers.layered when mode != 'strict'; t7.read L95/L98 call layered with the default mode='strict': guarded-unreachable"
GUARD = {k: G1 for k in ('selector.select', 'selector.select_large', 'selector.safe_center', 'sub.normals', 'sub.feasible_point',
                         'sub.det', 'sub.solve', 'pairs.det')}
GUARD.update({k: G2 for k in ('q41_layers.closed', 'q41_layers.ints_closed')})
fn = sorted(set(S['functions']) | set(k for k in S['edges'] if k.endswith('<module>')))
rows = []
for f in fn:
    info = S['functions'].get(f, dict(line=1, kind='module'))
    sr, sl = f in S['reach_read'], f in S['reach_load']
    cnt = {k: (dyn[k].get(f, 0) if dyn[k] is not None else None) for k, _ in RUNS}
    base = dyn['nat_edge'].get(f, 0) if dyn['nat_edge'] is not None else 0      # load-time calls (one process, no c45 read)
    nat_read = sum((v or 0) - base for k, v in cnt.items() if k.startswith('nat') and v is not None)
    rd = sum((cnt[k] or 0) - base for k in ('force', 'dir'))
    if rd or nat_read: cls = 'REACHED(read)'
    elif any(cnt.values()): cls = 'REACHED(load only)'
    elif sr: cls = 'GUARDED-UNREACHABLE' if f in GUARD else 'STATIC-ONLY (not observed)'
    else: cls = 'UNREACHABLE (static)'
    rows.append([f, info['line'], info['kind'], int(sr), int(sl)] + [cnt[k] if cnt[k] is not None else '-' for k, _ in RUNS] +
                [cls, ';'.join(S['edges'].get(f, [])), GUARD.get(f, '')])
with open('PT019-Q119-C45-CALLGRAPH.tsv', 'w') as fo:
    fo.write('# PT019-Q119 C45 call graph (zip 39e22f4e..., t7 da69f104...). static = AST closure (static119.py); dynamic = '
             'sys.setprofile call counts (q119prof.py). nested defs as outer.inner; genexpr/lambda code objects are not listed\n')
    fo.write('\t'.join(['function', 'line', 'kind', 'static_from_read', 'static_load'] + [k for k, _ in RUNS] +
                       ['class', 'static_callees', 'guard']) + '\n')
    for r in rows: fo.write('\t'.join(map(str, r)) + '\n')
cc = collections.Counter(r[-3] for r in rows)
out = ['class counts (74 functions + 8 module bodies): %s' % dict(cc)]
for r in rows:
    if r[-3].startswith(('STATIC-ONLY', 'GUARDED')): out.append('static-only: %s %s' % (r[0], GUARD.get(r[0], '')))
# ---- loop maxima vs bounds ----
def load(k):
    p = os.path.join(L, k + '.loops.tsv'); rows = [l.rstrip('\n').split('\t') for l in open(p) if not l.startswith('#')]
    return rows[0], rows[1:]
for k in ('force', 'dir'):
    h, data = load(k); ix = {c: i for i, c in enumerate(h)}
    out.append('== %s: %d reads; routes %s' % (k, len(data), dict(collections.Counter(r[2] for r in data))))
    cols = [c for c in h if ':L' in c]
    mx = {c: max(int(r[ix[c]]) for r in data) for c in cols}
    out.append('max header hits per invocation (nonzero only): ' + ', '.join('%s=%d' % (c, v) for c, v in mx.items() if v))
    cb = 'complete_basis:q4.py:L11'
    bad = [r[1] for r in data if int(r[ix[cb]]) > int(r[ix['c5_bound']])]
    ratio = max(int(r[ix[cb]]) / int(r[ix['c5_bound']]) for r in data)
    out.append('C5-E check q4 L11 hits <= 2*bitlen(v1)+1: violations %d; max ratio %.3f; max bitlen(v1) %d' % (
        len(bad), ratio, max(int(r[ix['v1']]).bit_length() for r in data)))
    sr = 'small_runner_time:selector7.py:L69'
    if sr in ix:
        out.append('c8 small_runner_time L69 (index loop) max hits %d (code bound 2*(r+1)*isqrt((6-r)^2 BOUNDS[r]) <= 4168 candidates)' % mx[sr])
    lay = 'layered:q41_layers.py:L51'
    r3 = [r for r in data if r[2] == 'rank-3']
    if r3:
        out.append('c10 layered L51 hits (max over the 1-2 layered calls) vs layer formula prod|ints_open(box_range(a_i))|: ' +
                   '; '.join('%s/%s' % (r[ix[lay]], r[ix['layer_formula']]) for r in r3[:18]))
        out.append('c10 check hits <= formula+1 in all rank-3 reads: %s' % all(int(r[ix[lay]]) <= int(r[ix['layer_formula']]) + 1 for r in r3))
    out.append('max sum_v %d, max bitlen %d' % (max(int(r[ix['sum_v']]) for r in data), max(int(r[ix['maxbits']]) for r in data)))
lm = {k: json.load(open(os.path.join(L, k + '.loopmax.json'))) for k in ('force', 'dir')}
for k in lm: out.append('%s invocations: %s' % (k, lm[k]['invocations']))
open(os.path.join(L, 'boundcheck.out'), 'w').write('\n'.join(out) + '\n'); print('\n'.join(out))
