"""PT019-Q112: byte-for-byte compare of the CPython 3.13.5 rerun (q112/r109, q112/r111) against the 3.12.16 logs (q109, q111).
For every file present in the 3.12 reference set: IDENTICAL (bytes equal) or DIFFERENT; for DIFFERENT files a normalized
compare is also done (python version string 3.13.5->3.12.16, path q112/r10x->q10x, and wall/time fields masked) and the remaining differing lines are listed."""
import os, re, hashlib, sys
B = '/workspace/work/pt019'
SETS = [('q109/run/out', 'q112/r109/run/out'), ('q109/logs', 'q112/r109/logs'), ('q111/logs', 'q112/r111/logs')]
SKIP = {'q109/logs': ('cl7_', 'cl7sum109', 'compare109', 'rc_cl7'), 'q111/logs': ('pairmiss', 'compare111', 'standin', 'runlong.nohup', 'run111.nohup')}
def H(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def norm(s):
    s = s.replace('3.13.5', '3.12.16').replace('/q112/r109/', '/q109/').replace('/q112/r111/', '/q111/')
    s = re.sub(r'wall[=_ ]?s?["\']?[:=]?\s*[0-9.]+s?', 'wall=#', s)
    s = re.sub(r'"wall_s": [0-9.]+', '"wall_s": #', s)
    s = re.sub(r'(\t|^)[0-9]+\.[0-9]+(?=\t|$)', r'\1#', s, flags=re.M)  # float timing columns
    return s
tot = dict(ident=0, diff=0, normident=0, missing=0)
for a, b in SETS:
    print('==', a, 'vs', b)
    for f in sorted(os.listdir(os.path.join(B, a))):
        pa, pb = os.path.join(B, a, f), os.path.join(B, b, f)
        if os.path.isdir(pa) or any(f.startswith(x) for x in SKIP.get(a, ())): continue
        if not os.path.exists(pb): print('MISSING  ', f); tot['missing'] += 1; continue
        if H(pa) == H(pb): print('IDENTICAL', f); tot['ident'] += 1; continue
        tot['diff'] += 1
        la, lb = norm(open(pa, errors='replace').read()).splitlines(), norm(open(pb, errors='replace').read()).splitlines()
        if f.startswith('rc') and sorted(la) == sorted(lb): print('DIFFERENT', f, '| normalized: same lines, job completion order differs'); tot['normident'] += 1; continue
        if la == lb: print('DIFFERENT', f, '| normalized (version/wall masked): identical'); tot['normident'] += 1; continue
        d = [(i, x, y) for i, (x, y) in enumerate(zip(la, lb)) if x != y]
        print('DIFFERENT', f, '| lines 3.12=%d 3.13=%d, differing lines after normalization: %d' % (len(la), len(lb), len(d) + abs(len(la) - len(lb))))
        for i, x, y in d[:12]: print('   L%d 3.12: %s\n   L%d 3.13: %s' % (i + 1, x[:220], i + 1, y[:220]))
print('TOTAL', tot)
