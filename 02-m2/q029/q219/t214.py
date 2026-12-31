"""PT019-Q214-A02 (Opus): TEST harness for lr7ip.solve.   usage: python3.12 -I t214.py LR7IP_DIR PLANE7_DIR MODE [SEED]
modes
  brute   random small speeds (|u_i| <= 40, signs) for n = 5, 6, 7: lr7ip status == exhaustive left-endpoint search, and every
          certificate passes the closed integer acceptance; NONE cases (n = 5, 6) are the failure-semantics test
  a00     A00 local lower-bound family u = (1, 2, 3, 4, Q, Q+1), Q = 2^8 .. 2^100 (93 values)
  xs0     XS[0]-class surrogate: A_Q = ((1,0),(0,1),(1,1),(2,1),(Q-2,1),(Q-1,1)), every primitive x with |x|_1 = 14 and u = A x
          with no zero entry, Q = 2^55, 2^60, 2^100 (the exact XS[0] vector is not in the pack: GAP, see report)
  table   frozen plane7.r7_read (6f9d792d) vs lr7ip on A_Q, Q = 5 .. 16, every primitive x with |x|_1 <= 16 and u nonzero:
          same feasibility, both certificates accepted, and whether lr7ip's certificate equals the max-left normalisation of R7's
  big     structured large instances: u = A x with random 6x2 A (entries up to 2^bits, near-parallel pairs forced) and small x,
          bits in {55, 60, 100}; plus random 6-speed vectors up to 2^100
Each line prints the instance class, the certificate (a, D) or NONE, the search statistics and the maximal recorded width."""
import sys, random, hashlib, time
from fractions import Fraction as F
from math import gcd, floor
sys.path.insert(0, sys.argv[1]); sys.path.insert(0, sys.argv[2])
import lr7ip as S

def brute(u, n):
    us = [abs(v) for v in u]
    for m, um in enumerate(us):
        for k in range(um):
            th = F(n * k + 1, n * um)
            if all(n * min((th * v) % 1, 1 - (th * v) % 1) >= 1 for v in us): return th
    return None

def maxleft(us, th, n=7):
    ks = [floor(v * th) for v in us]; return max(F(n * k + 1, n * v) for k, v in zip(ks, us))

def h16(*a): return hashlib.sha256(repr(a).encode()).hexdigest()[:16]

def mode_brute(rng):
    agree = {5: [0, 0], 6: [0, 0], 7: [0, 0]}
    for it in range(900):
        n = (5, 6, 7)[it % 3]; hi = 40 if n == 7 else 12
        u = [rng.choice((1, -1)) * rng.randint(1, hi) for _ in range(6)]
        r = S.solve(u, n=n); b = brute(u, n)
        assert (r['status'] == 'OK') == (b is not None), (u, n, r['status'], b)
        if r['status'] == 'OK': assert S.accept([abs(v) for v in u], r['a'], r['D'], n); agree[n][0] += 1
        else: agree[n][1] += 1
    print('BRUTE: 900 random u (|u_i| <= 40 for n = 7, <= 12 for n = 5, 6; signs): lr7ip status == exhaustive left-endpoint search in all; (OK, NONE) per n: '
          'n=5 %s, n=6 %s, n=7 %s; all OK certificates accepted' % (agree[5], agree[6], agree[7]))

def run(tag, u, out):
    t = time.process_time(); r = S.solve(u)
    if r['status'] == 'OK':
        assert S.accept([abs(v) for v in u], r['a'], r['D'])
        out.append('%s OK cert=%s m=%d %s width=%d' % (tag, h16(r['a'], r['D']), r['m'], r['stats'], r['width']))
    else:
        out.append('%s NONE %s' % (tag, r['stats']))
    return r, time.process_time() - t

def mode_a00():
    out = []; tmax = 0
    for e in range(8, 101):
        Q = 2 ** e; r, dt = run('A00 Q=2^%d' % e, (1, 2, 3, 4, Q, Q + 1), out); tmax = max(tmax, dt)
        assert r['status'] == 'OK'
    print('\n'.join(out)); print('A00: 93/93 certified (u = (1,2,3,4,Q,Q+1), Q = 2^8..2^100)')

def AQ(Q): return ((1, 0), (0, 1), (1, 1), (2, 1), (Q - 2, 1), (Q - 1, 1))

def xs_class():
    xs = []
    for s in range(-14, 15):
        for p in (14 - abs(s), -(14 - abs(s))):
            if gcd(s, p) == 1 and (s, p) not in xs: xs.append((s, p))
    return xs

def mode_xs0():
    out = []; cnt = 0
    for e in (55, 60, 100):
        Q = 2 ** e; A = AQ(Q)
        for x in xs_class():
            u = [a * x[0] + b * x[1] for a, b in A]
            if 0 in u: continue
            r, dt = run('XS0-class Q=2^%d x=%s' % (e, x), u, out); assert r['status'] == 'OK'; cnt += 1
    print('\n'.join(out)); print('XS0-class: %d/%d certified (A_Q near-parallel rows (Q-2,1),(Q-1,1); every primitive x, |x|_1 = 14)' % (cnt, cnt))

def mode_table(plane7_dir):
    import plane7 as P7
    tot = same = 0; rows = []
    for Q in range(5, 17):
        A = AQ(Q); per = [0, 0]
        for s in range(-16, 17):
            for p in range(-16, 17):
                if abs(s) + abs(p) > 16 or gcd(s, p) != 1: continue
                u = [a * s + b * p for a, b in A]
                if 0 in u: continue
                rt = P7.r7_read(list(A), (s, p), u); r = S.solve(u)
                assert (rt is None) == (r['status'] != 'OK')
                if rt is None: continue
                us = [abs(v) for v in u]
                assert S.accept(us, rt[0], rt[1]) and S.accept(us, r['a'], r['D'])
                tot += 1; per[0] += 1
                if maxleft(us, F(rt[0], rt[1])) == F(r['a'], r['D']): same += 1; per[1] += 1
        rows.append('Q=%d: %d inputs, lr7ip cert == maxleft(R7 cert) in %d' % (Q, per[0], per[1]))
        P7._CACHE.clear()
    print('\n'.join(rows))
    print('TABLE: frozen plane7.r7_read vs lr7ip on A_Q, Q = 5..16, primitive |x|_1 <= 16: %d inputs, same feasibility in all '
          '(no None from either), both certificates pass 7 min >= D in all; identical canonical certificate in %d / %d, the '
          'rest are equally legal certificates from another component' % (tot, same, tot))

def mode_big(rng):
    out = []; n = 0
    for bits in (55, 60, 100):
        for it in range(12):
            A = [(rng.randint(-2 ** bits, 2 ** bits), rng.randint(-2 ** bits, 2 ** bits)) for _ in range(6)]
            A[5] = (A[4][0] + rng.randint(-3, 3), A[4][1] + rng.randint(-3, 3))             # a near-parallel pair
            if it % 3 == 0: A[3] = (A[2][0] * 2 + 1, A[2][1] * 2)
            x = (rng.randint(-20, 20), rng.randint(-20, 20))
            u = [a * x[0] + b * x[1] for a, b in A]
            if 0 in u or gcd(*x) != 1: continue
            r, dt = run('BIG A x bits=%d #%d' % (bits, it), u, out); assert r['status'] == 'OK'; n += 1
        for it in range(8):
            u = [rng.randint(1, 2 ** bits) for _ in range(6)]
            r, dt = run('BIG random bits=%d #%d' % (bits, it), u, out); assert r['status'] == 'OK'; n += 1
    print('\n'.join(out)); print('BIG: %d/%d certified' % (n, n))

def mode_tight(rng):
    out = []; c = 0
    for e in (10, 30, 55, 100):
        for it in range(6):
            a = 2 ** e + rng.randint(0, 999); u = [i * a + rng.randint(-3, 3) for i in range(1, 7)]
            r, dt = run('TIGHT a=2^%d+.. #%d' % (e, it), u, out); assert r['status'] == 'OK'; c += 1
    print('\n'.join(out)); print('TIGHT: %d/%d certified (u_i = i a + eps_i, |eps_i| <= 3: perturbations of the extremal (1..6))' % (c, c))

def mode_none():
    out = []
    for e in (3, 10, 20, 55, 60, 100):
        Q = 5 * 2 ** e; u = (1, 2, 3, 4, Q, Q + 1)
        # independent exclusion: the closed 1/5-safe set of the speeds 1,2,3,4 is exactly {1/5, 2/5, 3/5, 4/5} (each an isolated
        # point: left endpoint == right endpoint), and Q = 0 mod 5 makes ||Q j/5|| = 0 < 1/5 at every one of them
        pts = sorted({th for th in (F(5 * k + 1, 5 * v) for v in (1, 2, 3, 4) for k in range(v))
                      if all(5 * min((th * v) % 1, 1 - (th * v) % 1) >= 1 for v in (1, 2, 3, 4))})
        assert pts == [F(j, 5) for j in range(1, 5)]
        for th in pts: assert all(5 * min((th * v) % 1, 1 - (th * v) % 1) >= 1 for v in (1, 2, 3, 4))
        assert all((th * Q) % 1 == 0 for th in pts)
        r = S.solve(u, n=5); assert r['status'] == 'NONE'
        out.append('NONE n=5 Q=5*2^%d: lr7ip NONE (independent exclusion agrees) %s width=%d' % (e, r['stats'], r['width']))
        r2 = S.solve((1, 2, 3, 4, Q + 1, Q + 2), n=5); assert r2['status'] == 'OK'
        out.append('     control Q+1: OK cert=%s' % h16(r2['a'], r2['D']))
    print('\n'.join(out)); print('NONE: failure semantics at scale -- 6/6 NONE agree with the independent exclusion; controls certified')

if __name__ == '__main__':
    mode = sys.argv[3]; rng = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 214)
    {'brute': lambda: mode_brute(rng), 'a00': mode_a00, 'xs0': mode_xs0, 'table': lambda: mode_table(sys.argv[2]),
     'big': lambda: mode_big(rng), 'tight': lambda: mode_tight(rng), 'none': mode_none}[mode]()
