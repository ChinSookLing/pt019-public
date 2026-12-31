"""PT019-Q111: compare the real CL7 chain (g2cl7, A49 v2 + C45) with the Q058 stand-in outputs (byte copies in Q099 frozen/q058).
Per chain line: same u (sampling), same route (ZRr / LR2-SQ / table at rank 2), same output a/D, same log text."""
import json, re, collections, os
FZ = '/workspace/work/pt019/q029/q099/frozen/q058/'
def route(l):
    s = l.split('|', 1)[1]
    if 'ZR output' in s: return 'ZR%s' % re.findall(r'rank (\d): ZR output', s)[0]
    return re.findall(r'rank 2: (\S+)', s)[0]
def outp(l): return re.findall(r'(\d+/\d+)', l.split('|', 1)[1])[-1]
T = collections.Counter()
for s, ref in ((45, 'chain7a.out'), (46, 'chain7b.out')):
    a = open('logs/chain%d.out' % s).read().splitlines(); b = open(FZ + ref).read().splitlines()
    A = [l for l in a if l.startswith('u=')]; B = [l for l in b if l.startswith('u=')]
    c = collections.Counter(chains=len(A), ref=len(B))
    for x, y in zip(A, B):
        c['u_same'] += x.split(' ')[0] == y.split(' ')[0]; c['line_same'] += x == y
        c['route_same'] += route(x) == route(y); c['out_same'] += outp(x) == outp(y)
        if route(x) != route(y): c['route %s->%s' % (route(y), route(x))] += 1
    st = json.load(open('logs/chain%d.stats' % s))
    print('seed %d: %s' % (s, dict(c)))
    print('  stand-in summary: %s' % b[-2]); print('  real CL7 summary: %s' % a[-2])
    print('  stand-in stats  : %s' % b[-1]); print('  real CL7 stats  : %s' % a[-1])
    print('  calls: %s | extra %s | pair hits %d | exceptions %d | wall %ss | max input %s' % (
        {k: v for k, v in st['counters'].items()}, st['extra'], st['pair_phase_hits'], st['chain_exceptions'], st['wall_s'], st['max_input']))
    T.update(c)
print('TOTAL', dict(T))
for m, ref in (('edge', 'edge7.out'), ('stress', 'stress7.out'), ('w6', 'w6.out')):
    if os.path.exists('logs/%s.out' % m):
        a = open('logs/%s.out' % m).read(); b = open(FZ + ref).read(); st = json.load(open('logs/%s.stats' % m))
        print('%s: byte-identical to %s: %s | wall %ss | calls %s | extra %s | max input %s' % (m, ref, a == b, st['wall_s'], st['counters'], st['extra'], st['max_input']))
        if a != b:
            for x, y in zip(a.splitlines(), b.splitlines()):
                if x != y: print('  real    :', x); print('  standin :', y)
