"""PT019-Q137 (Hesper, A03) cmp137.py -- v7 (single R12 deletion) vs Q109 v6 baseline, line by line, every output file.
Rules: non-dim-4 lines must be byte-identical; a v6 dim-4 line 'R12 four drops: r,r,r,r' must become
'R12 single drop (canonical order, drop=3 last): r witness a/D' with r = the v6 last route (res[-1]);
summary lines may differ only where the R12 call count enters (A49 sub-threshold calls / CHECK6 counts).
Every witness a/D on every stdout line (and every row of a49/chain/r12 tsv) gets closed acceptance
6*min(a*u_i mod D, D - a*u_i mod D) >= D; equalities counted.
usage: python3 cmp137.py V6OUT V7OUT"""
import sys, os, re
V6, V7 = sys.argv[1], sys.argv[2]
def closed(u, a, D):
    m = min(min(a * v % D, D - a * v % D) for v in u); return 6 * m >= D, 6 * m == D
WIT = re.compile(r'(?:witness|t=)\s*(\d+)/(\d+)')
tot = dict(lines=0, same=0, dim4=0, dim4ok=0, other=[], wit=0, wok=0, weq=0, table=0, tableok=0, tableeq=0)
for name in ('chain6', 'chain6b', 'chain6s', 'edge', 'e0', 'zr7', 'zr8'):
    a = open(os.path.join(V6, name + '.out')).read().split('\n'); b = open(os.path.join(V7, name + '.out')).read().split('\n')
    if len(a) != len(b): tot['other'].append((name, 'line count %d vs %d' % (len(a), len(b)))); continue
    for i, (x, y) in enumerate(zip(a, b)):
        tot['lines'] += 1
        if x == y: tot['same'] += 1
        elif 'R12 four drops: ' in x:
            tot['dim4'] += 1
            pre, routes = x.split('; R12 four drops: '); last = routes.split(',')[-1]
            if y.startswith(pre + '; R12 single drop (canonical order, drop=3 last): %s witness ' % last): tot['dim4ok'] += 1
            else: tot['other'].append((name, i + 1, x, y))
        else: tot['other'].append((name, i + 1, x, y))
        if y.startswith('u='):
            u = list(map(int, y.split()[0][2:].split(',')))
            for m in WIT.finditer(y):
                aa, D = int(m.group(1)), int(m.group(2))
                if aa == 0: continue
                c, e = closed(u, aa, D); tot['wit'] += 1; tot['wok'] += c; tot['weq'] += e
                if 'table' in y[max(0, m.start() - 40):m.start()]:
                    tot['table'] += 1; tot['tableok'] += c; tot['tableeq'] += e
tsv = dict(rows=0, ok=0, eq=0, tab=0, tabok=0, tabeq=0)
for f in sorted(os.listdir(V7)):
    if f.endswith('.a49.tsv') or f.endswith('.r12.tsv') or f.endswith('.chain.tsv'):
        for ln in open(os.path.join(V7, f)):
            p = ln.rstrip('\n').split('\t')
            u = list(map(int, p[0].split(',')))
            if f.endswith('.a49.tsv'): aa, D, br = int(p[1]), int(p[2]), p[3]
            elif f.endswith('.r12.tsv'): aa, D, br = int(p[6]), int(p[7]), p[5]
            else:
                nums = [q for q in p[1:] if q.lstrip('-').isdigit()]; aa, D = int(nums[-2]), int(nums[-1]); br = ' '.join(p[1:-2])
            if aa == 0: continue
            c, e = closed(u, aa, D); tsv['rows'] += 1; tsv['ok'] += c; tsv['eq'] += e
            if 'table' in br: tsv['tab'] += 1; tsv['tabok'] += c; tsv['tabeq'] += e
print('stdout lines %d: byte-identical %d; dim-4 lines rewritten as rule %d/%d; other differing lines %d'
      % (tot['lines'], tot['same'], tot['dim4ok'], tot['dim4'], len(tot['other'])))
for o in tot['other']: print('DIFF', o)
print('stdout witnesses %d closed %d equalities %d; of which table %d closed %d equalities %d'
      % (tot['wit'], tot['wok'], tot['weq'], tot['table'], tot['tableok'], tot['tableeq']))
print('tsv rows (a49/chain/r12) %d closed %d equalities %d; table rows %d closed %d equalities %d'
      % (tsv['rows'], tsv['ok'], tsv['eq'], tsv['tab'], tsv['tabok'], tsv['tabeq']))
