"""PT019-Q224 hash224.py: python3.12 -I hash224.py RUNDIR -> per-file SHA-256 (first 16 hex) of every deterministic output of a RUN224.sh
run and one overall digest.  Same rule as q218/hash218.py (cmp211.norm reused verbatim for r/* and q/* run132 outputs: wall-clock fields
removed), plus q/ (rt224 outputs; *.cnt.json raw) and the FP1 counter files *.fp.json (raw).  Skipped: .err, *.rt.json, rc.txt."""
import sys, os, glob, hashlib
src = open('/tmp/pt019a/02-m2/q029/q211/cmp211.py').read(); ns = {}
exec(compile(src.split("def h(s)")[0].replace("RD = sys.argv[1]; ", ""), 'cmp211-norm', 'exec'), ns)
norm = ns['norm']; RD = sys.argv[1]; tot = hashlib.sha256()
for p in sorted(glob.glob(RD + '/q/*') + glob.glob(RD + '/a/*') + glob.glob(RD + '/t/*') + glob.glob(RD + '/r/*')):
    if p.endswith('.err') or p.endswith('.rt.json'): continue
    b = os.path.basename(p); txt = open(p).read()
    if '/r/' in p or '/q/' in p:
        for ext in ('.fam.tsv', '.r7.tsv', '.tsv', '.stats', '.log', '.out'):
            if b.endswith(ext): txt = norm(b[:-len(ext)], ext, txt); break
    h = hashlib.sha256(txt.encode()).hexdigest(); tot.update((os.path.relpath(p, RD) + ' ' + h + '\n').encode())
    print('%s  %s' % (h[:16], os.path.relpath(p, RD)))
print('TOTAL %s' % tot.hexdigest())
