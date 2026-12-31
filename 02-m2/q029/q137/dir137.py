"""PT019-Q137 (Hesper, A03) dir137.py -- directed dim L = 4 inputs for the CL6 R12 single deletion (row 6.2).
Seed 137; u = sorted 5-sample of range(33, M), M in (400, 1000, 3000, 10000); kept iff distinct, gcd 1, E_6, dim L(u) = 4,
(d) all fail -- the same filter as chain6_v7.sample. Each kept u goes through chain6_v7.handle (single deletion, drop 3)
and, for comparison only, through all four deletions (v6 rule). Closed acceptance 6*min >= D on every witness.
Wall cap WALL seconds (default 900); per-M quota PER (default 15).  usage: python3 -I dir137.py [PER] [WALL] > dir137.out"""
import sys, os, runpy, random, time
HERE = os.path.dirname(os.path.abspath(__file__))
PER = int(sys.argv[1]) if len(sys.argv) > 1 else 15; WALL = int(sys.argv[2]) if len(sys.argv) > 2 else 900
sys.argv = [os.path.join(HERE, 'chain6_v7.py'), 'none']
G = runpy.run_path(os.path.join(HERE, 'chain6_v7.py'), run_name='q137lib')
M, solve, certify2, dot, handle, n = G['M'], G['solve'], G['certify2'], G['dot'], G['handle'], G['n']
from math import gcd
def closed(u, a, D):
    m = min(min(a * v % D, D - a * v % D) for v in u); return 6 * m >= D, 6 * m == D
rng = random.Random(137); t0 = time.time(); tot = dict(n=0, ok=0, eq=0, same4=0, routes={}, capped=0)
print('M\tu\troute(v7)\twitness(v7)\tclosed\tequal\tfour-drop routes\tfour-drop witnesses\tfour closed')
for Mx in (400, 1000, 3000, 10000):
    got = tries = 0
    while got < PER and tries < 20000:
        if time.time() - t0 > WALL: tot['capped'] = 1; break
        tries += 1
        u = sorted(rng.sample(range(33, Mx), 5))
        if len(set(u)) < 5: continue
        g = 0
        for v in u: g = gcd(g, v)
        if g != 1: continue
        e, _ = M.entry(u)
        if not e: continue
        lv = M.lifts(u); dl = M.rank_exact(lv) if lv else 0
        if dl != 4: continue
        df, _ = M.d_all_fail(u)
        if not df: continue
        got += 1
        before = len(G['R12REC']); log, how = handle(u, dict(lifts=lv, dimL=dl)); rec = G['R12REC'][-1]
        assert len(G['R12REC']) == before + 1 and rec[2] == 3
        a_, D_ = rec[6], rec[7]; c, q = closed(u, a_, D_)
        Bl = M.basis_rows(lv); rts, ws, cs = [], [], []
        for d in range(4):
            three = [b for k, b in enumerate(Bl) if k != d]
            Kk = M.int_kernel(three, n); A = [[Kk[cc][i] for cc in range(2)] for i in range(n)]; x = solve(A, u)
            h2, a2, D2, L = certify2(u, A, x); rts.append(h2); ws.append('%d/%d' % (a2, D2)); cs.append(closed(u, a2, D2)[0])
        tot['n'] += 1; tot['ok'] += c; tot['eq'] += q; tot['same4'] += (rts[3] == how and ws[3] == '%d/%d' % (a_, D_))
        tot['routes'][how] = tot['routes'].get(how, 0) + 1
        print('%d\t%s\t%s\t%d/%d\t%d\t%d\t%s\t%s\t%s' % (Mx, ','.join(map(str, u)), how, a_, D_, c, q, ','.join(rts), ','.join(ws),
              ''.join('1' if z else '0' for z in cs)), flush=True)
    print('# M=%d kept %d of %d tries (%.0f s)' % (Mx, got, tries, time.time() - t0), flush=True)
print('SUMMARY directed dim-4 inputs %d; v7 closed %d; equalities %d; v7 == v6 drop-3 result %d; routes %s; wall-capped %d; %.0f s'
      % (tot['n'], tot['ok'], tot['eq'], tot['same4'], tot['routes'], tot['capped'], time.time() - t0))
