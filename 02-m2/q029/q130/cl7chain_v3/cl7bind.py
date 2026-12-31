"""PT019-Q111 (Hesper, A03) cl7bind.py -- the CL7 binding used by the Q111 chain (g2cl7 / threefcl7 / d4cl7). TEST harness.
Loads cl7load v3.1 (7272416b..., file unchanged, Q109 run copy) with:
  A49-T01 = Q109 poly45-v2 package  PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip  a67b381d...bff6  (poly45 a9ce1a4c...e44e)
  C45     = frozen R003a C45 evidence zip 39e22f4e...  (t7 da69f104...)
MANIFEST pins for the A49 package are re-set IN MEMORY only (as chain6_v6, Q109). Contrast runs only: env PT019_Q111_A49=v1
loads the frozen v0.1 zip (f2a09e12..., poly45 22fa8940..., recursive egcd) instead -- never used for the chain baselines.
Exports:
  a49_w6(S2, site)   -> CL7.a49_select on the W6-normalized five values (domain asserted: 5 strictly increasing positive, gcd 1)
  w6_time(vals, site)-> the W6 adapter (same text as g2.w6: |v|, dedupe, /gcd, pad with smallest missing, sort) + a49_w6,
                        t = t'/g, closed certificates re-checked on S2 (6 min >= D) and on the original vals (||t v|| >= 1/6);
                        out of domain (a zero value, or > 5 distinct |v|) raises A49Domain (fail closed, no stand-in fallback)
  c45_fallback(u)    -> CL7.c45_read(u) (wrapper pins Result type and 7 min >= D) for d4cl7.witness after the pair phase
Counters: CNT (per site, branch, padding, domain), REC (per call row)."""
import os, sys, math, hashlib, collections
from fractions import Fraction as F
sys.dont_write_bytecode = True
H = lambda p: hashlib.sha256(open(p, 'rb').read()).hexdigest()
Q109 = '/workspace/work/pt019/q109/run'
FROZ = '/workspace/work/pt019/q029/q099/frozen/q058'
CL7LOAD_SHA = '7272416bc0803fcafe5806f757817b9d84b4513d3858443b2739d9b4261ef4b0'
V2_ZIP = 'a67b381d087f3cf3ea6fbede520390f6fdd0c45fff6e956de06cd4507ab7bff6'
V2_POLY45 = 'a9ce1a4c46adc9ac8a968fee28c8d4385eb313295dcc01eb093284d12a53e44e'
V1_ZIP = 'f2a09e1251c71b2bb25f7f564521f0a5236eb08dd3c2d3a0cc2e2b8c5997a54a'
V1_POLY45 = '22fa89404ad921f103ef947bcfbf586f674f4f29315d3fa41eb7f74a73f946b0'
C45_ZIP = '39e22f4e8f46d6a2186b6a61e9745329a42e88521cd8cbb783fc54d0dfa1bfdd'
C45_T7 = 'da69f1048267c0ef599d2507e74465b9a84372d579a20ad78b9e2974dbc28f46'
SEL_SHA = '43310791ed25a12304fa9135481105dcfad1b810e4a62df74a607db32b5d27ad'
VAR = os.environ.get('PT019_Q111_A49', 'v2'); assert VAR in ('v1', 'v2')
sys.path.insert(0, os.path.join(Q109, 'cl7'))
import cl7load
assert H(cl7load.__file__) == CL7LOAD_SHA
RP = os.path.realpath
M = cl7load.MANIFEST
assert M['a49']['modules']['poly45'] == V1_POLY45 and M['a49']['zip_sha'] == V1_ZIP and M['c45']['zip_sha'] == C45_ZIP
M['c45']['root'] = RP(os.path.join(Q109, 'ext', 'c45', 'reader'))
M['c45']['zip'] = RP(os.path.join(Q109, 'zips', 'PT008-TF-R003a-C45-evidence-8bc9c3173b0f.zip'))
if VAR == 'v2':
    M['a49']['root'] = RP(os.path.join(Q109, 'ext', 'a49v2'))
    M['a49']['zip'] = RP(os.path.join(Q109, 'zips', 'PT019-Q109-A49-T01-selector-v0.1-poly45v2.zip'))
    M['a49']['zip_sha'] = V2_ZIP; M['a49']['modules'] = dict(M['a49']['modules'], poly45=V2_POLY45); WANT = V2_POLY45
else:
    M['a49']['root'] = RP(os.path.join(Q109, 'ext', 'a49'))
    M['a49']['zip'] = RP(os.path.join(Q109, 'zips', 'PT008-TF-R002-A49-T01-selector-v0.1-7a1392b09fb9.zip')); WANT = V1_POLY45
CL = cl7load.CL7(ns='q111' + VAR)
P45 = CL.p['a49'].mods['poly45']; SEL = CL.p['a49'].mods['selector']; T7 = CL.p['c45'].mods['t7']
assert SEL.__dict__['rule'] is P45.rule and CL.a49 is SEL and H(SEL.__file__) == SEL_SHA
assert H(P45.__file__) == WANT and H(CL.p['a49'].m['zip']) == M['a49']['zip_sha']
if VAR == 'v2': assert CL.p['a49'].src['poly45'].count(b'egcd(') == 2          # def + call in rule (iterative, no self-call)
assert CL.c45 is T7 and H(T7.__file__) == C45_T7 and H(CL.p['c45'].m['zip']) == C45_ZIP
BIND = 'Q111 CL7 BIND a49=%s poly45 %s (zip %s) | c45 t7 %s (zip %s) | cl7load %s | recursionlimit %d' % (
    VAR, H(P45.__file__), H(CL.p['a49'].m['zip']), H(T7.__file__), H(CL.p['c45'].m['zip']), H(cl7load.__file__), sys.getrecursionlimit())
sys.stderr.write(BIND + '\n')

class A49Domain(Exception):
    """input outside the A49-T01 domain after the W6 adapter (fail closed)"""

CNT = collections.Counter(); REC = []; MAXIN = collections.defaultdict(int)
def nrm(x):
    x = x - math.floor(x); return min(x, 1 - x)

def a49_w6(S2, site):
    S2 = list(S2)
    if not (len(S2) == 5 and all(type(s) is int for s in S2) and S2[0] > 0 and all(S2[k] < S2[k + 1] for k in range(4))
            and math.gcd(*S2) == 1):
        CNT[site + '.domain_error'] += 1; raise A49Domain('%s: not a strictly increasing primitive positive 5-tuple: %r' % (site, S2))
    s = CL.a49_select(tuple(S2))
    CNT[site + '.calls'] += 1; CNT[site + '.branch.' + s.branch] += 1; CNT['branch.' + s.branch] += 1
    MAXIN[site] = max(MAXIN[site], S2[-1])
    REC.append((site, ','.join(map(str, S2)), s.branch, '%d/%d' % (s.time.numerator, s.time.denominator)))
    return s

def w6_time(vals, site):
    vals = list(vals)
    if any(v == 0 for v in vals):
        CNT[site + '.out_of_domain.zero'] += 1; raise A49Domain('%s: zero value in %r' % (site, vals))
    S = sorted(set(abs(v) for v in vals))
    if len(S) > 5:
        CNT[site + '.out_of_domain.gt5'] += 1; raise A49Domain('%s: %d > 5 distinct |v| in %r' % (site, len(S), vals))
    CNT[site + '.distinct.%d' % len(S)] += 1
    g = 0
    for s in S: g = math.gcd(g, s)
    S2 = [s // g for s in S]; c = 1
    while len(S2) < 5:
        if c not in S2: S2.append(c)
        c += 1
    S2.sort()
    if len(S) < 5 or S2 != [s // g for s in S]: CNT[site + '.padded'] += 1
    if g > 1: CNT[site + '.gcd>1'] += 1
    s = a49_w6(S2, site); a, D = s.time.numerator, s.time.denominator
    assert all(6 * min(a * x % D, D - a * x % D) >= D for x in S2)             # closed certificate on S2
    t = F(a, D * g)
    assert all(nrm(t * v) >= F(1, 6) for v in vals)                             # closed 1/6 on the original values
    return t

def c45_fallback(u):
    r = CL.c45_read(tuple(u)); CNT['c45.calls'] += 1; CNT['c45.route.' + r.route] += 1
    REC.append(('c45', ','.join(map(str, u)), r.route, '%d/%d' % (r.time.numerator, r.time.denominator)))
    return r.time.numerator, r.time.denominator
