"""PT019-Q218 hash218.py: python3.12 -I hash218.py RUNDIR -> per-file SHA-256 (first 16 hex) of every deterministic output of a
RUN218.sh run and one overall digest.  a/*.txt and t/*.txt raw; r/* normalised exactly as q211/cmp211.py norm() (wall-clock fields
removed: .tsv column s, .stats wall_s / prep_s_*, .fam.tsv first 3 columns, last field of replay/dir .log lines).  .err and rc.txt skipped."""
import sys, os, glob, hashlib, importlib.util
s = importlib.util.spec_from_file_location('c211', '/tmp/pt019a/02-m2/q029/q211/cmp211.py')
src = open('/tmp/pt019a/02-m2/q029/q211/cmp211.py').read(); ns = {}
exec(compile(src.split("def h(s)")[0].replace("RD = sys.argv[1]; ", ""), 'cmp211-norm', 'exec'), ns)   # reuse norm() verbatim
norm = ns['norm']; RD = sys.argv[1]; tot = hashlib.sha256()
for p in sorted(glob.glob(RD + '/a/*.txt') + glob.glob(RD + '/t/*.txt') + glob.glob(RD + '/r/*')):
    if p.endswith('.err'): continue
    b = os.path.basename(p); txt = open(p).read()
    if '/r/' in p:
        for ext in ('.fam.tsv', '.r7.tsv', '.tsv', '.stats', '.log', '.out'):
            if b.endswith(ext): txt = norm(b[:-len(ext)], ext, txt); break
    h = hashlib.sha256(txt.encode()).hexdigest(); tot.update((os.path.relpath(p, RD) + ' ' + h + '\n').encode())
    print('%s  %s' % (h[:16], os.path.relpath(p, RD)))
print('TOTAL %s' % tot.hexdigest())
