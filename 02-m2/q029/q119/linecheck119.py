"""PT019-Q119 (Hesper) linecheck119.py -- mechanical check of the new C45 / dispatch file:line references in v0.5 (SHA + token)."""
import hashlib, sys
R = '/workspace/work/pt019/q109/run/ext/c45/reader/'
F = '/workspace/work/pt019/q029/q099/frozen/'
SHA = {R + 't7.py': 'da69f104', R + 'q41_layers.py': '733b8e0f', R + 'q4.py': 'e67b0aa4', R + 'rank3.py': 'f5667b06',
       R + 'selector.py': '98b3f0ff', R + 'selector7.py': '34586891', R + 'sub.py': '4e59fbf8', R + 'pairs.py': '671d3326',
       F + 'q052/zrd4.py': '175ab6d4', F + 'q058/g7.py': 'da32a0a3', F + 'q052/m2_first.py': 'ef21a943',
       F + 'q058/src/tfn_sr.py': '548ef333', '/workspace/work/pt019/q109/chain6_v6.py': '522794c9',
       '/workspace/work/pt019/q111/cl7chain/threefcl7.py': 'e3bded5f', '/workspace/work/pt019/q109/run/cl7/cl7load.py': '7272416b'}
REFS = [('t7.py', 22, 'def phase_mask'), ('t7.py', 27, 'def grid_time'), ('t7.py', 29, 'for speed in v'), ('t7.py', 37, 'def certified_anchors'),
        ('t7.py', 73, 'def read'), ('t7.py', 80, 'EQUAL_SPACING'), ('t7.py', 83, 'certified_anchors(v)'), ('t7.py', 89, 'to_rank3(v)'),
        ('t7.py', 95, 'layered('), ('t7.py', 98, 'layered('), ('q41_layers.py', 24, 'def to_rank3'), ('q41_layers.py', 27, 'range(4)'),
        ('q41_layers.py', 30, 'safe_center'), ('q41_layers.py', 39, 'def layered'), ('q41_layers.py', 51, 'product(*ranges)'),
        ('q41_layers.py', 63, 'for c in cs'), ('q41_layers.py', 88, 'def centre_layer'), ('q4.py', 8, 'def complete_basis'),
        ('q4.py', 11, 'while'), ('q4.py', 40, 'def lll_pairs'), ('q4.py', 43, 'while'), ('q4.py', 32, 'def gso'),
        ('selector7.py', 45, 'def primitive_direction'), ('selector7.py', 48, 'combinations'), ('selector7.py', 63, 'def small_runner_time'),
        ('selector7.py', 66, 'count == 6'), ('selector7.py', 67, 'selector.select'), ('selector7.py', 69, 'range(speed)'),
        ('selector7.py', 77, 'def safe_center'), ('selector7.py', 90, 'BOUNDS[r]'), ('selector7.py', 92, 'len(reduced) <= r + 1'),
        ('selector7.py', 23, 'def determinant_bounds'), ('selector7.py', 128, 'BOUNDS[r + 1]'), ('selector.py', 99, 'def nearby_lattice_preimage'),
        ('selector.py', 122, 'def extend_relations'), ('selector.py', 130, 'for a, star'), ('rank3.py', 39, 'def solve'),
        ('rank3.py', 10, 'def relation_basis'), ('rank3.py', 13, 'while'), ('rank3.py', 29, 'def lll'), ('rank3.py', 31, 'while'),
        ('sub.py', 54, 'def col_hnf'), ('sub.py', 64, 'while True'),
        ('q052/zrd4.py', 136, 'def chain_noscan'), ('q052/zrd4.py', 146, 'failure_ok'), ('q052/zrd4.py', 152, 'int_kernel([b1], r)'),
        ('q052/m2_first.py', 47, 'def entry'), ('q052/m2_first.py', 59, 'def mu'), ('q052/m2_first.py', 56, 'BOXK'),
        ('q052/m2_first.py', 72, 'def d_all_fail'), ('q052/m2_first.py', 99, 'BOXH'), ('q052/m2_first.py', 102, 'def lifts'),
        ('q058/src/tfn_sr.py', 89, 'def has_relation'), ('q058/g7.py', 25, 'THR'), ('q058/g7.py', 26, 'BOX ='), ('q058/g7.py', 33, 'def entry'),
        ('q058/g7.py', 40, 'def d_fails_all'), ('q058/g7.py', 53, 'def lifts'), ('q058/g7.py', 87, 'while True'),
        ('chain6_v6.py', 507, 'def handle'), ('chain6_v6.py', 513, 'K1BOUND'), ('chain6_v6.py', 516, 'for drop in range(4)'),
        ('threefcl7.py', 18, 'def reduce12'), ('threefcl7.py', 42, 'def check'), ('threefcl7.py', 48, 'for drop in range(5)'),
        ('cl7load.py', 82, 'DENY_BUILTINS'), ('cl7load.py', 379, 'def c45_read')]
def path(f):
    for p in SHA:
        if p.endswith('/' + f): return p
bad = 0
for p, h in SHA.items():
    got = hashlib.sha256(open(p, 'rb').read()).hexdigest()
    ok = got.startswith(h); bad += not ok; print('SHA %s %s %s' % ('ok ' if ok else 'BAD', got[:16], p))
for f, ln, tok in REFS:
    line = open(path(f)).read().split('\n')[ln - 1]; ok = tok in line; bad += not ok
    print('%s %s:L%d %r' % ('ok ' if ok else 'BAD', f, ln, tok) + ('' if ok else '  -> ' + line.strip()[:90]))
print('refs %d, SHA files %d, failures %d' % (len(REFS), len(SHA), bad)); sys.exit(1 if bad else 0)
