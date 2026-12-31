"""PT019-Q092 TEST: on every ZR-failure line of the chain6/chain6b/chain6s logs, check the necessary sup-norm form of the
signed failure bounds (Q054-A00 sec 1-2; Q052/Q053): rank 4 |b1|_inf < 130 L, rank 3 |b1|_inf <= 30 L, with L = rho_den/30.
Note: the harness b1 is the shortest pairwise-reduced kernel vector (Q049 sec 7 IDEA), not the signed LLL/Lagrange b1."""
import re, os
HERE = os.path.dirname(os.path.abspath(__file__))
pat = re.compile(r'rank (\d): UMN-r rho=1/(\d+) \(tau=\d+\) k\(C2\)=(\d+); ZR failed \(dist [^)]*\); shortest reduced relation \|b1\|_inf=(\d+)')
for run in ('chain6', 'chain6b', 'chain6s'):
    n = ok = 0; worst = {3: 0.0, 4: 0.0}
    for ln in open(os.path.join(HERE, 'logs', run + '.out')):
        for r, den, k, h in pat.findall(ln):
            r, L, h = int(r), int(den) // 30, int(h); n += 1
            good = h < 130 * L if r == 4 else h <= 30 * L; ok += good
            worst[r] = max(worst[r], h / ((130 if r == 4 else 30) * L))
    print('%s: ZR-failure lines %d, sup-norm failure bound holds %d; worst h/bound rank4 %.4f rank3 %.4f' % (run, n, ok, worst[4], worst[3]))
