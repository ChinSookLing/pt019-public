"""PT019-Q132 (Hesper) dircmp132.py -- directed dim 4/5 sets: Q132 (cl7chain_v4) rows vs Q130 (cl7chain_v3) rows: u, status, route,
how, a, D, closed, eq compared in order.  Adds dir_vs_q130 to logs/summary132.json (only for sets present in both)."""
import os, json
HERE = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(HERE, 'logs'); Q = '/tmp/pt019a/02-m2/q029/q130/logs'
K = (2, 3, 4, 5, 6, 7, 8, 9, 10)   # u status dim route how a D closed eq
res = {}; det = {}
for d in ('4', '5'):
    same = rows = 0
    for f in ('dir%s' % d, 'dir%sb' % d):
        p, q = os.path.join(L, f + '.tsv'), os.path.join(Q, f + '.tsv')
        if not (os.path.exists(p) and os.path.exists(q) and os.path.exists(os.path.join(L, f + '.stats'))): det[f] = 'not run'; continue
        a = [l.split('\t') for l in open(p).read().splitlines()[1:]]; b = [l.split('\t') for l in open(q).read().splitlines()[1:]]
        s = sum(all(x[k] == y[k] for k in K) for x, y in zip(a, b)); det[f] = '%d/%d (q130 %d)' % (s, len(a), len(b)); same += s; rows += max(len(a), len(b))
    res['dim%s_same' % d] = same; res['dim%s_rows' % d] = rows
res['sets'] = det
S = json.load(open(os.path.join(L, 'summary132.json'))); S['dir_vs_q130'] = res; json.dump(S, open(os.path.join(L, 'summary132.json'), 'w'), indent=1)
print(res)
