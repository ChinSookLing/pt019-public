"""extract the plain-text source archive PT019-Q0xx-A02-SRC.md back into files and check every SHA-256.
usage: python3 -I extract_src.py PT019-Q0xx-A02-SRC.md OUTDIR"""
import sys, os, hashlib
B = '=' * 4 + ' BEGIN' + ' FILE '; E = '=' * 4 + ' END' + ' FILE '
lines = open(sys.argv[1], encoding='utf-8').read().split('\n'); out = sys.argv[2]; i = 0; n_ok = 0
while i < len(lines):
    L = lines[i]
    if L.startswith(B):
        f = dict(kv.split('=', 1) for kv in L[len(B):].split(' '))
        j = i + 1
        while not lines[j].startswith(E + 'path=' + f['path']): j += 1
        body = '\n'.join(lines[i + 1:j]) + ('\n' if f['final_newline'] == '1' else '')
        data = body.encode('utf-8'); assert len(data) == int(f['bytes']), f['path']
        assert hashlib.sha256(data).hexdigest() == f['sha256'], ('SHA mismatch', f['path'])
        p = os.path.join(out, f['path']); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(data)
        n_ok += 1; i = j
    i += 1
print('extracted and SHA-verified %d files into %s' % (n_ok, out))
