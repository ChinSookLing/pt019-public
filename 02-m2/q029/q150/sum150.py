"""PT019-Q150 (Hesper, A03) sum150.py -- aggregate drive150 logs (C45 reachability + centre denominators). stdlib only.
Writes logs/summary150.json and logs/summary150.txt."""
import json, gzip, os, glob, collections
from fractions import Fraction as F
LOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'logs')
labs = sorted(os.path.basename(p)[:-9] for p in glob.glob(os.path.join(LOG, '*.c45.json')))
out = dict(c45={}, d0={}, rc=open(os.path.join(LOG, 'rc.txt')).read().splitlines())
T = []
for lab in labs:
    c = json.load(open(os.path.join(LOG, lab + '.c45.json')))
    ph = collections.Counter(); pairs = collections.Counter(); qual = collections.Counter()
    for phase, f, q, ln, n in c['counts']:
        ph[phase] += n; qual[(phase, f + ':' + q)] += n
        if f == 'pairs.py': pairs[(phase, q)] += n
    ik_load = sum(n for (p, q), n in pairs.items() if p == 'load' and q.startswith('int_kernel'))
    ik_run = sum(n for (p, q), n in pairs.items() if p != 'load' and q.startswith('int_kernel'))
    pcall = [x for x in c['callers'] if x[1].startswith('pairs.py:')]
    out['c45'][lab] = dict(rc=c['rc'], wall=c['wall'], starts=dict(ph), run_phase_c45_defs=sorted({q for (p, q) in qual if p == 'run'}),
                           pairs=dict(('%s:%s' % k, v) for k, v in pairs.items()), int_kernel_load=ik_load, int_kernel_run=ik_run,
                           pairs_callers=pcall, pairs_modules=c['pairs_modules'], n_c45_codeobjs_load=len({q for (p, q) in qual if p == 'load'}))
    T.append('C45 %-14s rc %s | C45 starts %s | load-phase code objects %d | run-phase C45 defs %s | pairs %s | int_kernel load %d run %d | pairs body caller %s' % (
        lab, c['rc'], dict(ph), out['c45'][lab]['n_c45_codeobjs_load'], out['c45'][lab]['run_phase_c45_defs'] or '0',
        dict(pairs), ik_load, ik_run, [x[2] for x in pcall]))
    rows = [json.loads(l) for l in gzip.open(os.path.join(LOG, lab + '.d0.jsonl.gz'), 'rt')]
    misc = json.load(open(os.path.join(LOG, lab + '.misc.json')))
    g = collections.defaultdict(list)
    for r in rows: g[(r['chain'], r['site'].split('%')[0], r['branch'])].append(r)
    agg = {}
    for k, rs in sorted(g.items()):
        chain = k[0]
        if chain == 'CL6':
            ratio = max(r['D0'] / (2 * r['V']) for r in rs); viol = sum(not r['le2V'] for r in rs)
            r5 = max(F(r['D0'], r['V']) for r in rs)
        else:
            ratio = max(r['D0'] / (10 * r['V']) for r in rs); viol = sum(not r['le10V'] for r in rs)
            r5 = max(F(r['D0'], r['V']) for r in rs)
        worst = max(rs, key=lambda r: r['D0'] / r['V'])
        agg['|'.join(k)] = dict(n=len(rs), distinct=len({(tuple(r['v']), r['D0']) for r in rs}), maxD0=max(r['D0'] for r in rs),
            maxV=max(r['V'] for r in rs), max_D0_over_bound=round(ratio, 4), violations_bound=viol,
            max_D0_over_V=str(r5), max_D0_over_V_float=round(float(r5), 4),
            div=sum(bool(r.get('div')) for r in rs), firsthit=sum(bool(r.get('firsthit')) for r in rs),
            lrc_missing=sum(r.get('lrc_D') is None for r in rs),
            le2max=(sum(bool(r.get('le2max')) for r in rs) if chain == 'CL7' else None),
            worst=dict((kk, worst.get(kk)) for kk in ('v', 'V', 'g', 'S2', 'a', 'd', 'D0', 'lrc_c', 'lrc_D')))
    out['d0'][lab] = dict(rows=len(rows), groups=agg, a49_noncentre=misc['a49_other'], lrc_capped=misc['lrc_capped'])
    for k, a in agg.items():
        T.append('D0  %-14s %-34s n %5d distinct %4d | maxV %6d maxD0 %8d | D0/bound max %9.4f viol %5d | D0/V max %9.4f | D0|D %5d | first-hit %5d%s' % (
            lab, k, a['n'], a['distinct'], a['maxV'], a['maxD0'], a['max_D0_over_bound'], a['violations_bound'], a['max_D0_over_V_float'],
            a['div'], a['firsthit'], '' if a['le2max'] is None else ' | <=2max(V,5g) %d' % a['le2max']))
# totals per chain
tot = collections.defaultdict(lambda: collections.Counter()); mx = collections.defaultdict(float); mxv = collections.defaultdict(lambda: F(0))
for lab, d in out['d0'].items():
    for k, a in d['groups'].items():
        ch, site, br = k.split('|'); key = ch + '|' + ('F5-INT' if ch == 'CL6' else 'A49-T01') + '|' + site
        tot[key]['n'] += a['n']; tot[key]['viol'] += a['violations_bound']; tot[key]['div'] += a['div']; tot[key]['firsthit'] += a['firsthit']
        mx[key] = max(mx[key], a['max_D0_over_bound']); mxv[key] = max(mxv[key], F(a['max_D0_over_V']))
out['totals'] = {k: dict(v, max_D0_over_bound=mx[k], max_D0_over_V=str(mxv[k])) for k, v in tot.items()}
T.append('--- totals (chain|source|site) ---')
for k, v in sorted(out['totals'].items()): T.append('%-34s %s' % (k, v))
json.dump(out, open(os.path.join(LOG, 'summary150.json'), 'w'), indent=1)
open(os.path.join(LOG, 'summary150.txt'), 'w').write('\n'.join(T) + '\n'); print('\n'.join(T))
