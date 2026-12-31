"""PT019-Q126 (Hesper) long126.py = Q111 long111.py with the chain path -> cl7chain_v2 (no other change) -- directed A49 tests THROUGH THE REAL CL7 CHAIN INTERFACE (TEST).
usage: PT019_Q111_A49=v1|v2 python3 -I long111.py FAMILY OUT.tsv      (v2 = the chain binding; v1 = contrast only)
The natural chain samples never reach poly45.rule (plane-middle / plane-low = 0), so the plane branches are driven here:
  E1 = g2cl7.w6(vals): the W6 centre function of the chain itself (L25-40, real CL7.a49_select at L36 after the rebind);
       vals = the five signed values U plus a repeat of U[0] (six values, <= 5 distinct |v|, as umn_r7 hands them over).
  E2 = cl7bind.w6_time(vals6, 'certify'): exactly the call threefcl7.certify makes at L27 (W6 adapter + CL7.a49_select);
       vals6 = U plus -U[1] (sign and repeat exercise the adapter's |v| / dedupe).
  RULE = passive sys.setprofile count of poly45.rule / poly45.egcd frames during the call (proves the rule path ran).
  CERT = independent closed integer certificate of the returned t = a/D' on the original signed values: 6 min(r, D'-r) >= D'.
FAMILY fib -> Q090 plane p=(0,-1,0,1,0), q=(-1,-5,-5,-6,-8), U = F_n p - F_{n-1} q (the Q090 COUNTEREXAMPLE family, same n list as Q109)
       pl  -> the 35 plane-low inputs of Q109 (work/plane_low_inputs.tsv, d113dcf2...)
       pad -> fib U with values removed (2, 3, 4 distinct |v|) and gcd > 1 scalings: the adapter's padding / gcd recovery on long input"""
import sys, os, math, time, hashlib, platform
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'cl7chain_v2'))
fam, out = sys.argv[1], sys.argv[2]
import cl7bind as CLB, g2cl7 as G
from fractions import Fraction as F
def fib(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a
def cert(vals, t):
    a, D = t.numerator, t.denominator
    return 0 < a < D and all(6 * min(a * v % D, D - a * v % D) >= D for v in vals)
RULE, EGCD = CLB.P45.rule.__code__, CLB.P45.egcd.__code__
HITS = [0, 0]
def prof(frame, event, arg):                       # passive call counter for poly45.rule / poly45.egcd (no package object touched)
    if event == 'call':
        if frame.f_code is RULE: HITS[0] += 1
        elif frame.f_code is EGCD: HITS[1] += 1
def one(tag, vals, fn):
    n0 = len(CLB.REC); t0 = time.time(); HITS[0] = HITS[1] = 0
    sys.setprofile(prof)
    try:
        t = fn(vals); sys.setprofile(None); br = CLB.REC[-1][2] if len(CLB.REC) > n0 else '-'
        r = ['OK', br, str(int(cert(vals, t))), hashlib.sha256(str(t).encode()).hexdigest()[:16]]
    except RecursionError: sys.setprofile(None); r = ['RecursionError', '-', '-', '-']
    except Exception as e: sys.setprofile(None); r = ['EXC:' + type(e).__name__ + ':' + str(e)[:60].replace('\t', ' '), '-', '-', '-']
    return r + ['%d/%d' % tuple(HITS), '%.3f' % (time.time() - t0)]
PL = '/workspace/work/pt019/q109/work/plane_low_inputs.tsv'
cases = []
if fam in ('fib', 'pad'):
    p, q = (0, -1, 0, 1, 0), (-1, -5, -5, -6, -8)
    NS = list(range(900, 980, 10)) + list(range(980, 1011)) + list(range(1100, 1500, 50)) + list(range(1500, 5001, 500)) + [10000]
    if fam == 'pad': NS = [1000, 2000, 5000]
    for n in NS:
        U = [fib(n) * x - fib(n - 1) * y for x, y in zip(p, q)]
        if fam == 'fib': cases.append(('fib n=%d' % n, U))
        else:
            S = sorted(set(abs(v) for v in U))
            for k in (2, 3, 4): cases.append(('pad n=%d k=%d' % (n, k), S[-k:]))
            for g in (6, 10**40): cases.append(('gcd n=%d g=%s' % (n, '1e40' if g > 99 else g), [g * v for v in U]))
elif fam == 'pl':
    assert hashlib.sha256(open(PL, 'rb').read()).hexdigest().startswith('d113dcf2')
    for ln in open(PL): cases.append(('pl ' + ln.split('\t')[0], list(map(int, ln.split('\t')[0].split(',')))))
with open(out, 'w') as f:
    f.write('# %s | python %s\n' % (CLB.BIND, platform.python_version()))
    f.write('case\tbits\tE1\tE1branch\tE1cert\tE1t\tE1rule/egcd\tE1s\tE2\tE2branch\tE2cert\tE2t\tE2rule/egcd\tE2s\n')
    for tag, U in cases:
        v1 = list(U) + [U[0]]; v2 = list(U) + [-U[1 % len(U)]]
        r1 = one(tag, v1, G.w6); r2 = one(tag, v2, lambda v: CLB.w6_time(v, 'certify'))
        f.write('\t'.join([tag, str(max(abs(x) for x in U).bit_length())] + r1 + r2) + '\n'); f.flush()
print('done', fam, len(cases), dict(CLB.CNT))
