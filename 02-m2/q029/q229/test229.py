"""PT019-Q229 (Hesper, A03) test229.py -- independent MISS stub test for the FP1 fast path (Q227-A00 sec. 3).  TEST.
Live candidate = cl7chain_v6-lr7 (q218/swap218.setup, SHA-checked) + FP1 (q224/fp224.py: in-memory rebind lr7bind6.lr7_read).
No frozen file is edited; q218/test218.py (a/02) is left untouched as history.  Run: python3.12 -I -B -u test229.py
  M  MISS input A=((1,0),(0,1),(1,1),(2,1),(5,1),(6,1)), x=(1,2), u=(1,2,3,4,7,8): FP1 gate MISS at the 5th speed (7 = 0 mod 7);
     real lr7ip.solve -> certificate 11/14; closed acceptance 7*min(r_i, D-r_i) >= D.
  S  test218 ILL stub status matrix (MAYBE, status missing, non-dict, NONE, FORGED) on the live candidate with the MISS input:
     stub called exactly once per call; illegal / missing status and non-dict -> RuntimeError('LR7: unexpected solver status ..');
     NONE -> adapter None -> d4cl7.witness raises R7NoClosedTime.  Then real solver restored and one closed certificate re-checked.
  H  original HIT input (1,2,3,4,32,33): stub called 0 times (fast path still covers it), result (1,7) closed.
stdout deterministic (no times)."""
import sys, os, hashlib
R = '/tmp/pt019a/02-m2/q029'
sys.path.insert(0, R + '/q224'); sys.path.insert(0, R + '/q218')
assert sys.flags.optimize == 0 and sys.flags.isolated == 1, 'run with python3.12 -I (assertions on, no -O)'
try:
    assert False; ASSERTS = False
except AssertionError: ASSERTS = True
assert ASSERTS
import fp224, swap218
G, U2 = swap218.setup(banner=False)          # fp224 wraps swap218.setup: FP1 installed right after the v6 setup
import plane7 as P7, d4cl7 as D4, lr7bind6 as LB
assert getattr(LB.lr7_read, 'fp224', False), 'FP1 not installed'
assert D4.LB is LB
def sha(p): return hashlib.sha256(open(p, 'rb').read()).hexdigest()
def closed(u, a, D): return 0 < a < D and all(7 * min(a * v % D, D - a * v % D) >= D for v in u)
print('config cl7chain_v6-lr7 + FP1 | python %s | isolated=%d optimize=%d asserts=%s' % (sys.version.split()[0], sys.flags.isolated, sys.flags.optimize, ASSERTS))
for m in (D4, LB, LB.lr7ip, P7, fp224):
    print('  %-12s %s' % (os.path.basename(m.__file__), sha(m.__file__)))
RES = []
def rec(name, ok): RES.append((name, ok)); return 'PASS' if ok else 'FAIL'

A_M = [(1, 0), (0, 1), (1, 1), (2, 1), (5, 1), (6, 1)]; x_M = (1, 2); u_M = [1, 2, 3, 4, 7, 8]
A_H = [(1, 0), (0, 1), (1, 1), (2, 1), (30, 1), (31, 1)]; x_H = (1, 2); u_H = [1, 2, 3, 4, 32, 33]
assert [a * x_M[0] + b * x_M[1] for a, b in A_M] == u_M and [a * x_H[0] + b * x_H[1] for a, b in A_H] == u_H

print('== M MISS input A=%s x=%s u=%s' % (A_M, x_M, u_M))
ok, k = fp224.gate(u_M)
print('FP1 gate: passed %s, residues examined k=%d (u_%d=%d, %d mod 7 = %d) -> %s' % (ok, k, k, u_M[k - 1], u_M[k - 1], u_M[k - 1] % 7,
      rec('M gate MISS at 5th speed', ok is False and k == 5)))
c0 = dict(fp224.CNT); r = LB.lr7_read(A_M, x_M, u_M); c1 = dict(fp224.CNT)
st = LB.LAST[0] if LB.LAST else None
d = {kk: c1.get(kk, 0) - c0.get(kk, 0) for kk in set(c1) | set(c0) if c1.get(kk, 0) != c0.get(kk, 0)}
print('live lr7_read -> %r | lr7ip status %s | FP1 counter delta %s' % (r, st['status'] if st else None, dict(sorted(d.items()))))
print('certificate 11/14: %s' % rec('M real cert 11/14', r == (11, 14) and st is not None and st['status'] == 'OK' and d.get('miss_gate') == 1 and d.get('gate_k5') == 1 and d.get('hit', 0) == 0))
a, D = r; rs = [a * v % D for v in u_M]; mn = [min(t, D - t) for t in rs]
print('closed acceptance a=%d D=%d: r_i=%s min(r_i,D-r_i)=%s 7*min=%d >= D=%d (%s) -> %s' % (a, D, rs, mn, 7 * min(mn), D,
      'equality' if 7 * min(mn) == D else 'strict', rec('M closed acceptance', closed(u_M, a, D) and D4.ok(u_M, a, D))))
w = D4.witness(u_M, A_M, x_M); print('d4cl7.witness -> %r %s' % (w, rec('M witness', w == (11, 14))))

print('== S stub status matrix (test218 ILL list) on the live candidate, MISS input')
_solve = LB.lr7ip.solve
EXP = "LR7: unexpected solver status"
matrix = (('status MAYBE', lambda u: dict(status='MAYBE'), 'RT', "LR7: unexpected solver status 'MAYBE'"),
          ('status missing', lambda u: dict(a=1, D=7), 'RT', 'LR7: unexpected solver status None'),
          ('non-dict', lambda u: ('OK', 1, 7), 'RT', 'LR7: unexpected solver status None'),
          ('NONE', lambda u: dict(status='NONE'), 'NONE', None),
          ('status FORGED', lambda u: dict(status='FORGED', a=1, D=7), 'RT', "LR7: unexpected solver status 'FORGED'"))
for name, f, kind, msg in matrix:
    calls = []
    def stub(u, f=f, calls=calls): calls.append(list(u)); return f(u)
    LB.lr7ip.solve = stub
    try:
        try: rr = LB.lr7_read(A_M, x_M, u_M); ad = 'returned %r' % (rr,); ad_ok = (kind == 'NONE' and rr is None)
        except RuntimeError as ex: ad = '%s(%r)' % (type(ex).__name__, str(ex)); ad_ok = (kind == 'RT' and type(ex) is RuntimeError and str(ex) == msg)
        except Exception as ex: ad = '%s(%r)' % (type(ex).__name__, str(ex)); ad_ok = False
        n1 = len(calls); s1 = calls == [u_M]
        try: D4.witness(u_M, A_M, x_M); wt = 'witness returned'; wt_ok = False
        except D4.R7NoClosedTime: wt = 'witness R7NoClosedTime'; wt_ok = (kind == 'NONE')
        except RuntimeError as ex: wt = 'witness %s(%r)' % (type(ex).__name__, str(ex)); wt_ok = (kind == 'RT' and type(ex) is RuntimeError and str(ex) == msg)
        except Exception as ex: wt = 'witness %s' % type(ex).__name__; wt_ok = False
        n2 = len(calls) - n1
    finally:
        LB.lr7ip.solve = _solve
    print('%-15s adapter: %s stub calls %d | %s stub calls %d -> %s' % (name, ad, n1, wt, n2,
          rec('S ' + name, ad_ok and wt_ok and n1 == 1 and s1 and n2 == 1)))
assert LB.lr7ip.solve is _solve
r = LB.lr7_read(A_M, x_M, u_M); st = LB.LAST[0]
print('real solve restored: lr7_read -> %r status %s closed %s | witness %r -> %s' % (r, st['status'], closed(u_M, *r), D4.witness(u_M, A_M, x_M),
      rec('S restored closed cert', r == (11, 14) and st['status'] == 'OK' and closed(u_M, *r))))

print('== H original HIT input A=%s x=%s u=%s' % (A_H, x_H, u_H))
ok, k = fp224.gate(u_H); print('FP1 gate: passed %s k=%d' % (ok, k))
calls = []
def stub_h(u): calls.append(list(u)); raise AssertionError('stub must not be called on a HIT')
LB.lr7ip.solve = stub_h
try:
    rh = LB.lr7_read(A_H, x_H, u_H); wh = D4.witness(u_H, A_H, x_H)
finally:
    LB.lr7ip.solve = _solve
print('stub lr7ip.solve calls %d | lr7_read -> %r witness -> %r closed %s -> %s' % (len(calls), rh, wh, closed(u_H, 1, 7),
      rec('H stub 0 calls', ok and k == 6 and len(calls) == 0 and rh == (1, 7) and wh == (1, 7) and closed(u_H, 1, 7))))
print('_CACHE %d' % len(P7._CACHE))
print('== SUMMARY %d/%d PASS' % (sum(o for _, o in RES), len(RES)))
for n, o in RES: print('  %-28s %s' % (n, 'PASS' if o else 'FAIL'))
assert all(o for _, o in RES)
