"""PT019-Q101 compare (TEST): chain6_v5 outputs vs (a) Q099 frozen chain_noscan baseline (72 calls, logs/*.noscan.tsv),
(b) Q095 chain6_v4 logs (final route per input; edge/e0 byte-compare; zr stress counts)."""
import ast, os, re, sys, hashlib
OUT = sys.argv[1]; Q99 = '../q099/logs'; Q95 = '../q095/logs'
def rd(p): return open(p).read().splitlines()
print('== (a) chain calls vs Q099 frozen chain_noscan (F5-INT centre + A49 endpoint bound in memory)')
tot = sr = sc = 0
for run in ('chain6', 'chain6b'):
    base = {}
    for ln in rd(os.path.join(Q99, run + '.noscan.tsv')):
        c = ln.split('\t'); fr = ast.literal_eval(c[3]); base.setdefault((c[0], int(c[1])), []).append(fr)
    mine = [ln.split('\t') for ln in rd(os.path.join(OUT, run + '.chain.tsv'))]
    n = r_ = c_ = 0
    for u, r0, how, a, D in mine:
        fr = base[(u, int(r0))].pop(0); n += 1
        r_ += fr[2] == how; c_ += (fr[0], fr[1]) == (int(a), int(D))
        if fr[2] != how or (fr[0], fr[1]) != (int(a), int(D)): print('  DIFF %s u=%s r0=%s v5=(%s %s/%s) frozen=%s' % (run, u, r0, how, a, D, fr))
    left = sum(len(v) for v in base.values())
    print('  %s: v5 chain calls %d, baseline calls %d; same route %d, same certificate %d' % (run, n, n + left, r_, c_))
    tot += n; sr += r_; sc += c_
print('  TOTAL: %d calls, same route %d, same certificate %d' % (tot, sr, sc))
print('== (b) final route per input vs Q095 chain6_v4')
pat = re.compile(r'^u=(\S+) dimL=(\d) \| (.*)$')
def routes(p):
    d = {}
    for ln in rd(p):
        m = pat.match(ln)
        if m: d[m.group(1)] = (m.group(2), m.group(3))
    return d
def final(log):
    last = log.split(' ; ')[-1]
    if last.startswith('dim 4'): return 'table(R12)'
    m = re.search(r'rank 2: (\S+) witness (\d+)/(\d+)', last)
    if m: return '%s %s/%s' % m.groups()
    m = re.search(r'ZR readout fired .*t=(\d+)/(\d+)', last)
    if m: return 'ZR %s/%s' % m.groups()
    return last[:40]
for run in ('chain6', 'chain6b', 'chain6s'):
    a, b = routes(os.path.join(Q95, run + '.out')), routes(os.path.join(OUT, run + '.out'))
    same_in = sorted(a) == sorted(b); diff = [u for u in b if final(a[u][1]) != final(b[u][1])]
    rdiff = [u for u in b if final(a[u][1]).split()[0] != final(b[u][1]).split()[0]]
    print('  %s: inputs v4 %d v5 %d same input set %s; final route+cert differ %d (route word differs %d)' % (run, len(a), len(b), same_in, len(diff), len(rdiff)))
    for u in diff: print('    u=%s dimL=%s v4: %s | v5: %s' % (u, b[u][0], final(a[u][1]), final(b[u][1])))
    for ln in rd(os.path.join(OUT, run + '.out')):
        if ln.startswith('CHAIN6 ') or ln.startswith('ZR (IDEA)') or ln.startswith('Q101 '): print('    v5> ' + ln)
    for ln in rd(os.path.join(Q95, run + '.out')):
        if ln.startswith('CHAIN6 ') or ln.startswith('ZR (IDEA)'): print('    v4> ' + ln)
for f in ('edge.out', 'e0.out', 'edge.a49.tsv', 'edge.f5.tsv'):
    h = [hashlib.sha256(open(p, 'rb').read()).hexdigest() for p in (os.path.join(Q95, f), os.path.join(OUT, f))]
    print('  %s v4 vs v5: %s' % (f, 'IDENTICAL' if h[0] == h[1] else 'DIFFER'))
for run in ('zr7', 'zr8'):
    for p, tag in ((os.path.join(Q95, run + '.out'), 'v4'), (os.path.join(OUT, run + '.out'), 'v5')):
        for ln in rd(p):
            if ln.startswith('ZR-STRESS') or ln.startswith('Q095 FAILCHK') or ln.startswith('Q101 '): print('  %s %s> %s' % (run, tag, ln))
