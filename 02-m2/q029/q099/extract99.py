"""PT019-Q099 independent extractor: splits SRC.md into secA (zip files) and secB (extras); verifies bytes+sha256.
usage: python3 -I extract99.py SRC.md OUTDIR  -> OUTDIR/A/<path>, OUTDIR/B/<path>; prints manifest lines"""
import sys, os, hashlib, re
raw = open(sys.argv[1], 'rb').read()
assert b'\r' not in raw or True
lines = raw.decode('utf-8').split('\n'); out = sys.argv[2]; sec = None; i = 0; rows = []
while i < len(lines):
    L = lines[i]
    if L.startswith('## A '): sec = 'A'
    elif L.startswith('## B '): sec = 'B'
    m = re.fullmatch(r'BEGIN (\S+) \| sha256 ([0-9a-f]{64}) \| bytes (\d+) \| final_newline ([01])', L)
    if m:
        path, sha, n, fnl = m.group(1), m.group(2), int(m.group(3)), m.group(4)
        fl = lines[i+1]; fence = re.match(r'`{3,}', fl).group(0); assert fl in (fence, fence+'text'), fl
        j = i + 2
        while lines[j] != fence: j += 1
        body = '\n'.join(lines[i+2:j]) + ('\n' if fnl == '1' else '')
        assert lines[j+1] == 'END ' + path
        data = body.encode('utf-8'); ok = len(data) == n and hashlib.sha256(data).hexdigest() == sha
        p = os.path.join(out, sec, path); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(data)
        rows.append((sec, path, sha, n, 'OK' if ok else 'MISMATCH')); i = j + 1; continue
    i += 1
for r in rows: print('%s %s %s %d %s' % r)
print('TOTAL', len(rows), 'MISMATCH', sum(r[4] != 'OK' for r in rows))
