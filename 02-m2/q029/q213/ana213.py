"""PT019-Q213 (Hesper) ana213.py -- parse OUTDIR/NN.txt of run213.sh; exponents of the naturally reached family table.
python3 -I -B ana213.py OUTDIR   (deterministic; stdlib only)
 per Q = 2^e (S jobs, kinds chain + low, frozen cl7chain_v4): max table polygons over the sample, least-squares slope of
 log2(max polygons) against e; pooled over every table hit: slope of log2(polygons) against log2(max u), and of log2(tail L)
 against log2(max u); W jobs (v5, family_prep intercepted at entry): reach counts and log2 L / log2 max u for each reached call."""
import sys, os, re, math
D = sys.argv[1]
def fit(pts):
    n = len(pts); mx = sum(p[0] for p in pts) / n; my = sum(p[1] for p in pts) / n
    sxx = sum((p[0] - mx) ** 2 for p in pts); sxy = sum((p[0] - mx) * (p[1] - my) for p in pts)
    b = sxy / sxx; return b, my - b * mx
perQ = {}; hits = []; seen = set(); W = []
for f in sorted(os.listdir(D)):
    if not f.endswith('.txt') or f == 'rc.txt': continue
    T = open(os.path.join(D, f)).read().split('\n'); hd = T[0]
    m = re.match(r'== S natural sample kind=(\w+) Q=2\^(\d+)', hd)
    if m and m.group(1) in ('chain', 'low'):
        e = int(m.group(2))
        for l in T:
            k = re.match(r'u=(\w+) max u=2\^([\d.]+) dim (\S+) how table \| tail L=(\d+) .*table polygons (\d+)', l)
            if k:
                key = (e, k.group(1))
                if key in seen: continue                      # chain and low samples share inputs (same rng); count once
                seen.add(key); P = int(k.group(5)); hits.append((e, float(k.group(2)), int(k.group(4)), P))
                perQ[e] = max(perQ.get(e, 0), P)
    m = re.match(r'== W large-Q natural reach kind=low Q=2\^(\d+) config=(\w+)', hd)
    if m:
        e, cfg = int(m.group(1)), m.group(2); s = [l for l in T if l.startswith('W-SUM')]
        rl = [re.search(r'log2\(max u\)=([\d.]+) .*tail L=\d+ \(log2 ([\d.]+)\)', l) for l in T if 'REACHED' in l]
        W.append((e, cfg, s[0] if s else 'NO SUMMARY', [(float(r.group(1)), float(r.group(2))) for r in rl if r]))
print('S table hits (frozen dispatch7, distinct inputs): %d' % len(hits))
for e in sorted(perQ): print('  Q=2^%d: hits %d, max table polygons %d (log2 %.3f)' % (e, sum(1 for h in hits if h[0] == e), perQ[e], math.log2(perQ[e])))
b, a = fit([(e, math.log2(perQ[e])) for e in sorted(perQ)])
print('slope log2(max polygons) vs e (= log2 Q), e in %s: %.4f' % (sorted(perQ), b))
b2, _ = fit([(h[1], math.log2(h[3])) for h in hits]); b3, _ = fit([(h[1], math.log2(h[2])) for h in hits])
print('pooled slope log2(polygons) vs log2(max u): %.4f ; log2(tail L) vs log2(max u): %.4f' % (b2, b3))
r = [math.log2(h[3]) - h[1] for h in hits]; print('log2(polygons / max u): min %.3f max %.3f' % (min(r), max(r)))
for e, cfg, s, rl in sorted(W):
    print('W Q=2^%d %s: %s' % (e, cfg, s))
    for mu, lL in rl: print('    reached: log2 max u %.2f, log2 tail L %.2f, L/max u = 2^%.2f' % (mu, lL, lL - mu))
loc = []
for f in sorted(os.listdir(D)):
    if not f.endswith('.txt') or f == 'rc.txt': continue
    T = open(os.path.join(D, f)).read()
    m = re.search(r'== U A00 local example, Q=2\^(\d+) config=frozen build=1', T); k = re.search(r'family_prep\(A\*\) polygons: (\d+)', T)
    if m and k: loc.append((int(m.group(1)), int(k.group(1))))
for e, P in sorted(loc): print('local A* (not via dispatch) Q=2^%d: %d polygons = %.4f Q' % (e, P, P / 2 ** e))
if len(loc) > 1: print('slope log2(local A* polygons) vs e: %.4f' % fit([(e, math.log2(P)) for e, P in loc])[0])
sub = [e for e in sorted(perQ) if e <= 16]
print('slope over e in %s: %.4f ; over e in %s: %.4f' % (sub, fit([(e, math.log2(perQ[e])) for e in sub])[0],
      [e for e in sorted(perQ) if e >= 16], fit([(e, math.log2(perQ[e])) for e in sorted(perQ) if e >= 16])[0]))
