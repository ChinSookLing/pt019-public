"""PT019-Q130 (Hesper) linecheck130.py -- every file:line cited in the Q130 rows of v0.9 / the card contains the cited token;
frozen q058 files used by cl7chain_v3 unchanged (SHA256SUMS of the frozen dir re-checked)."""
import os, sys, hashlib, subprocess
V3 = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cl7chain_v3'); FZ = '/workspace/work/pt019/q029/q099/frozen/q058'
REF = [('dispatch7.py', 30, 'def dispatch7'), ('dispatch7.py', 32, "DOM.check_u(u, 'dispatch7')"), ('dispatch7.py', 34, 'g7.entry(u)'),
       ('dispatch7.py', 35, 'g7.d_fails_all(u)'), ('dispatch7.py', 36, 'dimL(u)'), ('dispatch7.py', 38, 'E0Violation'),
       ('dispatch7.py', 39, 'd in (1, 2, 3)'), ('dispatch7.py', 40, 'g7.int_kernel(Bl, 6)'), ('dispatch7.py', 42, 'G.chain_zr'),
       ('dispatch7.py', 43, 'd == 4'), ('dispatch7.py', 44, 'g7.dispatch(u)'), ('dispatch7.py', 46, 'T.certify'),
       ('dispatch7.py', 48, 'd == 5'), ('dispatch7.py', 49, 'T.reduce12(u, lv)'), ('dispatch7.py', 50, 'T.certify'),
       ('dispatch7.py', 55, 'D4.ok(u, a_, D_)'), ('threefcl7.py', 28, 'def reduce12'), ('threefcl7.py', 29, 'assert drop is None'),
       ('threefcl7.py', 30, "DOM.check_u(u, 'reduce12')"), ('threefcl7.py', 33, 'K1NORM ** 5'), ('threefcl7.py', 36, 'four = B[:R12DROP]'),
       ('threefcl7.py', 45, "'reduce12.out'"), ('threefcl7.py', 48, 'def certify'), ('threefcl7.py', 49, "'certify', False"),
       ('threefcl7.py', 60, 'def check('), ('threefcl7.py', 65, 'reduce12(u, lv)'), ('g2cl7.py', 93, 'def chain_zr'),
       ('g2cl7.py', 95, "'chain_zr', True"), ('g2cl7.py', 137, 'g7.int_kernel(Bl, 6)')]
bad = 0
for f, n, tok in REF:
    l = open(os.path.join(V3, f)).read().split('\n')[n - 1]
    ok = tok in l; bad += not ok; print('%s %s:%d %r' % ('OK ' if ok else 'BAD', f, n, tok))
r = subprocess.run('cd %s && sha256sum -c --quiet SHA256SUMS' % FZ, shell=True, capture_output=True, text=True)
print('frozen q058 SHA256SUMS rc', r.returncode, r.stdout.strip()[:300], r.stderr.strip()[:300]); bad += r.returncode != 0
print('refs %d bad %d' % (len(REF), bad)); sys.exit(1 if bad else 0)
