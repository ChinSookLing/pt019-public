"""PT019-Q161 rcpt161.py -- 7.12 binding receipt (Q157 A1 format): full SHA-256 of every cl7chain_v4 file on the R7 path and a
call-site chain file:line -> file:line, each link asserted against the committed source text (line contains the named token).
usage: python3 -I -B rcpt161.py CL7CHAIN_V4_DIR"""
import sys, os, hashlib, ast
D = sys.argv[1]
def sha(f): return hashlib.sha256(open(os.path.join(D, f), 'rb').read()).hexdigest()
def line(f, n): return open(os.path.join(D, f)).read().split('\n')[n - 1]
PIN = {'plane7.py': '6f9d792d68e634c9c48a4bc64dbd31316f45a1d3fef5342e4cbe4b6011034c1c'}
for f in sorted(x for x in os.listdir(D) if x.endswith('.py')): print('SHA256 %s %s' % (sha(f), f))
assert sha('plane7.py') == PIN['plane7.py']
LINKS = [  # (file, line, token that must be on that line, meaning)
 ('dispatch7.py', 30, 'def dispatch7(u, log=None):', 'entry from u (Q130 dispatch, dim L 0-5)'),
 ('dispatch7.py', 42, 'G.chain_zr(u, A, x, log)', 'd=1..3 route -> g2cl7.chain_zr'),
 ('dispatch7.py', 46, 'T.certify(u, A, x)', 'd=4 route: g7.dispatch -> threefcl7.certify'),
 ('dispatch7.py', 50, 'T.certify(u, A, x)', 'd=5 route: K1 + reduce12 -> threefcl7.certify'),
 ('g2cl7.py', 93, 'def chain_zr(u, A, x, log):', 'd=1..3 ZR/C3 chain'),
 ('g2cl7.py', 117, 'threef.certify(u,', 'd=1..3 chain_zr rank-2 end -> threefcl7.certify'),
 ('g2cl7.py', 187, 'threef.certify(sorted(u)', 'edge mode -> threefcl7.certify'),
 ('threefcl7.py', 21, 'import d4cl7 as d4', 'binding: module d4 = cl7chain_v4/d4cl7.py'),
 ('threefcl7.py', 48, 'def certify(u, A, x):', 'certify definition'),
 ('threefcl7.py', 56, 'd4.witness(u, A, x)', 'below 21L: table branch -> d4cl7.witness'),
 ('d4cl7.py', 17, 'sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))', 'binding: plane7 resolved from the d4cl7 directory first'),
 ('d4cl7.py', 20, 'import plane7 as P7', 'binding: P7 = cl7chain_v4/plane7.py (v3)'),
 ('d4cl7.py', 26, 'def witness(u, A, x):', 'witness definition'),
 ('d4cl7.py', 28, 'P7.r7_read(A, x, u)', 'witness -> plane7.r7_read'),
 ('d4cl7.py', 32, 'assert ok(u, a, D)', '7.14 closed acceptance recomputed'),
 ('plane7.py', 136, 'def r7_read(A, x, u=None):', 'r7_read definition'),
 ('plane7.py', 138, 'table = family_prep(A)', 'r7_read -> family_prep (family stage, cached per A)'),
 ('plane7.py', 109, 'def family_prep(A):', 'family_prep definition'),
 ('plane7.py', 113, 'check_family(A)', 'family_prep -> check_family'),
 ('plane7.py', 114, '_CACHE[key] = polygons(key)', 'family_prep -> polygons (v3 change: windows W, identity clip skip I)'),
 ('plane7.py', 79, 'def polygons(rows, tau=TAU):', 'polygons definition'),
 ('plane7.py', 146, 't = read_prepared(table, x)', 'r7_read -> read_prepared (per-x stage)'),
 ('plane7.py', 118, 'def read_prepared(table, x):', 'read_prepared definition'),
 ('plane7.py', 150, "assert 0 < a < D and all(7 * min(", 'R7-EX closed check on uu'),
]
bad = 0
for f, n, tok, why in LINKS:
    ok = tok in line(f, n); bad += not ok
    print('%s %s:%d  %-34s | %s' % ('OK ' if ok else 'BAD', f, n, tok[:34], why))
# witness_scan_reference is never called: no Call node names it anywhere in cl7chain_v4
calls = 0
for f in os.listdir(D):
    if f.endswith('.py'):
        for nd in ast.walk(ast.parse(open(os.path.join(D, f)).read())):
            if isinstance(nd, ast.Call) and getattr(nd.func, 'attr', getattr(nd.func, 'id', None)) == 'witness_scan_reference': calls += 1
print('witness_scan_reference call sites in cl7chain_v4: %d' % calls)
# runtime pin check: does any module assert the plane7 SHA at import?
pinned = any(PIN['plane7.py'] in open(os.path.join(D, f)).read() and 'assert' in open(os.path.join(D, f)).read() and
             any(PIN['plane7.py'] in l and 'assert' in l for l in open(os.path.join(D, f)).read().split('\n')) for f in os.listdir(D) if f.endswith('.py'))
print('runtime SHA assertion of plane7 in cl7chain_v4: %s' % ('yes' if pinned else 'NO (binding = directory byte copy + this receipt)'))
print('RESULT links %d/%d OK' % (len(LINKS) - bad, len(LINKS)))
sys.exit(1 if bad or calls else 0)
