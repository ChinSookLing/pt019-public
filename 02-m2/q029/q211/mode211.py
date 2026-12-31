"""PT019-Q211 mode211.py: python3 -I mode211.py {v5|old} MODE SEED COUNT -> g2cl7 mode_MODE(SEED, COUNT) under cl7chain_v5-test (v5,
via swap211.setup) or on the frozen cl7chain_v4 (old, delegated to q210/run210.py old, unchanged)."""
import sys, os, runpy
H = os.path.dirname(os.path.abspath(__file__))
which, mode, seed, cnt = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
if which == 'old':
    sys.argv = ['/tmp/pt019a/02-m2/q029/q210/run210.py', 'old', mode, str(seed), str(cnt)]; runpy.run_path(sys.argv[0], run_name='__main__')
else:
    sys.path.insert(0, H); import swap211; G, _ = swap211.setup()
    {'chain': G.mode_chain, 'stress': G.mode_stress, 'edge': G.mode_edge, 'w6': G.mode_w6}[mode](seed, cnt)
