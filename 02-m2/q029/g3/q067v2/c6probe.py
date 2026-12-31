"""PT019-Q067-A03-v2 c6 probe (Hesper). TEST ONLY. Checks the Q070-A00 §2 c6 statement on real C45 calls:
  S <= SB := sum_{i=1}^{n-1} (Q^i d_i(B0) - 1),  d_i from the UNSCALED initial projected Gram of each lll_pairs call,
  Q = common denominator (lcm of entry denominators) of that Gram;  rounds <= 2S+n-1;  nonzero size-reduction row ops <= (n-1)*rounds.
C45 is loaded through cl7load v2 (verified bytes). In this test process only, the module attribute q4.lll_pairs is wrapped:
the wrapper runs the frozen function (result used by C45) and an instrumented line-for-line clone of q4.py L42-51 (counters
added), asserts identical output, and checks Q^i d_i integral at start and Q*Gram integral after every round.
usage: python3 -I -B c6probe.py PROF1 COUNT"""
import sys, os, random
from fractions import Fraction as F
from math import lcm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cl7load
J = cl7load.CL7(ns='c6'); q4 = J.p['c45'].mods['q4']; ORIG = q4.lll_pairs; dot, gso = q4.dot, q4.gso
STAT = dict(calls=0, maxS=0, maxSB_log10=0.0, max_rounds=0, max_rowops=0, viol=0, n_hist={}, minslack=None, ex=None)

def det(M):
    M = [list(r) for r in M]; n = len(M); d = F(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None: return F(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]; M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return d

def clone(P, U, delta, Q):
    P = [list(p) for p in P]; U = [list(u) for u in U]; k = 1; S = rounds = rowops = 0
    while k < len(P):
        rounds += 1
        Bs, mu = gso(P)
        for j in range(k - 1, -1, -1):
            q = round(mu[k][j])
            if q:
                P[k] = [a - q * b for a, b in zip(P[k], P[j])]; U[k] = [a - q * b for a, b in zip(U[k], U[j])]; Bs, mu = gso(P)
                rowops += 1
        if dot(Bs[k], Bs[k]) >= (delta - mu[k][k - 1] ** 2) * dot(Bs[k - 1], Bs[k - 1]): k += 1
        else: P[k], P[k - 1] = P[k - 1], P[k]; U[k], U[k - 1] = U[k - 1], U[k]; k = max(k - 1, 1); S += 1
        assert all((Q * dot(a, b)).denominator == 1 for a in P for b in P), 'Q*Gram left Z'
    return (P, U), S, rounds, rowops

def wrapped(P, U, delta):
    out = ORIG(P, U, delta); n = len(P)
    G = [[dot(a, b) for b in P] for a in P]; Q = 1
    for r in G:
        for x in r: Q = lcm(Q, x.denominator)
    dd = [det([row[:i] for row in G[:i]]) for i in range(1, n)]
    sc = [Q ** i * d for i, d in zip(range(1, n), dd)]
    assert all(x.denominator == 1 and x >= 1 for x in sc), 'Q^i d_i not a positive integer'
    SB = sum(int(x) - 1 for x in sc)
    res, S, rounds, rowops = clone(P, U, delta, Q)
    assert res == out, 'instrumented clone differs from frozen lll_pairs'
    ok = S <= SB and rounds <= 2 * S + n - 1 and rowops <= (n - 1) * rounds
    st = STAT; st['calls'] += 1; st['viol'] += (not ok); st['maxS'] = max(st['maxS'], S)
    st['max_rounds'] = max(st['max_rounds'], rounds); st['max_rowops'] = max(st['max_rowops'], rowops)
    st['n_hist'][n] = st['n_hist'].get(n, 0) + 1
    lg = len(str(SB)) - 1 if SB > 0 else 0; st['maxSB_log10'] = max(st['maxSB_log10'], lg)
    if S and (st['minslack'] is None or SB / S < st['minslack'][0]): st['minslack'] = (SB / S, S, SB, Q, n)
    if st['ex'] is None and S >= 3: st['ex'] = dict(n=n, Q=Q, d=[str(x) for x in dd], Qid=[int(x) for x in sc], SB=SB, S=S, rounds=rounds, rowops=rowops)
    return out
q4.lll_pairs = wrapped

prof = [tuple(map(int, l.split()[1:])) for l in open(sys.argv[1]) if l.startswith('U ')][:int(sys.argv[2])]
rng = random.Random(6703); rnd = []
for bits in (12, 20, 30):
    while sum(1 for _ in rnd) < {12: 60, 20: 120, 30: 180}[bits]:
        u = tuple(sorted(rng.sample(range(1, 2 ** bits), 6))); rnd.append(u)
for label, ins in (('prof1.out entries 1..%d (R12 inputs)' % len(prof), prof), ('random 6-tuples <2^12/2^20/2^30 (seed 6703, 60 each)', rnd)):
    for k in STAT: STAT[k] = {} if k == 'n_hist' else (None if k in ('minslack', 'ex') else 0)
    for u in ins: J.c45_read(u)
    print('C6 %s: C45 calls %d, lll_pairs calls %d (n hist %s); violations %d; max swaps S=%d, max rounds=%d, max nonzero row ops=%d; '
          'max SB ~1e%d; tightest SB/S=%.3g (S=%d, SB=%d, Q=%d, n=%d); example %s'
          % (label, len(ins), STAT['calls'], dict(sorted(STAT['n_hist'].items())), STAT['viol'], STAT['maxS'], STAT['max_rounds'],
             STAT['max_rowops'], STAT['maxSB_log10'], *(STAT['minslack'] or (0, 0, 0, 0, 0)), STAT['ex']))
    assert STAT['viol'] == 0
print('# Q^i d_i positive integers at every call; Q*Gram integral after every round; clone == frozen output; RESULT TEST')
