"""PT019-Q211 cmp211.py: python3 -I cmp211.py RUNDIR -> compares a RUN211R.sh output dir with the frozen cl7chain_v4 logs of Q132
(q132/logs, frozen run of 2026-12) and the frozen-vs-v5 mode outputs (m_old_* vs m_v5_*).  Wall-clock fields are removed before
comparing (.tsv column s, .stats wall_s / prep_s_*, .fam.tsv prep_s_v3, last field of replay/dir progress lines); everything else
byte for byte.  Prints a deterministic report (no timings) and, per job, the Q211 V5 BIND shadow counters from .err."""
import sys, os, json, hashlib, glob, re
RD = sys.argv[1]; FZ = '/tmp/pt019a/02-m2/q029/q132/logs'
JOBS = ['replay45', 'replay46', 'edge', 'w6', 'stress', 'dir4', 'dir5', 'chain46', 'chain45']
def rd(p): return open(p).read() if os.path.exists(p) else None
def norm(job, ext, s):
    if s is None: return None
    if ext == '.tsv':
        L = [l.split('\t') for l in s.split('\n')]; i = L[0].index('s'); return '\n'.join('\t'.join(c[:i] + c[i + 1:]) if len(c) > i else '\t'.join(c) for c in L)
    if ext == '.fam.tsv': return '\n'.join('\t'.join(l.split('\t')[:3]) for l in s.split('\n'))
    if ext == '.stats':
        d = json.loads(s)
        for k in ('wall_s', 'prep_s_total', 'prep_s_max'): d.pop(k, None)
        return json.dumps(d, indent=1, sort_keys=True)
    if ext == '.log' and (job.startswith('replay') or job.startswith('dir')): return '\n'.join(l.rsplit(' ', 1)[0] for l in s.split('\n'))
    return s
def h(s): return hashlib.sha256(s.encode()).hexdigest()[:16] if s is not None else 'missing'
print('== A: RUN132.sh / RUN132b.sh (dir4, dir5) through swap211.py vs frozen q132/logs')
for j in JOBS:
    parts = []
    for ext in ('.out', '.log', '.tsv', '.stats', '.fam.tsv', '.r7.tsv'):
        a, b = norm(j, ext, rd(os.path.join(RD, j + ext))), norm(j, ext, rd(os.path.join(FZ, j + ext)))
        if a is None and b is None: continue
        same = a == b; parts.append('%s %s' % (ext, 'same' if same else 'DIFF(v5 %s / frozen %s)' % (h(a), h(b))))
        if not same and a is not None and b is not None and ext in ('.tsv', '.out', '.log'):
            al, bl = a.split('\n'), b.split('\n')
            dl = [i for i in range(max(len(al), len(bl))) if (al[i] if i < len(al) else None) != (bl[i] if i < len(bl) else None)]
            parts[-1] += ' lines %d/%d differ %s' % (len(dl), max(len(al), len(bl)), dl[:12])
    err = rd(os.path.join(RD, j + '.err')) or ''
    bind = re.findall(r'Q211 V5 BIND .*', err); done = re.findall(r'done \S+ wall \S+ (.*)', err)
    print('%-9s %s' % (j, ' | '.join(parts)))
    print('          v5 result %s' % (done[0] if done else 'NO done line'))
    print('          %s' % (bind[0].split('| ')[1] if bind else 'NO BIND line'))
print('== B: Q210 T3b frozen modes/seeds, frozen cl7chain_v4 (old) vs cl7chain_v5-test (v5), stdout')
for p in sorted(glob.glob(os.path.join(RD, 'm_old_*.out'))):
    q = p.replace('m_old_', 'm_v5_'); a, b = rd(p), rd(q)
    print('%-22s old %s v5 %s %s lines %d' % (os.path.basename(p)[6:-4], h(a), h(b), 'identical' if a == b else 'DIFFER', a.count('\n')))
rc = rd(os.path.join(RD, 'rc.txt')) or ''
print('== rc: ' + ' '.join(re.sub(r' wall=\d+s', '', l) for l in rc.split('\n') if l))
