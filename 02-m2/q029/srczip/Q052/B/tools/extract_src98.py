"""PT019-Q098: extract a plain-text source archive PT019-Q0xx-A02-SRC.md back into files and check every SHA-256.
Format: a line 'BEGIN <path> | sha256 <hex> | bytes <n> | final_newline <0|1>', then a backtick fence line (3 or more backticks,
optionally followed by 'text'), the file body verbatim, a closing line of exactly the same backticks, then 'END <path>'.
usage: python3 -I extract_src98.py PT019-Q0xx-A02-SRC.md OUTDIR"""
import sys, os, hashlib, re
lines = open(sys.argv[1], encoding='utf-8').read().split('\n'); out = sys.argv[2]; i = 0; n_ok = 0
while i < len(lines):
    m = re.fullmatch(r'BEGIN (\S+) \| sha256 ([0-9a-f]{64}) \| bytes (\d+) \| final_newline ([01])', lines[i])
    if m:
        path, sha, nbytes, fnl = m.group(1), m.group(2), int(m.group(3)), m.group(4)
        fence = re.match(r'`{3,}', lines[i + 1]).group(0); j = i + 2
        while lines[j] != fence: j += 1
        body = '\n'.join(lines[i + 2:j]) + ('\n' if fnl == '1' else '')
        assert lines[j + 1] == 'END ' + path, ('END marker', path)
        data = body.encode('utf-8'); assert len(data) == nbytes, ('size', path)
        assert hashlib.sha256(data).hexdigest() == sha, ('SHA mismatch', path)
        p = os.path.join(out, path); os.makedirs(os.path.dirname(p), exist_ok=True); open(p, 'wb').write(data)
        n_ok += 1; i = j + 1
    i += 1
print('extracted and SHA-verified %d files into %s' % (n_ok, out))
