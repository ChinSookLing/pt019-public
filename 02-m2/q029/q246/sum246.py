"""PT019-Q246 sum246.py: aggregate k246 tsv files of one run directory -> deterministic summary (stdout).
usage: python3 -I sum246.py RUNDIR"""
import sys, os, glob
D = sys.argv[1]; JOBS = ['chain6', 'chain6b', 'chain6s', 'edge', 'zr7', 'zr8']
rows = []
for j in JOBS:
    L = open(os.path.join(D, j + '.tsv')).read().split('\n'); hdr = L[0].split('\t')
    for ln in L[1:]:
        if ln: d = dict(zip(hdr, ln.split('\t'))); d['job'] = j; rows.append(d)
I = lambda d, k: int(d[k]) if d[k] != '' else None
print('PT019-Q246 summary; records %d' % len(rows))
for j in JOBS:
    R = [d for d in rows if d['job'] == j]
    c = {}
    for d in R: c[(d['site'], d['r'])] = c.get((d['site'], d['r']), 0) + 1
    print('job %-8s records %5d  by (site, r): %s' % (j, len(R), dict(sorted(c.items()))))
groups = {}
for d in rows:
    groups.setdefault((d['site'], int(d['r']), 'stress' if d['job'].startswith('zr') else 'chain'), []).append(d)
print('\nsite\tr\tsrc\tcalls\tdistinct_x\tmax_sx\tmax_n2bits\tprim_yes\tprim_no\tmax_sE\tmax_sR\tmax_sdur\tmax_sout\tcrossE_ok\tcrossR_ok'
      '\tsx>halfE\tsx>halfSite\tsx>mbE\tsx>mbR\tmin(halfSite-sx)\tmin(halfE-sx)\tmin(mbR-sx)\tsE>siteS')
SITE_S = {3: 12, 2: 13}
for key in sorted(groups):
    G = groups[key]; site, r, src = key; k = r - 1
    mx = lambda q: max(I(d, q) for d in G if I(d, q) is not None)
    cnt = lambda f: sum(1 for d in G if f(d))
    print('\t'.join(map(str, [site, r, src, len(G), len({d['x'] for d in G}), mx('sx'), mx('n2bits'),
        cnt(lambda d: d['g'] == '1'), cnt(lambda d: d['g'] != '1'), mx('sE'), mx('sR'), mx('sdur'), mx('sout'),
        cnt(lambda d: d['crossE'] == '1'), cnt(lambda d: d['crossR'] == '1'),
        cnt(lambda d: I(d, 'sx') > I(d, 'halfE')), cnt(lambda d: I(d, 'sx') > I(d, 'halfSite')),
        cnt(lambda d: I(d, 'sx') > I(d, 'mbE')), cnt(lambda d: I(d, 'sx') > I(d, 'mbR')),
        min(I(d, 'halfSite') - I(d, 'sx') for d in G), min(I(d, 'halfE') - I(d, 'sx') for d in G),
        min(I(d, 'mbR') - I(d, 'sx') for d in G), cnt(lambda d: I(d, 'sE') > SITE_S[k])])))
print('\nnon-primitive x (site, r, job, x, gcd):')
bad = [d for d in rows if d['g'] != '1']
for d in bad: print('  %s r=%s %s x=%s g=%s' % (d['site'], d['r'], d['job'], d['x'], d['g']))
if not bad: print('  none')
# L424 x vs its R2 x in the same chain step: each B5/B7 record must be preceded by an R2 record with the same x
seq_ok = seq_bad = 0
for j in JOBS:
    R = [d for d in rows if d['job'] == j]
    for i, d in enumerate(R):
        if d['site'] != 'R2':
            p = next((R[t] for t in range(i - 1, -1, -1) if R[t]['site'] == 'R2'), None)
            if p is not None and p['x'] == d['x'] and p['sE'] == d['sE'] and p['sR'] == d['sR']: seq_ok += 1
            else: seq_bad += 1
print('\nL424 x == x of the preceding zrd4 L74 call (same step), same int_kernel width and same Mrel width: ok %d, not %d' % (seq_ok, seq_bad))
# s_x histogram per L424 site (chain only)
for site in ('B5-chain', 'B7'):
    for r in (4, 3):
        G = [d for d in rows if d['site'] == site and int(d['r']) == r]
        if not G: continue
        h = {}
        for d in G: h[int(d['sx'])] = h.get(int(d['sx']), 0) + 1
        hs = {}
        for d in G: hs[(int(d['sE']), int(d['sR']))] = hs.get((int(d['sE']), int(d['sR'])), 0) + 1
        print('hist %s r=%d s_x: %s | (sE, sR): %s' % (site, r, dict(sorted(h.items())), dict(sorted(hs.items()))))
