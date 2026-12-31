"""PT019-Q126 (Hesper) graph126.py -- merges the run126 sys.monitoring call graphs (logs/*.cg.json) into PT019-Q126-C45-CALLGRAPH.tsv:
one row per C45 code object seen (LOAD / RUN counts per command) plus the totals of t7.read and c45_fallback / c45_read at RUN."""
import json, glob, collections, os
runs = sorted(p[5:-8] for p in glob.glob('logs/*.cg.json')); T = collections.defaultdict(dict)
for r in runs:
    c = json.load(open('logs/%s.cg.json' % r))
    for k, v in c['c45_code_calls'].items():
        ph, rest = k.split(' ', 1); T[rest]['%s.%s' % (r, ph)] = v
cols = ['%s.%s' % (r, ph) for r in runs for ph in ('LOAD', 'RUN')]
with open('PT019-Q126-C45-CALLGRAPH.tsv', 'w') as f:
    f.write('# PT019-Q126 C45 call graph on cl7chain_v2 (sys.monitoring PY_START, exact counts for C45 reader code objects and c45_fallback/c45_read)\n')
    f.write('code_object\t' + '\t'.join(cols) + '\n')
    for k in sorted(T): f.write(k + '\t' + '\t'.join(str(T[k].get(c, 0)) for c in cols) + '\n')
    run = sum(v for k in T for c, v in T[k].items() if c.endswith('.RUN'))
    f.write('# TOTAL RUN-phase calls of any C45 code object (incl. t7.read, c45_read, c45_fallback): %d over %s\n' % (run, ', '.join(runs)))
print(len(T), 'code objects; RUN total', sum(v for k in T for c, v in T[k].items() if c.endswith('.RUN')))
