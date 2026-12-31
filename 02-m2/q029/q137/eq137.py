"""PT019-Q137 (Hesper, A03) eq137.py -- canonical-order check for the CL6 R12 single deletion (row 6.2).
For every natural dim L = 4 input of the Q109 chain6/chain6b/chain6s runs (u read from the v6 baseline .out files):
 Bl = M.basis_rows(L(u)) (frozen m2_first sort key (max|h|, h)); for each deletion q = 0..3 the rank-2 saturated kernel,
 x, certify2 route/witness; whether Bl[3] is the strict maximum of the sort key; whether deletion 0 ("first entry of
 the ascending order") and deletion 3 ("last row" = first entry of the descending order) give the same auxiliary
 family (same column lattice); closed acceptance 6*min(r, D-r) >= D for every witness. TEST harness, read-only.
usage: python3 -I eq137.py V6OUTDIR > eq137.out"""
import sys, os, glob, runpy
HERE = os.path.dirname(os.path.abspath(__file__))
V6OUT = sys.argv[1]
sys.argv = [os.path.join(HERE, 'chain6_v7.py'), 'none']
G = runpy.run_path(os.path.join(HERE, 'chain6_v7.py'), run_name='q137lib')
M, solve, certify2, dot = G['M'], G['solve'], G['certify2'], G['dot']
from math import gcd
n = G['n']

def key(h): return (max(map(abs, h)), h)

def hnf_cols(A):
    """canonical form of the column lattice of the 5x2 integer matrix A (row-style HNF of A^T)"""
    R = [list(c) for c in zip(*A)]
    import itertools
    # integer row reduction to echelon form
    rows = [r[:] for r in R]; out = []; col = 0
    while rows and col < len(rows[0]):
        nz = [r for r in rows if r[col] != 0]
        if not nz: col += 1; continue
        while len([r for r in rows if r[col] != 0]) > 1:
            nz = sorted([r for r in rows if r[col] != 0], key=lambda r: abs(r[col])); p = nz[0]
            for r in nz[1:]:
                q = r[col] // p[col]
                for i in range(len(r)): r[i] -= q * p[i]
        p = [r for r in rows if r[col] != 0][0]
        if p[col] < 0: p[:] = [-z for z in p]
        rows.remove(p)
        for o in out:
            q = o[col] // p[col]
            for i in range(len(o)): o[i] -= q * p[i]
        out.append(p); col += 1
    return tuple(tuple(r) for r in out)

def closed(u, a, D):
    rs = [a * v % D for v in u]; m = min(min(r, D - r) for r in rs)
    return 6 * m >= D, 6 * m == D

seen = []
for f in sorted(glob.glob(os.path.join(V6OUT, 'chain6*.out'))):
    for line in open(f):
        if 'dimL=4' in line:
            u = tuple(map(int, line.split()[0][2:].split(',')))
            seen.append((os.path.basename(f), u, line.split('R12 four drops: ')[1].strip()))
tot = dict(n=0, strictmax=0, same03=0, ok=0, eq=0, route_match=0)
print('file\tu\tBl\tkey_strict_max_last\tdrop0==drop3_family\tv6_routes\troutes(q=0..3)\twitnesses(q=0..3)\tclosed\tequalities')
for fn, u, v6r in seen:
    lv = M.lifts(list(u)); Bl = M.basis_rows(lv); assert len(Bl) == 4
    ks = [key(b) for b in Bl]; assert ks == sorted(ks)
    strict = ks[2] < ks[3]
    fams, rts, wits, cl, eqs = [], [], [], [], []
    for q in range(4):
        three = [b for k, b in enumerate(Bl) if k != q]
        Kk = M.int_kernel(three, n); A = [[Kk[c][i] for c in range(2)] for i in range(n)]; x = solve(A, list(u))
        assert M.rank_exact(A) == 2 and [dot(rw, x) for rw in A] == list(u)
        how, a_, D_, L = certify2(list(u), A, x)
        fams.append(hnf_cols(A)); rts.append(how); wits.append('%d/%d' % (a_, D_))
        c, e = closed(u, a_, D_); cl.append(c); eqs.append(e)
    tot['n'] += 1; tot['strictmax'] += strict; tot['same03'] += fams[0] == fams[3]
    tot['ok'] += all(cl); tot['eq'] += sum(eqs); tot['route_match'] += ','.join(rts) == v6r
    print('%s\t%s\t%s\t%d\t%d\t%s\t%s\t%s\t%s\t%s' % (fn, ','.join(map(str, u)), ';'.join(','.join(map(str, b)) for b in Bl),
          strict, fams[0] == fams[3], v6r, ','.join(rts), ','.join(wits), ''.join('1' if c else '0' for c in cl),
          ''.join('=' if e else '.' for e in eqs)))
print('SUMMARY inputs %d; last row strict max of key %d; drop0 family == drop3 family %d; all 4 drops closed %d; '
      'equalities (over 4 drops) %d; v6 route strings reproduced %d; distinct-family pairs (0,3) %d'
      % (tot['n'], tot['strictmax'], tot['same03'], tot['ok'], tot['eq'], tot['route_match'], tot['n'] - tot['same03']))
