"""PT019-Q230 hash230.py: python3.12 -I -B hash230.py RUNDIR CMP211_PY -> SHA-256 (first 16 hex) of every deterministic output of a
RUN230.sh run and one TOTAL digest.  run132 outputs in q/ are normalised with cmp211.norm (wall-clock fields removed, as hash224.py);
*.w230.json, *.cnt.json, c6/*.json, c6/*.out raw.  Skipped: .err, *.rt.json, rc.txt."""
import sys, os, glob, hashlib
RD, CMP = sys.argv[1], sys.argv[2]
src = open(CMP).read(); ns = {}
exec(compile(src.split("def h(s)")[0].replace("RD = sys.argv[1]; ", ""), 'cmp211-norm', 'exec'), ns); norm = ns['norm']
tot = hashlib.sha256()
for p in sorted(glob.glob(RD + '/q/*') + glob.glob(RD + '/c6/*')):
    b = os.path.basename(p)
    if b.endswith('.err') or b.endswith('.rt.json'): continue
    txt = open(p).read()
    if '/q/' in p and not b.endswith(('.w230.json', '.cnt.json')):
        for ext in ('.fam.tsv', '.r7.tsv', '.tsv', '.stats', '.log', '.out'):
            if b.endswith(ext): txt = norm(b[:-len(ext)], ext, txt); break
    h = hashlib.sha256(txt.encode()).hexdigest(); tot.update((os.path.relpath(p, RD) + ' ' + h + '\n').encode())
    print('%s  %s' % (h[:16], os.path.relpath(p, RD)))
print('TOTAL %s' % tot.hexdigest())
