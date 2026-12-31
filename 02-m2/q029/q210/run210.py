"""PT019-Q210 runner: python3 -I run210.py {old|new} MODE SEED COUNT -> runs the g2cl7 mode on the frozen (old) or v4 (new) module."""
import sys, os
R = '/tmp/pt019a/02-m2/q029'
sys.path[:0] = [R + '/q210', R + '/q132/cl7chain_v4', R + '/srczip/Q058/A/q058', R + '/srczip/Q058/A/q058/src']
which, mode, seed, cnt = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
G = __import__('g2cl7' if which == 'old' else 'g2cl7_v4')
assert os.path.dirname(os.path.abspath(G.__file__)).endswith('cl7chain_v4' if which == 'old' else 'q210')
{'chain': G.mode_chain, 'stress': G.mode_stress, 'edge': G.mode_edge, 'w6': G.mode_w6}[mode](seed, cnt)
