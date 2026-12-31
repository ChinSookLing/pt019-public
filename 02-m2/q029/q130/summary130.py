"""PT019-Q130 (Hesper) summary130.py -- collects logs/*.stats into logs/summary130.json (numbers used in the card and v0.9)."""
import json, os, glob, collections
L = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logs'); S = {}
for p in sorted(glob.glob(os.path.join(L, '*.stats'))):
    S[os.path.basename(p)[:-6]] = json.load(open(p))
rep = [k for k in S if k.startswith('replay45')]
R = dict(nat={k: S[k]['result']['identical_to_q126'] for k in ('edge', 'stress', 'w6') if k in S},
         edge_certify=S['edge']['calls'], replay=dict(files=rep, replayed=sum(S[k]['result']['replayed'] for k in rep),
         identical=sum(S[k]['result']['identical_lines'] for k in rep), closed=sum(S[k]['closed'] for k in rep), eq=sum(S[k]['eq'] for k in rep),
         wall_s=round(sum(S[k]['wall_s'] for k in rep), 1), by=dict(sum((collections.Counter(S[k]['by_dim_how']) for k in rep), collections.Counter()))))
K1 = 954 ** 5
for d in ('0', '4', '5'):
    ks = [k for k in S if k.startswith('dir' + d)]
    rows = []
    for k in ks:
        for l in open(os.path.join(L, k + '.tsv')).read().splitlines()[1:]:
            c = l.split('\t'); rows.append(c)
    ok = [c for c in rows if c[3] == 'ok']
    R['dir' + d] = dict(files=ks, inputs=len(rows), status=dict(collections.Counter(c[3] if not c[3].startswith('Domain') else c[3] + ':' + c[14][:40] for c in rows)),
                        closed=sum(c[9] == 'True' for c in ok), eq=sum(c[10] == 'True' for c in ok), how=dict(collections.Counter(c[6] for c in ok)),
                        reduce12=dict(collections.Counter(c[11] for c in ok)), u6_max=max((eval(c[2])[-1] for c in rows), default=0),
                        k1_ratio_max=max((sum(v * v for v in eval(c[2])) / K1 for c in ok), default=0),
                        wall_s=round(sum(S[k]['wall_s'] for k in ks), 1), tried={k: S[k]['result']['tried'] for k in ks})
R['bad'] = dict(cases=len(open(os.path.join(L, 'bad.tsv')).read().splitlines()) - 1)
R['e0force'] = open(os.path.join(L, 'e0force.out')).read().strip()
json.dump(R, open(os.path.join(L, 'summary130.json'), 'w'), indent=1); print(json.dumps(R, indent=1))
