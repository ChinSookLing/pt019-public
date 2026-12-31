"""PT019-Q143 (Hesper, A03) diagnostic only (not the v7 path): for each directed u, the auxiliary family and route under
each of the four single deletions d = 0..3 of Bl (v7 uses d = 3). certify2 from chain6_v7 (unchanged) gives route+witness.
usage: drops143.py FILE"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import chain6_v7 as V
M = V.M
for line in open(sys.argv[1]):
    u = [int(t) for t in line.split()[0].split(',')]
    Bl = M.basis_rows(M.lifts(u)); res = []
    for d in range(4):
        three = [b for t, b in enumerate(Bl) if t != d]
        K = M.int_kernel(three, 5); A = [[K[q][i] for q in range(2)] for i in range(5)]; x = V.solve(A, u)
        how, a_, D_, L = V.certify2(u, A, x)
        res.append('drop%d L=%d |x|1=%d 15L=%d %s %d/%d' % (d, L, abs(x[0]) + abs(x[1]), 15 * L, how, a_, D_))
    print('u=%s | %s' % (','.join(map(str, u)), ' | '.join(res)))
print('CHECK6 pass %d fail %d' % (V.CHK['ok'], V.CHK['bad']))
