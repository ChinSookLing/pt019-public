"""PT019-Q198-A02: one row per site for the 35 g2cl7 / threefcl7 sites of b65_A02_opus.tsv (c8302948...).
Columns: ordinal, site_id, file_line, trigger, count_unit, per_dispatch (dim1/dim2/dim3/dim4/dim5), cold_warm, width (A(w)=w+1 model),
new_cost, slot, conclusion, status.  Symbols: r0 = 6 - d, visits V_d = r0 - 2 (3/2/1), H_r / L_r = max |entry| / max row l1 of the
rank-r matrix, IE = Q189-A02 sec 2 integer envelope, M1(a) = 2a*3^bitlen(a), k = bitlen max|x|, h = rank-2 bit height (Q195).
The site_id order is asserted against the input table.  usage: python3 -I mk198.py IN_TSV OUT_TSV"""
import sys
CH = 'dim1<=3;dim2<=2;dim3<=1;dim4 0;dim5 0'          # once per centre / visit at rank >= 3
MISS = 'dim1<=3;dim2<=2;dim3<=1;dim4 0;dim5 0'        # once per ZR miss (C3)
HIT = 'dim1-3 <=1 (only on a ZR hit);dim4 0;dim5 0'
CERT = 'dim1-3 <=1 (iff every visited rank misses);dim4 1;dim5 1'
R12 = 'dim1-4 0;dim5 1'
CW = 'cold = warm (Lemma C4: no cache on this path)'
S = [
 (240, 'L44, in w6(), called once per umn_r7 (L75)', '1 per rank>=3 centre', CH,
  'S2: 5 values <= V = max|v|/g', 'edge only: 0 at the call', 'W6/A49 component (Q166 CP06, Q183 sec 1); W6 body L36-47 are separate sites',
  'covered (edge); count new: <= r0-2 per dispatch', 'proof draft'),
 (255, 'L52 next() over combinations(range(6),2), stops at first rank-2 pair', '<= 5 per centre (Lemma C2)', 'dim1<=15;dim2<=10;dim3<=5;dim4 0;dim5 0',
  'rank value <= 3: w=2', '<= 5*A(2) = 15 per centre', 'compare NEW; callee rank_exact(2 x r) -> Q160 sec 4.1 UMN-r centre component (Q144 GJ widths)',
  'new bound 5 (was 15)', 'proof draft'),
 (256, 'L53 list comprehension, k in range(6), no short circuit', 'exactly 6 per centre', 'dim1 18;dim2 12;dim3 6 (max);dim4 0;dim5 0',
  'w=2', '6*A(2) = 18 per centre', 'compare NEW; callee rank_exact(3 x r) -> Q160 sec 4.1', 'new bound', 'proof draft'),
 (290, 'L67 assert all(...) over 6 rows, assertions enabled', 'exactly 6 per centre when the assertion holds (<= 6 always)', 'dim1 18;dim2 12;dim3 6 (max);dim4 0;dim5 0',
  'w=2', '6*A(2) = 18 per centre', 'compare NEW; callee rank_exact(2 x r) -> Q160 sec 4.1',
  'new bound; holding of the assertion depends on the L61 float order (FP-ORDER, same as chain6 v8 L266) -> GAP for totality, not for the count', 'proof draft (count); GAP (L61)'),
 (291, 'L68, once per umn_r7', '1 per centre; inside: rounds T <= max(1,2*beta), beta <= bitlen(2H_r); per round <= r-1 floor div, <= (r-1)(r+1) mult-sub, 1 swap',
  CH, 'input |m| <= 2H_r, alpha=|m|_1 <= 2L_r; U <= M1(alpha); A-row <= alpha*M1(alpha); |q| <= alpha+1 (IE R=1)',
  'per-slot trace as stated (Q133 Lemma G / K1)', 'Q139/Q167 integer-kernel component (width covered by IE); count NEW', 'new count bound; width covered', 'proof draft'),
 (306, 'L75, once per umn_r7', '1 per centre', CH, '|v_k| <= L_r * (r-1) * 18^(r-2) * M1(2L_r) (tau <= 6(r-2) <= 18, |E| <= M1)',
  'edge only', 'W6/A49 component (Q166 CP06)', 'covered (edge); V bound new', 'proof draft'),
 (319, 'L81 len(x)==5, i.e. rank 5 (dim 1 first visit only)', '<= 1 per dispatch', 'dim1<=1;others 0',
  'input int_kernel([x],5): alpha=|x|_1 <= 5*2^k; X <= 5*M1(alpha)^2 (Q133 sec 3 LLL invariants)', 'edge only',
  'Q160 sec 4.2 / Q144 LLL component; g1.py not in the pack', 'count closed; g1.relation_basis5 binding OPEN', 'proof draft (count); OPEN (binding)'),
 (321, 'L81 len(x) in (3,4)', '1 per visit at r in {4,3}', 'dim1<=2;dim2<=2;dim3<=1;dim4 0;dim5 0',
  'input int_kernel([x],r): alpha <= r*2^k; Lagrange LN (r=3) / LLL (r=4) per Q133 secs 2-3', 'edge only',
  'zrd4 relation_basis component (Q144 LN/LLL signed per Q148 (c))', 'covered; count new', 'proof draft'),
 (327, 'L91 inside accept_strict, only on a ZR hit', '1 per hit', HIT,
  'D_ZR <= 2*D0*X^2 (t = y.theta_k + s; den | lcm(x_c*,D0)*|x_i -/+ x_j|), log2 D <= log2 D0 + 2k + 1',
  'C_ok(w_D) (d4cl7 L23 body: 2 compares + 6 x [mult, mod, sub, min, mult 7, compare])',
  'closure ledger (Q183 sec 5) extended by the ZR-exit station; R7 cap q_accept not valid here', 'new station + new D cap (D0 from Q138)', 'proof draft'),
 (328, 'L95, once per chain_zr', '1 per dispatch dim1-3', 'dim1-3 1;dim4 0;dim5 0', 'see dom7 (A10)', 'edge only',
  'dom7.check_Ax sites (A10 Qwen)', 'covered (edge)', 'proof draft'),
 (330, 'L97 each loop iteration (r >= 3)', '1 per visit', CH, 'callee', 'edge only', 'umn_r7 sites L52-78', 'covered (edge); visits <= r0-2 (Lemma C1)', 'proof draft'),
 (331, 'L97 each loop iteration', '1 per visit', CH, 'callee', 'edge only', 'rel_basis L81', 'covered (edge)', 'proof draft'),
 (332, 'L98 each loop iteration', '1 per visit; inside: 2^(r-1) cosets x [GJ <= (r-1)(r-2) row elim of r entries; <= r^2+1 candidates x (r mult-add + max)]; ext_unit only on a hit',
  CH, 'Q133 sec 4: GJ entries <= H^2, factors <= H^3 (H = h^(r-1)); theta_k den | x_c*; s den <= |x_c*| D0 (|x_i|+|x_j|)',
  'per-slot counts as stated', 'chain6 zr_readout component (Q160 secs 4.3-4.4, Q144 GJ/PL)', 'covered (width); count new; hits = ext_unit calls (ext_unit runs iff best < rho)', 'proof draft'),
 (334, 'L101, ZR hit, assertions enabled', '1 per hit', HIT, 'as L91 plus strict test', 'C_ok(w_D) + C_strict(w_D) (6 x [mult, mod, sub, min, mult 7, compare >])',
  'closure ledger: NEW ZR-exit row', 'new station', 'proof draft'),
 (335, 'L102 counter, ZR hit', '1 per hit', HIT, 'value <= N_proc (chain_zr calls in the process): bitlen(N_proc+1)', 'A(bitlen(N_proc+1))',
  'diagnostic residual, separate ledger', 'diagnostic residual', 'proof draft'),
 (339, 'L105 each ZR miss', '1 per miss; inside L84-88: r mult + r-1 add (n2), <= 3 Fraction ops, 1 Fraction compare, 1 float(), 1 float pow',
  MISS, 'q = |b1|_2^2 <= 64(42L)^2 / (75/4)(42L)^2 / (42L)^2 for r = 5/4/3; v <= 1 on the passing path (CL7 failure semantics, Q193), so float(v) cannot overflow',
  'Fraction slots + float residual', 'failure_ok numeric slot (partly TEST_MATCH) + float owner (Q194 L14)', 'count new; width closed given Q193', 'proof draft'),
 (340, 'L106 counter, ZR miss', '1 per miss', MISS, 'bitlen(N_miss_proc+1)', 'A(bitlen(N+1))', 'diagnostic residual, separate ledger', 'diagnostic residual', 'proof draft'),
 (345, 'L110 each ZR miss', '1 per miss; inside as L68 with alpha = |b1|_1', MISS,
  'alpha <= sqrt(r)*K_r*L_r (K5 = 336, K4 = 105*sqrt3, K3 = 42); U <= M1(alpha); rounds <= max(1, 2*bitlen(|b1|_inf))',
  'per-slot trace as stated', 'Q139/Q167 integer-kernel component', 'new count; width covered (IE)', 'proof draft'),
 (350, 'L112 each ZR miss', '1 per miss; inside chain6.solve (L34-49): r-1 pivots x [<= 6 nonzero tests, 1 swap, <= 5 rows x r Fraction mult-sub], r-1 divisions, r-1 den tests, 6(r-1) mult for the A x = u check',
  MISS, 'A\' = A.Bm: |A\'| <= L_r * M1(alpha_b1); GJ entries = ratios of minors of [A\'|u] (Q144 GJ)', 'per-slot counts as stated',
  'solve component (Q160 sec 4.5 XD output; Q144 GJ internals)', 'covered (width); count new', 'proof draft'),
 (354, 'L115, ZR miss, after g == 1 and rows nonzero (true on the valid path), assertions enabled', '1 per miss; inside rank_exact (m2_first L82-96): <= r-1 pivots x [<= 6 tests, <= 5 rows x (r-1) Fraction mult-sub]',
  MISS, 'minors of A\' (Q144 GJ)', 'per-slot counts as stated', 'rank_exact component (Q160 sec 4.5)', 'covered (width); count new', 'proof draft'),
 (360, 'L117, all visited ranks missed', '<= 1 per dispatch', 'dim1-3 <=1;dim4 0;dim5 0', 'callee', 'edge only', 'threefcl7.certify sites', 'covered (edge)', 'proof draft'),
 (400, 'threefcl7 L30, reduce12 entry', '1 per reduce12', R12, 'see dom7 (A10)', 'edge only', 'dom7.check_u (A10 Qwen)', 'covered (edge)', 'proof draft'),
 (407, 'L34, reduce12', '1 per reduce12; inside: sort |lv| <= 5*(9^5-1) = 295,240 lifts by (max|h|, h); |lv| calls g7.rank on <= 6 rows x 6',
  R12, 'lifts |h|_inf <= 23 (g7.lifts L61 in_V asserted); GJ entries ratios of minors <= prod |h|_2 <= 954^(k/2) (Q144 GJ)',
  'per-slot counts as stated', 'Q173 CP02 rank_basis_cost (existing candidate)', 'new count bound |lv| <= 295,240', 'proof draft'),
 (410, 'L37, assertions enabled', '1 per reduce12; g7.rank on 4 x 6: <= 4 pivots x [<= 4 tests, <= 3 rows x 6 Fraction mult-sub]', R12,
  'minors of four <= 954^2 (Hadamard)', 'per-slot counts as stated', 'Q173 CP02 rank_basis_cost', 'covered; count new', 'proof draft'),
 (412, 'L38, reduce12', '1 per reduce12; R = 4 rows, per row rounds <= max(1, 2*beta_r)', R12,
  'm=6, alpha_r <= |h|_1 <= 58: U <= 2^1053, A <= 2^1059 (IE, exact integers)', 'per-slot trace (Q133 Lemma G / K1)',
  'Q139 aggregate owner (width covered by IE)', 'covered (width); count new', 'proof draft'),
 (413, 'L38, reduce12', '1 per reduce12; inside g7.hnf2: ONE two-row Euclid stage (column c1: rounds <= max(1, 2*beta), 1 floor div + 1 row update of 6 + 1 swap per round), <= 2 sign flips, ONE upper reduction at c2 (1 floor div + 1 row update)',
  R12, 'input <= 2^1053 (IE); stage factor <= 2a*3^beta (Lemma G, k=2); output < 2P <= 2^21 (Q191 HNF2-B)', 'per-slot counts as stated',
  'aggregate HNF owner: now bound', 'new count + intermediate width bound (closes the Q194 S3 note)', 'proof draft'),
 (425, 'L43, assertions enabled', '1 per reduce12', R12, 'valid path: denominator 1 -> w=1; failing path w <= bitlen(|D|) <= 2h+1 then AssertionError',
  'A(1) = 2 (valid path)', 'NEW numeric guard slot', 'new', 'proof draft'),
 (426, 'L43, only if the previous compare is true', '1 per reduce12', R12, 'as L43 s', 'A(1) = 2', 'NEW numeric guard slot', 'new', 'proof draft'),
 (427, 'L43', '1 per reduce12; Fraction.__int__ with denominator 1 = one floor division numerator // 1', R12, 'w <= k <= 26 (dim5 parameter)',
  'one integer division of width k by 1', 'NEW conversion slot', 'new', 'proof draft'),
 (428, 'L43', '1 per reduce12', R12, 'w <= k <= 26', 'one integer division of width k by 1', 'NEW conversion slot', 'new', 'proof draft'),
 (433, 'L45', '1 per reduce12', R12, 'see dom7 (A10)', 'edge only', 'dom7.check_Ax (A10)', 'covered (edge)', 'proof draft'),
 (434, 'L46, return value (key not used by dispatch7, but executed on the main path)', '1 per reduce12; inside: 15 g7.det on 4 x 4 (<= 4 pivots, <= 6 eliminations x 4, <= 4 Fraction mult), 15 gcd, 15 floor div, signnorm <= 15 tests',
  R12, '4 x 4 minors of lifts <= 954^2 (20 bits); GJ intermediates ratios of minors (Q144 GJ)', 'per-slot counts as stated',
  'NEW (diagnostic computed on the main path)', 'new', 'proof draft'),
 (435, 'L49, certify entry', '1 per certify', CERT, 'see dom7 (A10)', 'edge only', 'dom7.check_Ax (A10)', 'covered (edge)', 'proof draft'),
 (436, 'L50, certify', '1 per certify; inside frozen umn.construct: 6 normalisations, 6 float atan2, sort of 6 (<= 15 tuple compares), <= 5 cross products, 1 add pair, 6 det(m,l), 1 gcd, 2 exact div, 6 dot products, 6 nonzero tests',
  CERT, 'rows <= 2^h; cross products <= 2^(2h+1); m, w <= 2^(h+1); |v| <= 2^(2h+2)', 'per-slot counts as stated',
  'rank-2 centre component (Q160 sec 4.1) + float residual (Q183 sec 1); umn_v2 (Q172, TEST) replaces the 6 atan2 by 6 Fraction keys of width h+1',
  'count new; float residual stays until umn_v2 is bound', 'proof draft (count); GAP (float order, frozen umn L14)'),
 (437, 'L50, certify', '1 per certify', CERT, '|v| <= 2^(2h+2) (from L50 construct)', 'edge only', 'W6/A49 component (cl7bind, A05 DeepSeek)', 'covered (edge)', 'proof draft'),
]

rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1]) if l.strip()]
hdr, body = rows[0], rows[1:]
assert len(body) == 35 == len(S)
out = ['\t'.join(['ordinal', 'site_id', 'file_line', 'trigger', 'count_unit', 'per_dispatch', 'cold_warm', 'width', 'new_cost', 'slot', 'conclusion', 'status'])]
for row, s in zip(body, S):
    assert int(row[0]) == s[0], (row[0], s[0])
    out.append('\t'.join([row[0], row[1], row[2]] + list(s[1:4]) + [CW] + list(s[4:])))
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
print('rows', len(out) - 1)
