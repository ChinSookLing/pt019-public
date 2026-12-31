"""PT019-Q132 (Hesper) summary132.py -- collects logs/*.stats, cmp132.tsv, Q130/Q126/Q111 references into logs/summary132.json."""
import json, os, re, glob, ast
HERE = os.path.dirname(os.path.abspath(__file__)); L = os.path.join(HERE, 'logs'); A = '/tmp/pt019a/02-m2/q029'
J = lambda f: json.load(open(os.path.join(L, f + '.stats')))
st = lambda l: re.sub(r'table \d+/\d+', 'table a/D', l)
S = {}
for k in ('replay45', 'replay46', 'chain46', 'chain45', 'edge', 'w6', 'stress'):
    if os.path.exists(os.path.join(L, k + '.stats')):
        d = J(k); S[k] = {x: d.get(x) for x in ('wall_s', 'result', 'status', 'closed', 'eq', 'by_dim_how', 'calls', 'exc', 'families', 'prep_s_total', 'prep_s_max', 'r7_rows', 'plane7_sha')}
# chain 46 vs Q111 (u / route / (a,D))
q = open(A + '/q111/logs/chain46.out').read().splitlines(); c = open(os.path.join(L, 'chain46.out')).read().splitlines()
r = open(os.path.join(L, 'replay46.out')).read().splitlines()
S['chain46_vs_q111'] = dict(lines=len(c), identical=sum(a == b for a, b in zip(q, c)), differ_only_table_aD=sum(a != b and st(a) == st(b) for a, b in zip(q, c)),
                            other_diff=sum(st(a) != st(b) for a, b in zip(q, c)), u_lines_equal_replay46=[l for l in c if l.startswith('u=')] == r)
# replay46 per-line (closed etc.)
rows = [l.split('\t') for l in open(os.path.join(L, 'replay46.tsv')).read().splitlines()[1:]]
S['replay46_closed'] = sum(x[9] == 'True' for x in rows); S['replay46_rows'] = len(rows)
# per family timing: v3 (Q132) vs v2 proxy (Q130 per-line wall, one process per line) and v2 measured (cmp132)
q130 = {}
for f in glob.glob(A + '/q130/logs/replay45*.tsv'):
    for l in open(f).read().splitlines()[1:]:
        x = l.split('\t'); q130[x[2]] = (int(x[0]), float(x[13]))
cmp = {}
if os.path.exists(os.path.join(L, 'cmp132.tsv')):
    for l in open(os.path.join(L, 'cmp132.tsv')).read().splitlines()[1:]:
        x = l.split('\t'); cmp[(x[0], x[1])] = x
fam = []
for ch in ('45', '46'):
    r7 = [l.split('\t') for l in open(os.path.join(L, 'replay%s.r7.tsv' % ch)).read().splitlines()[1:]]
    ft = {l.split('\t')[0]: l.split('\t') for l in open(os.path.join(L, 'replay%s.fam.tsv' % ch)).read().splitlines()[1:]}
    tsv = [l.split('\t') for l in open(os.path.join(L, 'replay%s.tsv' % ch)).read().splitlines()[1:]]
    u2i = {x[2]: int(x[0]) for x in tsv}
    for x in r7:
        f = ft[x[1]]; cm = cmp.get((ch, x[1]))
        fam.append(dict(chain=ch, idx=u2i[x[0]], S=int(f[1]), N6=int(f[2]), v3_s=float(f[3]), q130_line_s=q130.get(x[0], (None, None))[1],
                        v2_s=(cm[4] if cm else None), equal=(cm[9] if cm else None), a=x[3], D=x[4]))
S['families'] = fam
eq = [f for f in fam if f['equal'] == 'True']; ne = [f for f in fam if f['equal'] == 'False']
S['table_equality'] = dict(compared=len(eq) + len(ne), equal=len(eq), unequal=len(ne),
                           skipped=[(f['chain'], f['idx'], f['S'], f['v2_s']) for f in fam if f['equal'] not in ('True', 'False')])
c45 = [f for f in fam if f['chain'] == '45']
S['chain45_prep'] = dict(families=S['chain45']['families'], v3_total=S['chain45']['prep_s_total'], v3_max=S['chain45']['prep_s_max'],
                        replay_v3_total=round(sum(f['v3_s'] for f in c45), 2), replay_v3_max=max(f['v3_s'] for f in c45), q126_v2_total=1745, q126_v2_max=695)
json.dump(S, open(os.path.join(L, 'summary132.json'), 'w'), indent=1); print(json.dumps({k: v for k, v in S.items() if k != 'families'}, indent=1))
