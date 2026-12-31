"""PT019-Q092 TEST: per-input final route, Q089 log vs Q092 log (same input sequence; first field u=... must match)."""
import re, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
Q089 = os.environ.get('Q089_LOGS', os.path.join(HERE, '..', 'q089', 'logs'))
def fin(l):
    seg = l.split(' | ', 1)[1].split(' ; ')[-1]
    if 'ZR readout fired' in seg: return 'ZR'
    if 'R12 four drops' in seg: return 'dim4:' + seg.split(': ')[-1]
    m = re.search(r'rank 2: (\S+) witness', seg); return m.group(1) if m else seg[:30]
for run in ('chain6', 'chain6b', 'chain6s'):
    old = [l for l in open(os.path.join(Q089, run + '.out')) if l.startswith('u=')]
    new = [l for l in open(os.path.join(HERE, 'logs', run + '.out')) if l.startswith('u=')]
    assert len(old) == len(new) and all(a.split(' |')[0] == b.split(' |')[0] for a, b in zip(old, new))
    ch = [(a.split(' |')[0], fin(a), fin(b)) for a, b in zip(old, new) if fin(a) != fin(b)]
    sameline = sum(a == b for a, b in zip(old, new))
    print('%s: inputs %d, same input sequence; identical lines %d; final route changed %d' % (run, len(old), sameline, len(ch)))
    for u, a, b in ch: print('   %s  %s -> %s' % (u, a, b))
