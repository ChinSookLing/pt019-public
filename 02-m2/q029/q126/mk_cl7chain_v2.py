# PT019-Q126 (Hesper): builds cl7chain_v2 from the Q111 chain (read-only) by exact text replacements (per Q123-A00 sec. 1, Q117-A02-v2 sec. 6).
#   cl7chain_v2/d4cl7.py     <- q111 d4cl7.py     efeb979a...  witness -> R7 (plane7.r7_read), hard fail on None / R7DomainError;
#                                                 old pair loop kept as witness_scan_reference (NOT called; its C45 fallback line removed:
#                                                 a pair miss returns None, so no C45 caller remains anywhere in the chain)
#   cl7chain_v2/threefcl7.py <- q111 threefcl7.py e3bded5f...  certify: d4.witness(u) -> d4.witness(u, A, x)
#   cl7chain_v2/g2cl7.py, cl7bind.py               byte copies (g2cl7 never calls witness; cl7bind.c45_fallback left defined, no caller)
#   cl7chain_v2/plane7.py                          byte copy of Opus PT019-Q117-A02-v2 plane7.py a6fd6d2d...
import hashlib, os, difflib, shutil
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = '/workspace/work/pt019/q111/cl7chain'; OUT = os.path.join(HERE, 'cl7chain_v2')
PIN = {'d4cl7.py': 'efeb979aeeadf07dec3997ea6039b2c1eb5acc3b7dc624d453ee4ec18ca5a9b9',
       'threefcl7.py': 'e3bded5fc09530957b6cd290b73ce99ae91d3453414bb436d01cb38f17e2bb42',
       'g2cl7.py': '3bc20bcb080b5d3c8472efdd630a6c1fab2dc75a60a15da26b33ea7d967f2c9c',
       'cl7bind.py': 'd0d86517118ffd5e22557ae248a949c8d522725f5de0c44d8c5f2fe727f5a822'}
P7SHA = 'a6fd6d2dddb3daee0ac340c115de846007df374fc630e3ec3712ac118b924bcb'
EDITS = {
 'd4cl7.py': [
  ('"""PT019-Q111 (Hesper) d4cl7.py', '"""PT019-Q126 (Hesper) d4cl7.py v2 = Q111 d4cl7.py (efeb979a...) with witness = R7 (plane7.r7_read, Q117-A02-v2 a6fd6d2d...,\n'
   'signed limited domain Q123-A00 sec. 1); the pair scan is kept only as witness_scan_reference (not called) and the C45 runtime\n'
   'fallback (Q111 L25) is removed: None -> R7NoClosedTime, outside the domain -> plane7.R7DomainError (both hard fail, logged apart).\n'
   'TEST harness.  --- Q111 docstring follows ---\nPT019-Q111 (Hesper) d4cl7.py'),
  ('import umn, cl7bind as CLB\n', 'import umn, cl7bind as CLB\nimport plane7 as P7                        # PT019-Q117-A02-v2 plane7.py (sha a6fd6d2d...cb924bcb)\n'),
  ('''def witness(u):
    for i in range(6):
        for j in range(i + 1, 6):
            D = u[i] + u[j]
            for a in range(1, D):
                if ok(u, a, D): return a, D
    return CLB.c45_fallback(u)                       # Q111: real CL7.c45_read replaces the unbounded D-scan stand-in
''', '''class R7NoClosedTime(RuntimeError):
    """R7 returned None on the signed domain: u = A x has no closed 1/7-safe time (R7-EX); fail closed, report."""
def witness(u, A, x):
    """7.12 = R7 (PT019-Q123-A00): family stage cached in plane7, per-x readout; no pair scan, no C45 fallback."""
    r = P7.r7_read(A, x, u)               # raises P7.R7DomainError outside the signed domain (logged apart from None)
    if r is None:
        raise R7NoClosedTime((u, A, x))
    a, D = r
    assert ok(u, a, D)                    # 7.14 closed integer acceptance, recomputed independently
    return a, D
def witness_scan_reference(u):           # Q126: the old pair loop, comparison runs only (never called by the chain); no C45 line
    for i in range(6):
        for j in range(i + 1, 6):
            D = u[i] + u[j]
            for a in range(1, D):
                if ok(u, a, D): return a, D
    return None
'''),
  ('                a_, D_ = witness(u); assert ok(u, a_, D_); mem += 1\n',
   '                a_, D_ = witness(u, A, (s, p)); assert ok(u, a_, D_); mem += 1\n'),
 ],
 'threefcl7.py': [
  ('"""PT019-Q111 (Hesper) threefcl7.py', '"""PT019-Q126 (Hesper) threefcl7.py v2 = Q111 threefcl7.py (e3bded5f...) with the below-threshold witness call d4.witness(u, A, x)\n'
   '(R7, d4cl7 v2). TEST harness.  --- Q111 docstring follows ---\nPT019-Q111 (Hesper) threefcl7.py'),
  ("        a_, D_ = d4.witness(u); how = 'table'\n", "        a_, D_ = d4.witness(u, A, x); how = 'table'   # Q126: R7 (no scan, no C45)\n"),
 ],
}
diffs = []
for f in PIN:
    b = open(os.path.join(SRC, f), 'rb').read(); assert hashlib.sha256(b).hexdigest() == PIN[f], f
    s = b.decode()
    for old, new in EDITS.get(f, []):
        assert s.count(old) == 1, (f, old[:60], s.count(old)); s = s.replace(old, new)
    open(os.path.join(OUT, f), 'w').write(s)
    diffs += difflib.unified_diff(b.decode().splitlines(True), s.splitlines(True), 'q111/cl7chain/' + f, 'q126/cl7chain_v2/' + f)
    print(hashlib.sha256(s.encode()).hexdigest(), f)
p7 = os.path.join(HERE, 'plane7.py'); assert hashlib.sha256(open(p7, 'rb').read()).hexdigest() == P7SHA
shutil.copyfile(p7, os.path.join(OUT, 'plane7.py')); print(P7SHA, 'plane7.py')
open(os.path.join(HERE, 'cl7chain_v2_q126.diff'), 'w').write(''.join(diffs))
