"""PT019-Q143 (Hesper, A03): dump the distinct relations L(u) (frozen m2_first.lifts) of each u, in the frozen basis_rows
order key (max|h|, h), marking the greedy picks Bl[0..3] and which are orthogonal to the kept plane. TEST record only.
usage: dump143.py FILE (first tsv column = u)"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, 'frozen', 'q052'))
import m2_first as M
for line in open(sys.argv[1]):
    u = [int(t) for t in line.split()[0].split(',')]
    lv = M.lifts(u); Bl = M.basis_rows(lv); S = sorted(set(lv), key=lambda h: (max(map(abs, h)), h))
    K = M.int_kernel(Bl[:3], 5)
    inP = lambda h: all(sum(a * b for a, b in zip(h, k)) == 0 for k in K)
    print('u=%s |L(u)|=%d distinct=%d in-kept-span(perp of aux plane)=%d outside=%d min key outside=%d' % (','.join(map(str, u)), len(lv), len(S),
          sum(inP(h) for h in S), sum(not inP(h) for h in S), min(max(map(abs, h)) for h in S if not inP(h))))
    for t, h in enumerate(S):
        tag = ('Bl[%d]' % Bl.index(h)) if h in Bl else ''
        print('  %4d key=%2d h=(%s) %s %s' % (t, max(map(abs, h)), ','.join(map(str, h)), 'kept-span' if inP(h) else 'OUTSIDE', tag))
