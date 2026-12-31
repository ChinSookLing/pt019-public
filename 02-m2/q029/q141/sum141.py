"""PT019-Q141 (Hesper, A03) sum141.py -- summarise logs/*.ik.jsonl (natural chain runs + directed) and re-check chain
outputs: CL6 stdout + chain.tsv byte-identical to q109/run/out, closed integer certificate 6 min(r_i, D - r_i) >= D re-done
from chain.tsv; CL7 run132 stats (identical to reference) + 7 min >= D re-done from r7.tsv. Writes logs/summary141.tsv,
logs/summary141.json and prints the tables used in PT019-Q141-A03.md."""
import json, os, glob, collections, hashlib, ast
HERE = os.path.dirname(os.path.abspath(__file__)); LOG = os.path.join(HERE, 'logs')
B6 = '/workspace/work/pt019/q109/run/out'; B7 = '/workspace/work/pt019/q137/run/out'


def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()


G = collections.OrderedDict(); runs = {}; glob_max = {}
for p in sorted(glob.glob(os.path.join(LOG, '*.ik.jsonl'))):
    lab = os.path.basename(p)[:-9]; n = 0
    chain = 'DIR' if lab == 'dir' else ('CL6v7' if lab.startswith('c6v7_') else ('CL6v6x' if lab.startswith('c6_') else 'CL7'))
    for ln in open(p):
        d = json.loads(ln); n += 1
        src = d['label'] if chain == 'DIR' else 'nat'
        key = (chain, src, d['entry'], d['site'] if chain != 'DIR' else d['up'])
        g = G.setdefault(key, dict(calls=0, inputs=set(), shapes=collections.Counter(), Rdist=collections.Counter(), Bmax=0,
                                   Tmax=0, qbits=0, bitsU=0, bitsA=0, minslackU=10 ** 9, minslackA=10 ** 9, at=None,
                                   neg_p1=0, zero_rows=0, kgtm=0, multiR=0, R0=0, ups=collections.Counter(), runs=set()))
        g['calls'] += 1; g['inputs'].add(json.dumps([d['rows_in'], d['m']])); g['shapes']['%dx%d' % (d['k'], d['m'])] += 1
        g['Rdist'][d['R']] += 1; g['Bmax'] = max(g['Bmax'], d['B']); g['qbits'] = max(g['qbits'], d['qbits'])
        g['runs'].add(lab); g['ups'][d.get('up', '')] += 1
        for r in d['rowrec']:
            if r.get('skip'): g['kgtm'] += 1; continue
            g['Tmax'] = max(g['Tmax'], r['T'])
            if r['active'] and r['p1'] < 0: g['neg_p1'] += 1
            if not r['active']: g['zero_rows'] += 1
        g['multiR'] += d['R'] >= 2; g['R0'] += d['R'] == 0
        if d['bitsU'] > g['bitsU'] or (d['bitsU'] == g['bitsU'] and d['bitsA'] > g['bitsA']):
            g['at'] = dict(R=d['R'], m=d['m'], B=d['B'], bU=d['bU'], bA=d['bA'], cf=d['cf'], inst=d['inst'])
        g['bitsU'] = max(g['bitsU'], d['bitsU']); g['bitsA'] = max(g['bitsA'], d['bitsA'])
        g['minslackU'] = min(g['minslackU'], d['slackU']); g['minslackA'] = min(g['minslackA'], d['slackA'])
        kk = (chain, d['entry'], d['R'], d['m'], d['B'])
        gm = glob_max.setdefault(kk, dict(n=0, bitsU=0, bitsA=0, bU=d['bU'], bA=d['bA'], cf=d['cf'], inst=0))
        gm['n'] += 1; gm['bitsU'] = max(gm['bitsU'], d['bitsU']); gm['bitsA'] = max(gm['bitsA'], d['bitsA']); gm['inst'] = max(gm['inst'], d['inst'])
    runs[lab] = n

# ---- chain output re-checks
chk = {}
rc = open(os.path.join(LOG, 'rc.txt')).read() if os.path.exists(os.path.join(LOG, 'rc.txt')) else ''
for lab in sorted(runs):
    if not lab.startswith(('c6_', 'c6v7_')): continue
    b = lab.split('_', 1)[1]; c = {}; base = B7 if lab.startswith('c6v7_') else B6
    for ext in ('out', 'chain.tsv', 'a49.tsv', 'f5.tsv', 'fchk.tsv', 'r12.tsv'):
        p1, p2 = os.path.join(LOG, lab + '.' + ext), os.path.join(base, b + '.' + ext)
        if os.path.exists(p2): c[ext] = (os.path.exists(p1) and sha(p1) == sha(p2))
    ok = bad = 0; p = os.path.join(LOG, lab + '.chain.tsv')
    if os.path.exists(p):
        for ln in open(p):
            f = ln.rstrip('\n').split('\t')
            u = list(map(int, f[0].split(','))); a, D = int(f[3]), int(f[4])
            m_ = min(min(a * v % D, D - a * v % D) for v in u)
            if 0 < a < D and 6 * m_ >= D: ok += 1
            else: bad += 1
    c['closed6'] = (ok, bad); chk[lab] = c
for lab in sorted(runs):
    if not lab.startswith('c7_'): continue
    b = lab[3:]; c = {}; sp = os.path.join(LOG, 'cl7', b + '.stats')
    if os.path.exists(sp):
        s = json.load(open(sp)); c['result'] = s.get('result'); c['calls'] = {k: v for k, v in s.get('calls', {}).items() if k.startswith(('r7', 'certify.calls'))}
        c['closed'] = s.get('closed'); c['status'] = s.get('status')
    ok = bad = 0; p = os.path.join(LOG, 'cl7', b + '.r7.tsv')
    if os.path.exists(p):
        for ln in open(p):
            f = ln.rstrip('\n').split('\t')
            try:
                u = list(map(int, f[0].strip('[]() ').split(','))); a, D = int(f[-2]), int(f[-1])
            except Exception:
                continue
            m_ = min(min(a * v % D, D - a * v % D) for v in u)
            if 0 < a < D and 7 * m_ >= D: ok += 1
            else: bad += 1
    c['closed7_r7tsv'] = (ok, bad); chk[lab] = c

rows = []
for (chain, src, entry, site), g in G.items():
    rows.append(dict(chain=chain, src=src, entry=entry, site=site, calls=g['calls'], inputs=len(g['inputs']),
                     shapes=dict(g['shapes']), R=dict(sorted(g['Rdist'].items())), Bmax=g['Bmax'], Tmax=g['Tmax'], qbits=g['qbits'],
                     bitsU=g['bitsU'], bitsA=g['bitsA'], at=g['at'], minslackU=g['minslackU'], minslackA=g['minslackA'],
                     neg_p1=g['neg_p1'], zero_rows=g['zero_rows'], kgtm=g['kgtm'], multiR=g['multiR'], R0=g['R0'],
                     up=dict(g['ups'].most_common(4)), runs=sorted(g['runs'])))
gm = [dict(chain=k[0], entry=k[1], R=k[2], m=k[3], B=k[4], **v) for k, v in sorted(glob_max.items())]
json.dump(dict(runs=runs, groups=rows, tiers=gm, checks=chk), open(os.path.join(LOG, 'summary141.json'), 'w'), indent=1)
with open(os.path.join(LOG, 'summary141.tsv'), 'w') as fh:
    fh.write('chain\tsrc\tentry\tsite\tcalls\tinputs\tshapes\tR\tBmax\tTmax\tqbits\tbitsU\tbitsA\tbU@max\tbA@max\tminslackU\tminslackA\tneg_p1\tzero_rows\tk>m\n')
    for r in rows:
        at = r['at'] or {}
        fh.write('\t'.join(map(str, [r['chain'], r['src'], r['entry'], r['site'], r['calls'], r['inputs'], r['shapes'], r['R'], r['Bmax'],
                                    r['Tmax'], r['qbits'], r['bitsU'], r['bitsA'], at.get('bU'), at.get('bA'), r['minslackU'],
                                    r['minslackA'], r['neg_p1'], r['zero_rows'], r['kgtm']])) + '\n')
print('runs', runs)
for r in rows:
    at = r['at'] or {}
    print('%s %-14s %-20s %-34s calls %6d in %6d sh %s R %s B %d T %d q %d U %d/%s A %d/%s slack %d/%d neg %d z %d k>m %d' % (
        r['chain'], r['src'], r['entry'], r['site'], r['calls'], r['inputs'], r['shapes'], r['R'], r['Bmax'], r['Tmax'], r['qbits'],
        r['bitsU'], at.get('bU'), r['bitsA'], at.get('bA'), r['minslackU'], r['minslackA'], r['neg_p1'], r['zero_rows'], r['kgtm']))
print('checks', json.dumps(chk))
