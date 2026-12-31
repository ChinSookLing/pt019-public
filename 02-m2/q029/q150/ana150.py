"""PT019-Q150 (Hesper, A03) ana150.py -- Part 3 analysis (TEST, stdlib only) on drive150 centre rows + a directed check of
the frozen F5-INT (read-only import of f5int.py 8ac56bce...).
 CL6: candidate code-path bound D0 <= 5V for F5-INT (derived by reading f5int.py: F3 k=1 -> 2a; S3 -> divides u1+u2;
      no multiple of 5 -> 5g; one multiple of 5 -> 5n g with n = 5^(1+v5(u)) <= 5u = v0/g... ; see card sec 4); 0 < t < 1.
 CL7: A49-T01 time t' = F(dot(residual,U), dot(U,U)) mod 1 (selector.py L63-68): its denominator divides
      den(residual) * |U|^2, so the natural replacement bound is quadratic in |S2|; per row the least m with D | m*|S2|^2.
 directed: F5int on every set of 1..4 distinct values in 1..B (B=36), and 20,000 random sets up to 2^40 (seed 150): D0/V.
usage: python3 -I -B ana150.py  -> logs/ana150.json, logs/ana150.txt"""
import os, json, gzip, glob, itertools, random, math, collections, hashlib
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); LOG = os.path.join(HERE, 'logs')
rows = []
for p in sorted(glob.glob(os.path.join(LOG, '*.d0.jsonl.gz'))):
    lab = os.path.basename(p)[:-12]
    for l in gzip.open(p, 'rt'):
        r = json.loads(l); r['lab'] = lab; rows.append(r)
T = []; out = {}
c6 = [r for r in rows if r['chain'] == 'CL6']; c7 = [r for r in rows if r['chain'] == 'CL7']
# ---- CL6 ----
br = collections.defaultdict(list)
for r in c6: br[r['branch']].append(r)
out['cl6'] = dict(n=len(c6), le5V=sum(r['D0'] <= 5 * r['V'] for r in c6), le2V=sum(r['D0'] <= 2 * r['V'] for r in c6),
                  t_in_01=sum(0 < r['a'] < r['d'] for r in c6), div=sum(bool(r.get('div')) for r in c6),
                  firsthit=sum(bool(r.get('firsthit')) for r in c6), lrcD_le_2V=sum(bool(r.get('lrcD_le_2V')) for r in c6),
                  max_lrcD=max(r['lrc_D'] for r in c6), max_D0=max(r['D0'] for r in c6),
                  branches={b: dict(n=len(rs), maxD0_over_V=str(max(F(r['D0'], r['V']) for r in rs)), le2V=sum(r['D0'] <= 2 * r['V'] for r in rs),
                                    div=sum(bool(r.get('div')) for r in rs), firsthit=sum(bool(r.get('firsthit')) for r in rs),
                                    example=max(rs, key=lambda r: F(r['D0'], r['V']))['v']) for b, rs in sorted(br.items())})
# ---- CL7 ----
def least_m(D, q, cap=10**6):
    g = math.gcd(D, q); return D // g          # least m with D | m*q
br7 = collections.defaultdict(list)
for r in c7:
    q = sum(s * s for s in r['S2']); r['q'] = q; r['m'] = least_m(r['d'], q); br7[r['branch']].append(r)
out['cl7'] = dict(n=len(c7), le10V=sum(r['le10V'] for r in c7), le2max=sum(r['le2max'] for r in c7),
                  t_in_01=sum(0 < r['a'] < r['d'] for r in c7), div=sum(bool(r.get('div')) for r in c7),
                  firsthit=sum(bool(r.get('firsthit')) for r in c7), max_D0=max(r['D0'] for r in c7) if c7 else None,
                  max_lrcD=max(r['lrc_D'] for r in c7) if c7 else None,
                  branches={b: dict(n=len(rs), maxD0=max(r['D0'] for r in rs), maxD0_over_V=round(max(r['D0'] / r['V'] for r in rs), 3),
                                    maxD0_over_10V=round(max(r['D0'] / (10 * r['V']) for r in rs), 3),
                                    le10V=sum(r['le10V'] for r in rs), maxD_over_q=round(max(r['d'] / r['q'] for r in rs), 4),
                                    m_values=sorted(collections.Counter(r['m'] for r in rs).items())[:12], max_m=max(r['m'] for r in rs),
                                    example=dict((k, max(rs, key=lambda r: r['D0'] / r['V'])[k]) for k in ('v', 'S2', 'g', 'a', 'd', 'D0')))
                            for b, rs in sorted(br7.items())})
# ---- directed F5-INT ----
f5p = '/workspace/work/pt019/q137/run/ext/f5int/PT008-TFN-F5-INT-v1.0/F5INT/f5int.py'
assert hashlib.sha256(open(f5p, 'rb').read()).hexdigest().startswith('8ac56bce')
ns = {'__name__': 'f5int_q150'}; exec(compile(open(f5p).read(), f5p, 'exec'), ns); F5int = ns['F5int']
B = 36; worst = (F(0), None); cnt = 0; viol = 0; tight = 0; br5 = collections.Counter()
for k in (1, 2, 3, 4):
    for c in itertools.combinations(range(1, B + 1), k):
        b, d, a, st, qs = F5int(list(c)); V = max(c); rr = F(d, V); cnt += 1
        viol += d > 5 * V; tight += d == 5 * V; br5[b] += (d > 2 * V)
        if rr > worst[0]: worst = (rr, c, b, d)
rng = random.Random(150); worstR = (F(0), None); violR = 0
for _ in range(20000):
    k = rng.randint(1, 4); c = [rng.randint(1, 2 ** rng.randint(1, 40)) * 5 ** rng.choice([0, 0, 1, 2, 3]) for _ in range(k)]
    b, d, a, st, qs = F5int(c); V = max(c); violR += d > 5 * V
    if F(d, V) > worstR[0]: worstR = (F(d, V), c, b, d)
out['f5_directed'] = dict(B=B, sets=cnt, viol_5V=viol, eq_5V=tight, gt_2V_by_branch=dict(br5), worst=[str(worst[0]), worst[1], worst[2], worst[3]],
                          random=20000, random_viol_5V=violR, random_worst=[str(worstR[0]), worstR[1], worstR[2], worstR[3]])
json.dump(out, open(os.path.join(LOG, 'ana150.json'), 'w'), indent=1, default=str)
T.append('CL6 F5-INT centres: %s' % {k: v for k, v in out['cl6'].items() if k != 'branches'})
for b, v in out['cl6']['branches'].items(): T.append('  %-8s %s' % (b, v))
T.append('CL7 A49-T01 centres: %s' % {k: v for k, v in out['cl7'].items() if k != 'branches'})
for b, v in out['cl7']['branches'].items(): T.append('  %-13s %s' % (b, v))
T.append('F5-INT directed: %s' % out['f5_directed'])
open(os.path.join(LOG, 'ana150.txt'), 'w').write('\n'.join(T) + '\n'); print('\n'.join(T))
