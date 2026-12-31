# PT019-Q161 (Hesper, A03): builds chain6_v8.py from Q137 chain6_v7.py (2a784d77...) by exact text replacements;
# every other line unchanged.  Only change (Q159-A00 sec 2 row 6.7, Q128-A00): the local C3 segment in _chain now
# enforces the frozen zrd4.chain_noscan L146 guard  `ok, ratio = failure_ok(r, rho, b1); assert ok`  by calling the
# frozen function Z.failure_ok (zrd4.py 175ab6d4..., L83) and asserting it, immediately before EVERY local C3 descent
# (ZR-on and ZR-off modes alike; frozen L146 precedes every frozen descent L149-155).  A violation raises
# AssertionError (same as frozen; run without -O).  Per-rank guard counts go to stderr only, so stdout stays comparable
# byte for byte with chain6_v7.
import hashlib, sys
src = open(sys.argv[1] if len(sys.argv) > 1 else 'base_chain6_v7.py').read()
assert hashlib.sha256(src.encode()).hexdigest() == '2a784d77a7cf390da4b2301120e4a5dd609e16beca05f5b81f6119aaac418828'
def rep(old, new, cnt=1):
    global src
    assert src.count(old) == cnt, (old[:60], src.count(old)); src = src.replace(old, new)
HEAD = '''"""PT019-Q161 (Hesper, A03) chain6_v8.py = Q137 chain6_v7.py (2a784d77...) with the frozen L146 guard enforced in the
local C3 segment (GPT Q159-A00 sec 2 row 6.7; Q128-A00). TEST harness. Single change, in _chain only: before every local
C3 descent, `ok146, _ = Z.failure_ok(r, rho, b1); assert ok146` -- the frozen zrd4.chain_noscan L146 guard, calling the
frozen zrd4.failure_ok (L83) itself. Guard counts per rank -> stderr at exit (stdout unchanged). Everything else unchanged.
--- Q137 docstring follows ---
'''
rep('"""PT019-Q137 (Hesper, A03) chain6_v7.py', HEAD + 'PT019-Q137 (Hesper, A03) chain6_v7.py')
rep("""R12REC = []                   # Q137: one record per R12 call""",
    """R12REC = []                   # Q137: one record per R12 call
L146CHK = {4: 0, 3: 0}        # Q161: frozen zrd4 L146 failure_ok guard, passes per rank (a failure raises)
import atexit
atexit.register(lambda: sys.stderr.write('Q161 L146 GUARD failure_ok asserted before local C3: rank4 %d rank3 %d passes (a violation raises)\\n'
                                         % (L146CHK[4], L146CHK[3])))""")
rep("""        x_old, A_old = list(x), [list(rw) for rw in A]
        c = list(b1); g = 0""",
    """        ok146, _r146 = Z.failure_ok(r, rho, b1)                    # Q161: frozen zrd4.chain_noscan L146 guard
        assert ok146, ('frozen zrd4 L146 failure_ok violated before local C3', r, tuple(u), tuple(b1))
        L146CHK[r] += 1
        x_old, A_old = list(x), [list(rw) for rw in A]
        c = list(b1); g = 0""")
open('chain6_v8.py', 'w').write(src)
print(hashlib.sha256(src.encode()).hexdigest())
