"""PT019-Q124 (Hesper) linecheck124.py -- mechanical check of every file:line cited in PT019-Q124-A03 / path table v0.7 (full
SHA-256 of each cited file + the cited token on the cited line), plus the C3 equivalence pre-checks: AST of chain6_v6.solve
== frozen chain6.solve, AST of chain6_v6.zr_readout == frozen chain6.zr_readout. Read-only. Exit 1 on any mismatch."""
import hashlib, sys, ast
Q109 = '/workspace/work/pt019/q109'; F52 = Q109 + '/run/frozen/q052'; F58 = '/workspace/work/pt019/q029/q099/frozen/q058'
CC = '/tmp/pt019a/02-m2/q029/q111/cl7chain'
FILES = {'m2_first': (F52 + '/m2_first.py', 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39'),
 'm2_first_58': (F58 + '/m2_first.py', 'ef21a943889ebc74adc10bd2d175a31667ec7f69771dba95a7ac0a7beaccde39'),
 'zrd4': (F52 + '/zrd4.py', '175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011'),
 'zrd4_58': (F58 + '/zrd4.py', '175ab6d45257922590160a70de06611383521a2e751257f644c62843d40b3011'),
 'chain6': (F52 + '/chain6.py', '53a9bfe5f5f84002ddd18441003223fac82f84d6566487e05f00cbe675cf5c53'),
 'chain6_58': (F58 + '/chain6.py', '53a9bfe5f5f84002ddd18441003223fac82f84d6566487e05f00cbe675cf5c53'),
 'g7': (F58 + '/g7.py', 'da32a0a335ac85c0a1edcb359d5aa8f790ea88025c9e4086da124216fd2730fa'),
 'g1': (F58 + '/g1.py', 'e6ade9a2fe7009ccfb70054376abde31dbfc1444083295915b824ebe49340b17'),
 'f5int': (Q109 + '/run/ext/f5int/PT008-TFN-F5-INT-v1.0/F5INT/f5int.py', '8ac56bce72e1151779df728d997fd1f52f35d5ad4627ba0949db459ed1a2f186'),
 'chain6_v6': (Q109 + '/chain6_v6.py', '522794c91adcc124000bf704a5c71c872bbae99c9a6915b040bd538e1555aa0e'),
 'chain6_v6_run': (Q109 + '/run/chain6_v6.py', '522794c91adcc124000bf704a5c71c872bbae99c9a6915b040bd538e1555aa0e'),
 'g2cl7': (CC + '/g2cl7.py', '3bc20bcb080b5d3c8472efdd630a6c1fab2dc75a60a15da26b33ea7d967f2c9c')}
CITE = [('m2_first', 127, 'def int_kernel'), ('m2_first', 135, 'while True'), ('m2_first', 136, 'nz = [c for c in range(piv_col, m)'),
 ('m2_first', 139, 'c0 = min(nz, key=lambda c: abs(A[r][c]))'), ('m2_first', 146, 'q = A[r][c] // A[r][piv_col]'),
 ('m2_first', 152, 'if done'), ('m2_first', 154, 'if any(A[r][c] != 0'),
 ('g7', 83, 'def int_kernel'), ('g7', 87, 'while True'), ('g7', 88, 'nz = [c for c in range(pc, m)'), ('g7', 96, 'q = A[r][c] // A[r][pc]'),
 ('zrd4', 41, 'def lll'), ('zrd4', 46, 'while k < len(B)'), ('zrd4', 50, 'mu, D = gso(B)'), ('zrd4', 52, 'swaps += 1'),
 ('zrd4', 61, 'def lagrange'), ('zrd4', 63, 'if n2(b1) > n2(b2)'), ('zrd4', 64, 'while True'),
 ('zrd4', 65, 'q = floor(F(dot(b1, b2), n2(b1)) + F(1, 2))'), ('zrd4', 67, 'if n2(b2) < n2(b1): b1, b2 = b2, b1; continue'),
 ('zrd4', 72, 'def relation_basis'), ('zrd4', 74, 'M.int_kernel([list(x)], len(x))'), ('zrd4', 75, 'lagrange(*E)'),
 ('zrd4', 77, 'R, _, _ = lll(E)'), ('zrd4', 80, 'M.rank_exact(R) == len(x) - 1'), ('zrd4', 83, 'def failure_ok'),
 ('zrd4', 136, 'def chain_noscan'), ('zrd4', 146, 'b1 = R[0]; ok, ratio = failure_ok(r, rho, b1); assert ok'),
 ('zrd4', 149, 'g = 0'), ('zrd4', 150, 'for z in b1: g = gcd(g, z)'), ('zrd4', 151, 'assert g == 1'),
 ('zrd4', 152, 'B = M.int_kernel([b1], r)'), ('zrd4', 153, 'for row in range(5)'), ('zrd4', 154, 'x = C.solve(A, u); r -= 1'),
 ('zrd4', 155, 'M.rank_exact(A) == r'),
 ('chain6', 162, 'def zr_readout'), ('chain6', 169, 'for k in itertools.product(*[(floor(z), floor(z) + 1) for z in target])'),
 ('chain6', 171, 'aug = '), ('chain6', 187, 'for s in cand'), ('chain6', 34, 'def solve'),
 ('chain6_v6', 148, 'def solve'), ('chain6_v6', 284, 'def relation_basis'), ('chain6_v6', 289, 'Z.relation_basis'),
 ('chain6_v6', 309, 'def zr_readout'), ('chain6_v6', 316, 'for k in itertools.product'), ('chain6_v6', 318, 'aug = '),
 ('chain6_v6', 334, 'for s in cand'), ('chain6_v6', 465, 'Mrel = relation_basis(x)'), ('chain6_v6', 468, 'b1 = Mrel[0]'),
 ('chain6_v6', 476, "fail_check('chain'"), ('chain6_v6', 489, 'x_old, A_old'), ('chain6_v6', 492, 'c = [z // g for z in c]'),
 ('chain6_v6', 493, 'B = M.int_kernel([c], r)'), ('chain6_v6', 494, 'for row in range(n)'), ('chain6_v6', 495, 'x = solve(A, u); r -= 1'),
 ('chain6_v6', 496, 'g = 0'), ('chain6_v6', 498, 'M.rank_exact(A) == r'), ('chain6_v6', 254, 'E = M.int_kernel([m], r)'),
 ('chain6_v6', 524, 'Kk = M.int_kernel(Bl, n)'), ('chain6_v6', 518, 'Kk = M.int_kernel(three, n)'),
 ('f5int', 14, 'def v5'), ('f5int', 16, 'while x % 5 == 0'), ('f5int', 40, 'n = 5 ** (1 + v5(u))'), ('f5int', 53, 'n = 5 ** (1 + v5(u))'),
 ('f5int', 82, 'def F5int'), ('f5int', 83, 'assert all(A)'),
 ('g1', 26, 'def relation_basis5'), ('g1', 28, 'E = M.int_kernel([list(x)], 5); R, sw, phi0 = Z.lll(E)'),
 ('g2cl7', 94, 'C6.zr_readout'), ('g2cl7', 106, 'M.int_kernel([b1], r)'), ('g2cl7', 133, 'K = g7.int_kernel(Bl, 6)'), ('g2cl7', 65, 'E = M.int_kernel([m], r)')]
bad = 0
for k, (p, h) in FILES.items():
    got = hashlib.sha256(open(p, 'rb').read()).hexdigest(); ok = got == h; bad += not ok
    print('SHA\t%s\t%s\t%s' % (k, 'OK' if ok else 'MISMATCH ' + got, p))
src = {k: open(p).read().split('\n') for k, (p, h) in FILES.items()}
for k, ln, tok in CITE:
    line = src[k][ln - 1]; ok = tok in line; bad += not ok
    print('LINE\t%s:%d\t%s\t%r' % (k, ln, 'OK' if ok else 'MISMATCH', line.strip()[:110]))
def fn(path, name):
    for nd in ast.parse(open(path).read()).body:
        if isinstance(nd, ast.FunctionDef) and nd.name == name: return ast.dump(nd, include_attributes=False)
for name in ('solve', 'zr_readout', 'ext_unit'):
    same = fn(FILES['chain6_v6'][0], name) == fn(FILES['chain6'][0], name); bad += not same
    print('AST\tchain6_v6.%s == frozen chain6.%s\t%s' % (name, name, 'OK' if same else 'DIFFERENT'))
print('TOTAL files=%d cites=%d mismatches=%d' % (len(FILES), len(CITE), bad)); sys.exit(1 if bad else 0)
