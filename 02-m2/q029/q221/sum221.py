"""PT019-Q221 sum221.py: python3.12 -I sum221.py RUNDIR -> deterministic summary of a RUN221.sh run (hashed via sum221_hN.txt):
 (A) the test221 dir 5 receipt summary line; (B) per runtime job and config: wrapper counts (lr7ip.solve, plane7.r7_read,
 plane7.family_prep), table-exit calls from .r7.tsv, distinct full input u, distinct (A, x, u), distinct A (family), max repeats of
 one u; v6 vs v5 table-exit (u, A, x) sequence; each normalised job output vs the archived run of the same config
 (v6: q218/runs/h1/r, v5: q211/reg/run1).  No wall-clock or memory value is read here (see time221.py)."""
import sys, os, json, ast, collections, importlib.util
RD = sys.argv[1]; R = '/tmp/pt019a/02-m2/q029'
src = open(R + '/q211/cmp211.py').read(); ns = {}
exec(compile(src.split("def h(s)")[0].replace("RD = sys.argv[1]; ", ""), 'cmp211-norm', 'exec'), ns); norm = ns['norm']
REF = {'v6': R + '/q218/runs/h1/r', 'v5': R + '/q211/reg/run1'}
def rd(p): return open(p).read() if os.path.exists(p) else None
def r7rows(p):
    t = rd(p)
    if t is None: return None
    out = []
    for l in t.split('\n')[1:]:
        c = l.split('\t')
        if len(c) == 5: out.append((tuple(ast.literal_eval(c[0])), tuple(tuple(r) for r in ast.literal_eval(c[1])), tuple(ast.literal_eval(c[2])), int(c[3]), int(c[4])))
    return out
print('== A dir 5 per-site C_ok (a/dir5_cok.txt)')
for l in open(RD + '/a/dir5_cok.txt'):
    if l.startswith('== SUMMARY') or l.startswith('   total'): print(l.rstrip())
print('== B runtime-reconciliation jobs: deterministic counts')
seq = {}
for job in ('edge', 'replay45', 'xs0_55', 'xs0_60', 'xs0_100'):
    for cfg in ('v6', 'v5'):
        d = os.path.join(RD, 'r', cfg); c = rd(os.path.join(d, job + '.cnt.json'))
        if c is None: continue
        c = json.loads(c); line = '%-9s %s counts %s exit %s' % (job, cfg, c['counts'], c['exit'])
        rows = r7rows(os.path.join(d, job + '.r7.tsv'))
        if rows is not None:
            U = collections.Counter(r[0] for r in rows); AXU = collections.Counter(r[:3] for r in rows); Af = collections.Counter(r[1] for r in rows)
            line += ' | table-exit calls %d distinct u %d (calls sharing an earlier identical u %d, max repeats of one u %d) distinct (A,x,u) %d distinct A %d' % (
                len(rows), len(U), len(rows) - len(U), max(U.values(), default=0), len(AXU), len(Af))
            seq[(job, cfg)] = [r[:3] for r in rows]
            line += ' | certs distinct (a,D) %d' % len(set(r[3:] for r in rows))
        same = []
        for ext in ('.out', '.log', '.tsv', '.stats', '.r7.tsv', '.fam.tsv'):
            a, b = rd(os.path.join(d, job + ext)), rd(os.path.join(REF[cfg], job + ext))
            if a is None and b is None: continue
            same.append('%s %s' % (ext, 'same' if norm(job, ext, a) == norm(job, ext, b) else 'DIFF'))
        if same: line += ' | vs archived %s run (%s): %s' % (cfg, os.path.relpath(REF[cfg], R), ', '.join(same))
        print(line)
for job in ('edge', 'replay45'):
    if (job, 'v6') in seq and (job, 'v5') in seq:
        print('%-9s table-exit (u, A, x) sequence v6 == v5: %s (%d / %d calls)' % (job, seq[(job, 'v6')] == seq[(job, 'v5')], len(seq[(job, 'v6')]), len(seq[(job, 'v5')])))
