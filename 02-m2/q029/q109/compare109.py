"""PT019-Q109 compare (TEST): (a) chain6_v6 (A49 -> poly45 v2) seven-command outputs vs Q101 chain6_v5 baseline logs_full,
byte for byte; stderr compared after removing the single 'Q109 A49 BIND' line. (b) A49 call counts by branch from *.a49.tsv.
(c) long-input / plane-low tables v1 vs v2."""
import os, hashlib, collections
B = '/workspace/work/pt019/q029/q101/logs_full'; O = 'run/out'
H = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
print('== (a) chain6_v6 vs chain6_v5 (Q101 logs_full)')
fs = sorted(f for f in os.listdir(O) if f not in ('rc.txt', 'python.txt', 'OUT.sha256') and not f.endswith('.err'))
same = [f for f in fs if H(os.path.join(O, f)) == H(os.path.join(B, f))]
print('  output files %d, byte-identical %d' % (len(fs), len(same)))
for f in fs:
    if f not in same: print('  DIFF', f)
es = sorted(f for f in os.listdir(O) if f.endswith('.err')); esame = 0
for f in es:
    a = [l for l in open(os.path.join(O, f)) if not l.startswith('Q109 A49 BIND poly45 v2 a9ce1a4c')]
    b = open(os.path.join(B, f)).readlines(); esame += a == b
    if a != b: print('  STDERR DIFF', f)
print('  stderr files %d, identical after removing the bind line %d' % (len(es), esame))
print('== (b) A49 calls on the CL6 chain (certify2 sub-threshold -> CL.a49_select), v2 run')
tot = collections.Counter(); per = {}
for f in sorted(os.listdir(O)):
    if f.endswith('.a49.tsv'):
        c = collections.Counter(l.rstrip('\n').split('\t')[3] for l in open(os.path.join(O, f)) if l.strip())
        per[f] = c; tot += c; print('  %s: %d %s' % (f, sum(c.values()), dict(sorted(c.items()))))
print('  TOTAL A49 calls %d %s' % (sum(tot.values()), dict(sorted(tot.items()))))
for ln in open(os.path.join(O, 'rc.txt')): print('  rc', ln.rstrip())
print('== (c) long-input / plane-low (logs/long_*.tsv)')
def rd(p): return [l.rstrip('\n').split('\t') for l in open(p) if not l.startswith('#')][1:]
for fam in ('fib', 'pl', 'pllong'):
    a, b = rd('logs/long_v1_%s.tsv' % fam), rd('logs/long_v2_%s.tsv' % fam)
    assert [r[0] for r in a] == [r[0] for r in b]
    def cnt(R, k): return collections.Counter(r[k] for r in R)
    print('  %s: inputs %d' % (fam, len(a)))
    for nm, R in (('v1', a), ('v2', b)):
        e1ok = [r for r in R if r[2] == 'OK']; e2run = [r for r in R if not r[10].startswith('not-run')]; e2ok = [r for r in e2run if r[10] == 'OK']
        print('    %s E1 %s branches %s certV %d/%d certU %d/%d | E2 run %d %s E2cert %d/%d viaA49 %d/%d'
              % (nm, dict(cnt(R, 2)), dict(cnt(e1ok, 3)), sum(r[5] == '1' for r in e1ok), len(e1ok), sum(r[6] == '1' for r in e1ok), len(e1ok),
                 len(e2run), dict(cnt(e2run, 10)), sum(r[12] == '1' for r in e2ok), len(e2ok), sum(r[13] == '1' for r in e2ok), len(e2ok)))
    both = [(x, y) for x, y in zip(a, b) if x[2] == 'OK']
    print('    where v1 E1 returns: %d inputs, v2 identical time %d' % (len(both), sum(x[7] == y[7] and x[3] == y[3] for x, y in both)))
    f1 = [r[0] for r in a if r[2] == 'RecursionError']; f2 = [r[0] for r in a if r[10].endswith('RecursionError')]
    if f1: print('    v1 E1 first RecursionError: %s (count %d); v2 on those: %s' % (f1[0], len(f1), dict(collections.Counter(y[2] for x, y in zip(a, b) if x[2] == 'RecursionError'))))
    if f2: print('    v1 E2 first RecursionError: %s (count %d); v2 on those: %s' % (f2[0], len(f2), dict(collections.Counter(y[10] for x, y in zip(a, b) if x[10].endswith('RecursionError')))))
    print('    max bits of V: %s' % max(int(r[1]) for r in a))
