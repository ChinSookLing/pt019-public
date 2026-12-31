# PT019-Q130 (Hesper): builds cl7chain_v3 from the Q126 cl7chain_v2 (archive copy, read-only) by exact text replacements
# (per Q128-A00 sec. 5; Q116-A00 sec. 2; Q046-A00 sec. 1-2; Q048-A00 sec. 3).
#   threefcl7.py  <- v2 8f36d1ba...  reduce12: R12 fixed single deletion (canonical basis_rows order, last row = index 4;
#                                    drop argument retired), K1(7) norm assertion ||u/g||^2 <= 954^5, domain checks in/out;
#                                    certify: domain check at entry; check(): single deletion (the five-drop loop is removed)
#   g2cl7.py      <- v2 3bc20bcb...  chain_zr: domain check at entry (u, A, x, rank r)
#   d4cl7.py, cl7bind.py, plane7.py  byte copies of v2
#   dom7.py       new (domain checks), dispatch7.py new (dispatch from u for dim L = 0..5)
import hashlib, os, difflib, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = '/tmp/pt019a/02-m2/q029/q126/cl7chain_v2'; OUT = os.path.join(HERE, 'cl7chain_v3')
PIN = {'threefcl7.py': '8f36d1ba3b334c5f5e7314f927b02c16080f95766bef7df0a133c3652645e7cd',
       'g2cl7.py': '3bc20bcb080b5d3c8472efdd630a6c1fab2dc75a60a15da26b33ea7d967f2c9c',
       'd4cl7.py': '231c4c9a137c9e69d91c3ff32984bcb3631c0d62824dd28ca3b7e1139b510b86',
       'cl7bind.py': 'd0d86517118ffd5e22557ae248a949c8d522725f5de0c44d8c5f2fe727f5a822',
       'plane7.py': 'a6fd6d2dddb3daee0ac340c115de846007df374fc630e3ec3712ac118b924bcb'}
EDITS = {
 'threefcl7.py': [
  ('"""PT019-Q126 (Hesper) threefcl7.py v2', '"""PT019-Q130 (Hesper) threefcl7.py v3 = Q126 v2 (8f36d1ba...) with R12 = fixed single deletion (canonical\n'
   'basis_rows order, last row; Q116-A00 sec. 2), the K1(7) norm assertion (Q046-A00 sec. 1) and CL7 domain checks (dom7) at the\n'
   'reduce12 / certify entries; check() runs one deletion. TEST harness.  --- Q126 docstring follows ---\nPT019-Q126 (Hesper) threefcl7.py v2'),
  ('import d4cl7 as d4   # Q111: rebound copy\n', 'import d4cl7 as d4   # Q111: rebound copy\nimport dom7 as DOM   # Q130: domain checks\n'),
  ('''def reduce12(u, lv, drop=None):
    B = g7.basis_rows(list(lv)); assert len(B) == 5
    four = [b for k, b in enumerate(B) if k != (4 if drop is None else drop)]
''', '''K1NORM = 4 * g7.H ** 2 + g7.HI ** 2 + g7.HN ** 2          # Q130: 4*4^2 + 23^2 + 19^2 = 954 (Q046-A00 sec. 1)
assert K1NORM == 954
R12DROP = 4                                               # Q130: canonical order (g7.basis_rows sort key), last row
R12CALLS = []                                             # Q130: one entry per reduce12 call (u, drop) -- audit
def reduce12(u, lv, drop=None):
    assert drop is None, 'Q130: R12 is a fixed single deletion (last row); the drop argument is retired'
    DOM.check_u(u, 'reduce12')
    g = 0
    for v in u: g = gcd(g, v)
    assert sum((v // g) ** 2 for v in u) <= K1NORM ** 5, ('K1(7) violated', u)   # K1: ||u/g||_2 <= 954^(5/2), exact squares
    B = g7.basis_rows(list(lv)); assert len(B) == 5
    R12CALLS.append((tuple(u), R12DROP))
    four = B[:R12DROP]                                    # Q130: single deletion of B[4]; no other deletion is computed
'''),
  ('''    assert [a * x[0] + b * x[1] for a, b in A] == u
    return A, x, g7.key_L(four)
''', '''    assert [a * x[0] + b * x[1] for a, b in A] == u
    DOM.check_Ax(u, A, x, 2, 'reduce12.out', True)
    return A, x, g7.key_L(four)
'''),
  ('''def certify(u, A, x):
''', '''def certify(u, A, x):
    DOM.check_Ax(u, A, x, 2, 'certify', False)          # Q130: entry domain check (gcd(u) not required here, see dom7)
'''),
  ('''        best = None
        for drop in range(5):
            A, x, key = reduce12(u, lv, drop)
            how, a_, D_, L = certify(u, A, x)
            ratio = F(abs(x[0]) + abs(x[1]), 21 * L)
            if best is None or ratio > best[0]: best = (ratio, drop, A, x, how, a_, D_)
        out.update(best=best)
''', '''        A, x, key = reduce12(u, lv)                      # Q130: R12 single deletion (was: five drops, best ratio)
        how, a_, D_, L = certify(u, A, x)
        best = (F(abs(x[0]) + abs(x[1]), 21 * L), R12DROP, A, x, how, a_, D_)
        out.update(best=best)
'''),
  ("best of 5 drops: |x\\'|_1/(21L\\')=%s", "R12 single drop (last): |x\\'|_1/(21L\\')=%s"),
 ],
 'g2cl7.py': [
  ('"""PT019-Q111 (Hesper) g2cl7.py', '"""PT019-Q130 (Hesper) g2cl7.py v3 = Q126 v2 (3bc20bcb...) with a CL7 domain check (dom7) at the chain_zr entry.\n'
   'TEST harness.  --- Q111 docstring follows ---\nPT019-Q111 (Hesper) g2cl7.py'),
  ('import chain6 as C6, zrd4 as Z, g1 as G1\n', 'import chain6 as C6, zrd4 as Z, g1 as G1\nimport dom7 as DOM   # Q130: domain checks\n'),
  ('''def chain_zr(u, A, x, log):
    r = len(x)
''', '''def chain_zr(u, A, x, log):
    r = len(x)
    DOM.check_Ax(u, A, x, r, 'chain_zr', True)          # Q130: entry domain check
'''),
 ],
}
diffs = []
for f in PIN:
    b = open(os.path.join(SRC, f), 'rb').read(); assert hashlib.sha256(b).hexdigest() == PIN[f], f
    s = b.decode()
    for old, new in EDITS.get(f, []):
        assert s.count(old) == 1, (f, old[:70], s.count(old)); s = s.replace(old, new)
    open(os.path.join(OUT, f), 'w').write(s)
    diffs += difflib.unified_diff(b.decode().splitlines(True), s.splitlines(True), 'q126/cl7chain_v2/' + f, 'q130/cl7chain_v3/' + f)
    print(hashlib.sha256(s.encode()).hexdigest(), f)
for f in ('dom7.py', 'dispatch7.py'):
    s = open(os.path.join(HERE, f)).read(); open(os.path.join(OUT, f), 'w').write(s)
    diffs += difflib.unified_diff([], s.splitlines(True), '/dev/null', 'q130/cl7chain_v3/' + f)
    print(hashlib.sha256(s.encode()).hexdigest(), f, '(new)')
open(os.path.join(HERE, 'cl7chain_v3_q130.diff'), 'w').write(''.join(diffs))
