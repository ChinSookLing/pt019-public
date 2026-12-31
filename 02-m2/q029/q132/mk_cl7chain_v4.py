# PT019-Q132 (Hesper): builds cl7chain_v4 from the Q130 cl7chain_v3 (archive copy, read-only).
#   plane7.py  <- Opus Q129-A02 plane7 v3 (02-m2/q029/q129/plane7.py, sha 6f9d792d...) byte copy (replaces v2 a6fd6d2d...)
#   d4cl7.py   <- v3 231c4c9a...: only the two binding lines naming the plane7 SHA change (docstring L1, import comment L20)
#   cl7bind.py, dispatch7.py, dom7.py, g2cl7.py, threefcl7.py  byte copies of v3
import hashlib, os, difflib
HERE = os.path.dirname(os.path.abspath(__file__)); A = '/tmp/pt019a/02-m2/q029'
SRC = A + '/q130/cl7chain_v3'; P3 = A + '/q129/plane7.py'; OUT = os.path.join(HERE, 'cl7chain_v4')
PIN = {'cl7bind.py': 'd0d86517118ffd5e22557ae248a949c8d522725f5de0c44d8c5f2fe727f5a822',
       'd4cl7.py': '231c4c9a137c9e69d91c3ff32984bcb3631c0d62824dd28ca3b7e1139b510b86',
       'dispatch7.py': '8b43b6158c88bd0d599988394f62202f3aea2920b162acceb5be9c4be0b166d4',
       'dom7.py': 'b61348c49d1e221cbb6d320a4a94e8f0df30ee6ea150834a49941170492e1936',
       'g2cl7.py': '9c0c4d1b6487846772f5df5936d14fdffd059c5df365e1183c36f42b7a0f58fe',
       'plane7.py': 'a6fd6d2dddb3daee0ac340c115de846007df374fc630e3ec3712ac118b924bcb',
       'threefcl7.py': '9f7f23c557045704824a3fce0c9b2bdc2d87d685a8f770f0dc6aa36a9dca5802'}
P3SHA = '6f9d792d68e634c9c48a4bc64dbd31316f45a1d3fef5342e4cbe4b6011034c1c'
EDITS = {'d4cl7.py': [
  ('with witness = R7 (plane7.r7_read, Q117-A02-v2 a6fd6d2d...,', 'with witness = R7 (plane7.r7_read, Q129-A02 v3 6f9d792d...,'),
  ('import plane7 as P7                        # PT019-Q117-A02-v2 plane7.py (sha a6fd6d2d...cb924bcb)',
   'import plane7 as P7                        # PT019-Q129-A02 plane7.py v3 (sha 6f9d792d...11034c1c)')]}
diffs = []
for f in sorted(PIN):
    b = open(os.path.join(SRC, f), 'rb').read(); assert hashlib.sha256(b).hexdigest() == PIN[f], f
    if f == 'plane7.py':
        n = open(P3, 'rb').read(); assert hashlib.sha256(n).hexdigest() == P3SHA; s = n.decode()
    else:
        s = b.decode()
        for old, new in EDITS.get(f, []):
            assert s.count(old) == 1, (f, old[:60]); s = s.replace(old, new)
    open(os.path.join(OUT, f), 'w').write(s)
    diffs += difflib.unified_diff(b.decode().splitlines(True), s.splitlines(True), 'q130/cl7chain_v3/' + f, 'q132/cl7chain_v4/' + f)
    print(hashlib.sha256(s.encode()).hexdigest(), f)
open(os.path.join(HERE, 'cl7chain_v4_q132.diff'), 'w').write(''.join(diffs))
