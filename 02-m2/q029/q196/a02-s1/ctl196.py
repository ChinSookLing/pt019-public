"""PT019-Q196-A02 segment 1 TEST: plane7.py (6f9d792d..., cl7chain_v4) clip() L62 control loop and the L69 / L139 guards.
The frozen plane7.clip is wrapped (module attribute rebound) by an observer that re-runs a verbatim copy of L47-64 with
counters and asserts the identical return value.  Per clip call: n = len(poly), |out|, l0 = len(ded) after L58-61, and at L62:
length comparisons, tuple equality comparisons (short-circuited), pops, loop exits.  Per family: candidates sum_i N_i (counted
in polygons as appended outputs), clip calls.  Asserts the segment-1 lemmas: |out| <= n + 1 <= 16, pops <= 1, length compares
= 1 + pops, tuple compares = [l0 >= 2] + pops, exits = 1, clips <= 2 * sum_i N_i.
usage: python3 -I ctl196.py SRCDIR SEED FAMILIES"""
import sys, os, random, hashlib, importlib.util
from fractions import Fraction as F
SRC = sys.argv[1]; p7 = os.path.join(SRC, 'plane7.py')
assert hashlib.sha256(open(p7, 'rb').read()).hexdigest() == '6f9d792d68e634c9c48a4bc64dbd31316f45a1d3fef5342e4cbe4b6011034c1c'
sp = importlib.util.spec_from_file_location('plane7', p7); P7 = importlib.util.module_from_spec(sp); sp.loader.exec_module(P7)
orig = P7.clip
ST = dict(clips=0, empty_in=0, max_n=0, max_out=0, max_l0=0, pops=0, pop1=0, lencmp=0, tupcmp=0, exits=0, l0le1=0)

def clip_counted(poly, A, B, C):
    if not poly:
        return [], None
    out = []; f = [A * x + B * y + C for x, y in poly]
    for i in range(len(poly)):
        S, E, fs, fe = poly[i - 1], poly[i], f[i - 1], f[i]
        if fe >= 0:
            if fs < 0:
                c = fs / (fs - fe); out.append((S[0] + c * (E[0] - S[0]), S[1] + c * (E[1] - S[1])))
            out.append(E)
        elif fs >= 0:
            c = fs / (fs - fe); out.append((S[0] + c * (E[0] - S[0]), S[1] + c * (E[1] - S[1])))
    ded = []
    for P in out:
        if not ded or ded[-1] != P:
            ded.append(P)
    l0 = len(ded); lc = tc = pops = exits = 0
    while True:                                   # L62 unrolled: `while len(ded) > 1 and ded[0] == ded[-1]: ded.pop()`
        lc += 1
        if not len(ded) > 1: exits += 1; break    # short circuit: no tuple compare
        tc += 1
        if not ded[0] == ded[-1]: exits += 1; break
        ded.pop(); pops += 1
    return ded, dict(n=len(poly), out=len(out), l0=l0, lc=lc, tc=tc, pops=pops, exits=exits)

def obs(poly, A, B, C):
    r = orig(poly, A, B, C); r2, m = clip_counted(poly, A, B, C); assert r == r2
    ST['clips'] += 1
    if m is None:
        ST['empty_in'] += 1; return r
    assert m['out'] <= m['n'] + 1 <= 16 and m['pops'] <= 1 and m['lc'] == 1 + m['pops'] and m['exits'] == 1
    assert m['tc'] == (1 if m['l0'] >= 2 else 0) + m['pops']
    for k in ('n', 'out', 'l0'): ST['max_' + k] = max(ST['max_' + k], m[k])
    ST['pops'] += m['pops']; ST['pop1'] += (m['pops'] == 1); ST['lencmp'] += m['lc']; ST['tupcmp'] += m['tc']; ST['exits'] += m['exits']
    ST['l0le1'] += (m['l0'] <= 1)
    return r
P7.clip = obs

rng = random.Random(int(sys.argv[2])); fams = 0; worst_ratio = 0.0; totN = totclips = 0
while fams < int(sys.argv[3]):
    E = rng.choice([2, 3, 5, 8])
    A = [(rng.randint(-E, E), rng.randint(-E, E)) for _ in range(6)]
    if any(a == 0 and b == 0 for a, b in A) or all(A[i][0] * A[j][1] - A[i][1] * A[j][0] == 0 for i in range(6) for j in range(i + 1, 6)):
        continue
    fams += 1; before = ST['clips']
    tab = P7.polygons(tuple(A))
    # sum_i N_i: re-run layer by layer with the same function on prefixes (layer i output count = len(polygons(rows[:i])))
    SN = sum(len(P7.polygons(tuple(A[:i]))) for i in range(1, 7))
    clips_this = ST['clips'] - before
    # the prefix re-runs also call clip; count only the full run: recompute by a fresh pass
    before2 = ST['clips']; P7.polygons(tuple(A)); c_full = ST['clips'] - before2
    assert c_full <= 2 * SN, (A, c_full, SN)
    worst_ratio = max(worst_ratio, c_full / max(1, SN)); totN += SN; totclips += c_full
print('CTL196 seed=%s: %d families (entries up to 8), clip calls observed %d (incl. prefix re-runs); per clip: |out| <= n+1 <= 16, '
      'pops <= 1, length compares = 1 + pops, tuple compares = [l0 >= 2] + pops, exits = 1 -- held in all' % (sys.argv[2], fams, ST['clips']))
print('  max n %d, max |out| %d, max l0 %d; pops total %d (clips with one pop %d); length compares %d; tuple compares %d; exits %d; l0 <= 1: %d; empty input %d'
      % (ST['max_n'], ST['max_out'], ST['max_l0'], ST['pops'], ST['pop1'], ST['lencmp'], ST['tupcmp'], ST['exits'], ST['l0le1'], ST['empty_in']))
print('  full runs: clips %d, sum_i N_i %d, max clips/sum_i N_i %.4f (<= 2 asserted)' % (totclips, totN, worst_ratio))
