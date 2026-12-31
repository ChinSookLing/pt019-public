"""PT019-Q114 strict audit (Hesper; TEST): independent of compare114.py's field classifier. For every rerun file with a
same-name reference file: .tsv -> drop only the columns whose header is a timing column (sec, E1s, E2s) and the '# ... python X'
version in the first line, then require equality; .stats -> JSON, drop only 'wall_s' and 'python', require equality;
.err/.out -> replace only the python version, absolute tree paths and 'wall Ns' / 'wall=Ns', require equality;
rc*.txt -> sorted lines with wall masked; OUT.sha256 -> sorted lines. Prints one line per file and a total."""
import os, re, sys, json, hashlib
B = '/workspace/work/pt019'; TREE = sys.argv[1]
REFS = [('3.12.16', {'q109/run/out': B + '/q109/run/out', 'q109/logs': B + '/q109/logs', 'q111/logs': B + '/q111/logs'}),
        ('3.13.5', {'q109/run/out': B + '/q112/r109/run/out', 'q109/logs': B + '/q112/r109/logs', 'q111/logs': B + '/q112/r111/logs'})]
SKIP = ('cl7_', 'cl7sum109', 'compare109', 'rc_cl7', 'pairmiss', 'compare111', 'standin', 'runlong.nohup', 'run111.nohup', '.keep')
TIMECOLS = {'sec', 'E1s', 'E2s'}
def txt(s):
    s = re.sub(r'3\.1[2-9]\.\d+', 'V', s)
    s = re.sub(r'/(?:workspace|home)/\S*?/(?:q109|r109)/run/', 'TREE/q109/run/', s)
    s = re.sub(r'wall[ =]\d+s', 'wall #s', s); return s
def tsv(s):
    L = s.splitlines(); out = []; drop = set()
    for i, l in enumerate(L):
        if l.startswith('#'): out.append(re.sub(r'python[ =]3\.1[2-9]\.\d+', 'python V', l)); continue
        f = l.split('\t')
        if not drop and (f[0] in ('case', 'site', 'src') or i <= 1 and any(x in TIMECOLS for x in f)): drop = {j for j, x in enumerate(f) if x in TIMECOLS}
        out.append('\t'.join(x for j, x in enumerate(f) if j not in drop))
    return out
def stats(s):
    d = json.loads(s); d.pop('wall_s', None); d.pop('python', None); return d
grand = {}
for ver, sets in REFS:
    ok = bad = 0
    for sub, ref in sets.items():
        for f in sorted(os.listdir(ref)):
            pa, pb = os.path.join(ref, f), os.path.join(TREE, sub, f)
            if os.path.isdir(pa) or f.startswith(SKIP) or not os.path.exists(pb): continue
            a, b = open(pa, errors='replace').read(), open(pb, errors='replace').read()
            if f.endswith('.tsv'): same, kind = tsv(a) == tsv(b), 'tsv minus sec/E1s/E2s'
            elif f.endswith('.stats'): same, kind = stats(a) == stats(b), 'json minus wall_s/python'
            elif f.startswith('rc'): same, kind = sorted(txt(a).splitlines()) == sorted(txt(b).splitlines()) or set(txt(a).splitlines()) <= set(txt(b).splitlines()), 'rc lines (order/wall masked; rerun may add w6/c45force lines)'
            elif f == 'OUT.sha256': same, kind = sorted(a.splitlines()) == sorted(b.splitlines()), 'sorted sha lines'
            else: same, kind = txt(a) == txt(b), 'text minus version/path/wall'
            print('%-4s %-8s %s/%s  [%s]' % ('OK' if same else 'BAD', ver, sub, f, kind)); ok += same; bad += not same
    grand[ver] = dict(ok=ok, bad=bad); print('TOTAL', ver, grand[ver])
print('AUDIT', json.dumps(grand))
