# PT019-T6 Hesper: chain6_v10.umn_r (V1 exact key) on rank-3 analogue of g2cl7 umn_r7 counterexample (in-plane rows (Q,1,0),(Q+1,1,0)).
# Loads chain6_v10.py (33ab17e7...) as a module via real cl7load (run_name != __main__), umn.construct bound to umn_v2.
import sys, os, runpy, hashlib, importlib.util
B = sys.argv[1]; sys.path.insert(0, os.path.join(B, 'frozen', 'q052')); import umn
s = importlib.util.spec_from_file_location('umn_v2', os.path.join(B, 'umn_v2.py')); U2 = importlib.util.module_from_spec(s); s.loader.exec_module(U2)
umn.construct = U2.construct
assert hashlib.sha256(open(os.path.join(B, 'chain6_v10.py'), 'rb').read()).hexdigest().startswith('33ab17e7')
ns = runpy.run_path(os.path.join(B, 'chain6_v10.py'), run_name='t6_hirank')
print('n =', ns['n'])
for qn, Q in (('2^30', 2**30), ('2^55', 2**55), ('2^60', 2**60), ('2^100', 2**100)):
    A = [[1, 0, 0], [0, 1, 0], [Q, 1, 0], [Q + 1, 1, 0], [0, 0, 1]]
    try:
        th, rho, L, tau = ns['umn_r'](A); print('umn_r Q=%s PASS tau=%d L=%d rho=%s th_bits=%d' % (qn, tau, L, rho, max(abs(t.denominator).bit_length() for t in th)), flush=True)
    except Exception as e:
        print('umn_r Q=%s FAIL %s: %s' % (qn, type(e).__name__, str(e)[:80]), flush=True)
