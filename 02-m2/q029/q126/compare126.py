"""PT019-Q126 (Hesper) compare126.py -- cl7chain_v2 (R7) vs the Q111 chain (pair scan + C45) on the same commands; R7 / C45 totals."""
import json, re, collections, os, glob
Q = '/workspace/work/pt019/q111/logs/'
def route(l):
    s = l.split('|', 1)[1]
    if 'ZR output' in s: return 'ZR%s' % re.findall(r'rank (\d): ZR output', s)[0]
    return re.findall(r'rank 2: (\S+)', s)[0]
def outp(l): return re.findall(r'(\d+/\d+)', l.split('|', 1)[1])[-1]
TOT = collections.Counter(); R7 = collections.Counter(); MX = collections.defaultdict(float)
for m in ('chain45', 'chain46', 'edge', 'stress', 'w6'):
    if not os.path.exists('logs/%s.stats' % m): print(m, 'MISSING'); continue
    st = json.load(open('logs/%s.stats' % m)); a = open('logs/%s.out' % m).read(); b = open(Q + m + '.out').read()
    line = '%s: wall %ss exc %d | byte-identical to Q111 %s' % (m, st['wall_s'], st['chain_exceptions'], a == b)
    if m.startswith('chain'):
        A = [l for l in a.splitlines() if l.startswith('u=')]; B = [l for l in b.splitlines() if l.startswith('u=')]; c = collections.Counter(chains=len(A))
        for x, y in zip(A, B):
            c['u_same'] += x.split(' ')[0] == y.split(' ')[0]; c['line_same'] += x == y; c['route_same'] += route(x) == route(y)
            c['out_same'] += outp(x) == outp(y)
            if x != y and route(x) == route(y) == 'table': c['table_out_diff'] += 1
            if route(x) != route(y): c['route %s->%s' % (route(y), route(x))] += 1
        c['fail_lines'] = sum('FAIL' in l or 'EXC' in l for l in A); line += ' | %s' % dict(c); TOT.update(c)
        line += '\n    summary v2 : %s\n    summary Q111: %s' % (a.splitlines()[-2], b.splitlines()[-2])
    elif a != b:
        d = [(x, y) for x, y in zip(a.splitlines(), b.splitlines()) if x != y]; line += ' | %d differing lines' % len(d)
    r = st['r7']; line += '\n    R7 %s | certify %s | A49 calls %s | c45 run calls %d, t7.read run %d' % (
        r, {k: v for k, v in st['extra'].items() if k.startswith('certify')},
        {k: v for k, v in st['counters'].items() if k.endswith('.calls')}, st['c45_run_calls'], st['t7_read_run_calls'])
    for k in ('calls', 'ok', 'none', 'domain_error', 'closed_accept', 'same_as_scan', 'diff_from_scan', 'comps_le_bound', 'families'):
        R7[k] += r[k]
    for k in ('max_comps', 'max_ratio', 'max_N6', 'max_D_bits', 'prep_s_max'): MX[k] = max(MX[k], r[k])
    R7['c45_run_calls'] += st['c45_run_calls']; R7['t7_read_run_calls'] += st['t7_read_run_calls']; R7['exc'] += st['chain_exceptions']
    print(line)
print('CHAIN TOTAL', dict(TOT)); print('R7 TOTAL', dict(R7), dict(MX))
for fam in ('fib', 'pad', 'pl'):
    p = 'logs/long_v2_%s.tsv' % fam
    if os.path.exists(p):
        a = open(p).read().splitlines(); b = open(Q + 'long_v2_%s.tsv' % fam).read().splitlines()
        strip = lambda L: ['\t'.join(c for k, c in enumerate(l.split('\t')) if k not in (7, 13)) for l in L if not l.startswith('#')]   # drop E1s/E2s timing
        print('directed %s: rows %d (Q111 %d) identical-except-time %s | out tail: %s' % (fam, len(a), len(b), strip(a) == strip(b),
              open('logs/long_v2_%s.out' % fam).read().strip().splitlines()[-1][:300]))
