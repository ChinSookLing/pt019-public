"""PT019-Q095 TEST: Q095 (chain6_v4.py) vs Q092 (chain6_v3.py) logs, same Q049 commands.
 (1) centres: every F5-INT call (site, five rows v, a, d, branch, strict) -- Q092 f5.tsv vs Q095 f5.tsv columns 1-6;
     Q095 column 7 (adapted tuple) re-derived as sorted(set(|v|)) and the time re-checked on the original five rows.
 (2) A49 sub-threshold calls: a49.tsv byte compare.
 (3) final route per input (same parser as Q092 routes.py) for chain6 / chain6b / chain6s, plus line-level counts.
 (4) e0 / edge / zr .out line-level diff counts."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); Q092 = os.environ.get('Q092_LOGS', os.path.join(HERE, '..', 'q092', 'logs'))
L95 = os.path.join(HERE, os.environ.get('Q095_LOGDIR', 'logs'))
def rd(p): return open(p).read().splitlines()
tot = dict(rows=0, same=0, adapt_ok=0, check5=0)
for run in ('chain6', 'chain6b', 'chain6s', 'edge', 'zr7', 'zr8'):
    a = rd(os.path.join(Q092, run + '.f5.tsv')); b = rd(os.path.join(L95, run + '.f5.tsv'))
    same = sum(x == '\t'.join(y.split('\t')[:6]) for x, y in zip(a, b))
    ok = c5 = 0
    for y in b:
        s, vs, A, D, br, st, cv = y.split('\t'); v = list(map(int, vs.split(','))); A, D = int(A), int(D)
        ok += (tuple(map(int, cv.split(','))) == tuple(sorted(set(map(abs, v)))))
        c5 += (0 < A < D and all(5 * min(A * abs(z) % D, D - A * abs(z) % D) >= D for z in v))
    print('CENTRE %-7s Q092 calls %5d, Q095 calls %5d, identical (site,v,a,d,branch,strict) %5d, adapted==sorted(set|v|) %5d, 5*min on five rows %5d'
          % (run, len(a), len(b), same, ok, c5))
    tot['rows'] += len(b); tot['same'] += same; tot['adapt_ok'] += ok; tot['check5'] += c5
print('CENTRE ALL', tot)
for run in ('chain6', 'chain6b', 'chain6s', 'edge'):
    a = open(os.path.join(Q092, run + '.a49.tsv'), 'rb').read(); b = open(os.path.join(L95, run + '.a49.tsv'), 'rb').read()
    print('A49 %-7s a49.tsv %s (%d calls)' % (run, 'identical' if a == b else 'DIFFERENT', b.count(b'\n')))
def fin(l):
    seg = l.split(' | ', 1)[1].split(' ; ')[-1]
    if 'ZR readout fired' in seg: return 'ZR'
    if 'R12 four drops' in seg: return 'dim4:' + seg.split(': ')[-1]
    if seg.startswith('ZRBOUND'): return 'ZRBOUND'
    m = re.search(r'rank 2: (\S+) witness', seg); return m.group(1) if m else seg[:30]
strip = lambda l: re.sub(r' k\(C2\)=\d+;', ';', re.sub(r'; FAILCHK [^;]*$', '', re.sub(r'; FAILCHK [^;]*(?= ; )', '', l))).replace('ZR failed (dist -1)', 'ZR not run (sample-signed)')
for run in ('chain6', 'chain6b', 'chain6s'):
    old = [l for l in rd(os.path.join(Q092, run + '.out')) if l.startswith('u=')]
    new = [l for l in rd(os.path.join(L95, run + '.out')) if l.startswith('u=')]
    assert len(old) == len(new) and all(x.split(' |')[0] == y.split(' |')[0] for x, y in zip(old, new))
    ch = [(x.split(' |')[0], fin(x), fin(y)) for x, y in zip(old, new) if fin(x) != fin(y)]
    print('ROUTE %s: inputs %d, same input sequence; final route changed %d; byte-identical lines %d; identical after removing '
          'k(C2)= and FAILCHK fields (chain6s: "ZR failed (dist -1)" = "ZR not run") %d' % (run, len(old), len(ch), sum(x == y for x, y in zip(old, new)),
                                             sum(strip(x) == strip(y) for x, y in zip(old, new))))
    for u, x, y in ch: print('   %s  %s -> %s' % (u, x, y))
for run in ('e0', 'edge', 'zr7', 'zr8'):
    a = rd(os.path.join(Q092, run + '.out')); b = rd(os.path.join(L95, run + '.out'))
    sa, sb = set(a), set(b)
    print('OUT %-5s lines Q092 %d Q095 %d; Q092 lines absent in Q095 %d; Q095 lines absent in Q092 %d'
          % (run, len(a), len(b), sum(1 for x in a if x not in sb), sum(1 for x in b if x not in sa)))
