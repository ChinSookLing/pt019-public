"""PT019-Q154 (Hesper): auxiliary replay over Q150 *.d0.jsonl.gz, for what selfcheck152 file mode cannot see from the Q150 field
set (Q150 records carry t as numerator 'a' / denominator 'D0', no 't' key).  Asserts per record:
  t = a/D0 reduced, 0 < t < 1 (W premise); 'd' == D0; CL6: D0 <= 5V (count equality);
  CL7: g, S2 per W6 normalisation; unified geometric bound D0 <= 24 g ||U||^2 (geometric branches);
       branch bound g*delta*||U||^2; finite D0 <= g*D_tab; ratio m = D0/gcd(D0, g||U||^2).
usage: python3 -I aux154.py FINITE_JSON LOG..."""
import sys, json, gzip
from fractions import Fraction as F
from math import gcd
DELTA = {'rank4': 2, 'rank3-Z14': 2, 'middle-babai': 2, 'rank3': 5, 'rank2': 12, 'rank1': 24}
fin = json.load(open(sys.argv[1])); times = [F(*t) for t in fin['times']]
dtab = max(t.denominator for t in times); assert all(0 < t < 1 for t in times)
print('finite.json: entries %d  D_tab %d  all in (0,1): True  argmax %s' % (len(times), dtab, [str(t) for t in times if t.denominator == dtab][:3]))
def s2_of(v):
    g = 0
    for x in v: g = gcd(g, x)
    vals = {abs(x) // g for x in v}; f = 1
    while len(vals) < 5: vals.add(f); f += 1
    return g, tuple(sorted(vals))
agg = {}
def up(k, x): agg[k] = max(agg.get(k, x), x)
def add(k): agg[k] = agg.get(k, 0) + 1
for p in sys.argv[2:]:
    for ln in gzip.open(p, 'rt'):
        if not ln.strip(): continue
        d = json.loads(ln); a, D0 = d['a'], d['D0']; t = F(a, D0)
        assert t.denominator == D0 and 0 < t < 1 and d['d'] == D0, d
        add('t_in_01'); V = max(abs(x) for x in d['v'])
        if d['chain'] == 'CL6':
            assert D0 <= 5 * V; add('CL6'); add('CL6_eq5V') if D0 == 5 * V else None
            add('CL6_gt2V') if D0 > 2 * V else None; continue
        g, U = s2_of(d['v']); assert g == d['g'] and list(U) == d['S2']; n2 = sum(x * x for x in U); br = d['branch']
        add('CL7_' + br)
        if br == 'finite':
            assert D0 <= g * dtab; up('fin_maxD0', D0); up('fin_maxD0_over_gDtab_x1e6', 10**6 * D0 // (g * dtab)); continue
        assert D0 <= 24 * g * n2, ('unified', d); assert D0 <= DELTA[br] * g * n2, ('branch', d)
        up('m_' + br, D0 // gcd(D0, g * n2)); up('ratio_branch_x1e6_' + br, 10**6 * D0 // (DELTA[br] * g * n2))
        up('ratio_24_x1e6_' + br, 10**6 * D0 // (24 * g * n2)); up('maxD0_' + br, D0)
        if D0 > 10 * V: add('CL7_gt10V')
for k in sorted(agg): print('  %-34s %s' % (k, agg[k]))
print('AUX VIOLATIONS 0')
