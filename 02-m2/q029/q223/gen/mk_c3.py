"""PT019-Q223 (Hesper A03): C3 per-layer table (DeepSeek GAP-0). Deterministic. Usage: mk_c3.py CP02DIR CP04DIR OUT.tsv"""
import sys, csv
cp2, cp4, outp = sys.argv[1:4]
rd = lambda p: list(csv.DictReader(open(p, encoding='utf-8'), delimiter='\t'))
FL = rd(cp2 + '/family_height_layers.tsv'); TH = {r['route']: r for r in rd(cp2 + '/top_heights.tsv')}
HS = {(r['N'], r['dim_L'], r['rank']): r for r in rd(cp4 + '/height_substitutions.tsv')}
G6 = {'4': 'v10 L533/L538-539 fail_check bound_ok |b1|_inf < 130L (USE_ZR True only) + v10 L546-547 zrd4.failure_ok (zrd4:83-85) 4 rho^2 |b1|_2^2 kappa3^2 <= 3 (both configs)',
      '3': 'v10 L533/L538-539 fail_check bound_ok |b1|_inf <= 30L (USE_ZR True only) + v10 L546-547 zrd4.failure_ok (zrd4:86) rho^2 |b1|_2^2 <= 1 (both configs)'}
G7 = {'5': 'g2cl7:105 fail_bound (g2cl7:85) rho^2 |b1|_2^2 / 64 <= 1, i.e. |b1|_2 <= 8/rho = 336L',
      '4': 'g2cl7:105 fail_bound (g2cl7:86) 4 rho^2 |b1|_2^2 / 75 <= 1, i.e. |b1|_2 <= 181.9L (182L)',
      '3': 'g2cl7:105 fail_bound (g2cl7:87) rho^2 |b1|_2^2 <= 1, i.e. |b1|_2 <= 42L'}
R6 = {'4': 'v10 L522 relation_basis -> zrd4.relation_basis (zrd4:72-81): int_kernel([x],4) saturated + exact LLL 3/4; b1 = R[0] (L525)',
      '3': 'v10 L522 relation_basis -> zrd4.relation_basis (zrd4:72-81): int_kernel([x],3) saturated + Lagrange; b1 = R[0] (L525)'}
R7 = {'5': 'g2cl7:97 rel_basis (g2cl7:81) -> g1.relation_basis5 (g1:26-32): int_kernel([x],5) + exact LLL 3/4; b1 = R[0] (L105)',
      '4': 'g2cl7:97 rel_basis -> zrd4.relation_basis: int_kernel([x],4) + exact LLL 3/4; b1 = R[0]',
      '3': 'g2cl7:97 rel_basis -> zrd4.relation_basis: int_kernel([x],3) + Lagrange; b1 = R[0]'}
def entry6(d):
    return ('v10 L590-591: basis_rows(L) -> int_kernel(Bl,5) -> A (5 x %d), x = solve(A,u)' % (5 - int(d))) if d != '4' else \
           'v10 L575-577: basis_rows (4 rows), R12 keep Bl[:3], int_kernel(three,5) -> A (5 x 2), x = solve'
def entry7(d):
    return {'1': 'dispatch7:40-41 basis_rows -> int_kernel(Bl,6) -> A (6 x 5), x = C6.solve -> g2cl7:93 chain_zr',
            '2': 'dispatch7:40-41 -> A (6 x 4) -> g2cl7:93 chain_zr', '3': 'dispatch7:40-41 -> A (6 x 3) -> g2cl7:93 chain_zr',
            '4': 'dispatch7:43-46 g7:172-173 int_kernel + hnf2 -> A (6 x 2) -> threefcl7.certify', '5': 'dispatch7:49 threefcl7.reduce12 (threefcl7:28-46, L38 int_kernel + hnf2) -> A (6 x 2) -> threefcl7.certify'}[d]
END6 = 'v10 L562 certify2 (L272-288): umn.construct + F5 L275, rho=1/(30L); LR2-SQ L279 if |x|_1 > 15L else A49 table L282; tail L287; dispatch L593'
END6_4 = 'v10 L579 certify2 (same body) then L580 ok_closed; no C3 (R12 direct to rank 2)'
END7 = 'g2cl7:117 threefcl7.certify (threefcl7:48-57): W6 L50, rho=1/(42L); LR2-SQ L53-54 (d4cl7 lr2sq L42-49) else table L56 d4cl7.witness (L26-33) -> plane7.r7_read (R7); accept g2cl7:118 / threefcl7:57 / dispatch7:55'
END7_45 = 'threefcl7.certify (threefcl7:48-57) called from dispatch7:46 (dim4) / dispatch7:50 (dim5); same exits; no C3'
ENDC = 'as frozen CL7 except table exit: d4cl7(v6):28 -> lr7bind6.lr7_read -> lr7ip.solve; C_ok sites lr7ip:330, lr7bind6:37, d4cl7:32, threefcl7:57, dispatch7:55 (Q221 dim5 30/30)'
H = ['config', 'N', 'dim_L', 'initial_rank', 'current_rank', 'layer', 'source_lines', 'failure_guard', 'failure_C (x L)', 'entry_basis',
     'A_bits(a_A)', 'x_bits(=b+off)', 'L_bits', 'relation_used', 'b1_bits(kernel input s)', 'saturated_kernel', 'C3_kernel_bits(B out)',
     'output_width(next A_bits)', 'rank2_W_bits(speed)', 'CP04_V_bits', 'CP04_D_bits', 'downstream_receiver', 'cp02_row', 'status']
rows = []
byk = {}
for r in FL: byk[(r['N'], r['dim_L'], r['r'])] = r
for cfg in ('CL6 chain6_v10', 'CL7 cl7chain_v4 (frozen)', 'CL7 cl7chain_v6-lr7 (candidate)'):
    N = '6' if cfg.startswith('CL6') else '7'
    for r in FL:
        if r['N'] != N: continue
        d, rk = r['dim_L'], r['r']; r0 = str((5 if N == '6' else 6) - int(d)) if not (N == '6' and d == '4') and not (N == '7' and d in '45') else '2'
        top = TH.get('%s.%s.LH' % (N, d)); r0t = top['family_rank'] if top else r0
        hs = HS.get((N, d, rk), {})
        nxt = byk.get((N, d, str(int(rk) - 1)))
        if rk != '2':
            layer = 'C3 %s->%s' % (rk, int(rk) - 1)
            if N == '6':
                src = 'v10 L522 umn_r (F5 L317) + relation_basis; ZR L524; C3 L549-555 (c=b1/g L550-552, B=int_kernel([c],%s) L553, A<-A*Bm L554, x=solve L555); checks L558-560' % rk
                guard = G6[rk]; rel = R6[rk]
            else:
                src = 'g2cl7:97 umn_r7 (W6 L75-77) + rel_basis; ZR L98; C3 g2cl7:107-112 (gcd check L109, B=int_kernel([b1],%s) L110, A<-A*Bm L111, x=C6.solve L112); checks L113-115' % rk
                guard = G7[rk]; rel = R7[rk]
            ker = 'm2_first.int_kernel([c], %s) (m2_first:127-160): %s x %s saturated basis of c-perp' % (rk, int(rk) - 1, rk)
            down = ('next layer rank %d (same loop, %s)' % (int(rk) - 1, 'v10 L522' if N == '6' else 'g2cl7:97')) if int(rk) - 1 >= 3 else \
                   ('rank-2 endpoint: ' + (END6 if N == '6' else (END7 if cfg.startswith('CL7 cl7chain_v4') else ENDC)))
            outw = nxt['A_bits'] if nxt else '-'
        else:
            layer = 'rank-2 endpoint'; guard = '-'; rel = '-'; ker = '-'; outw = '-'
            if N == '6': src = END6_4 if d == '4' else END6
            else: src = END7_45 if d in '45' else END7
            if cfg.startswith('CL7 cl7chain_v6'): src = src + ' | ' + ENDC
            down = 'closed acceptance -> handle/dispatch return (v10 L589/L593)' if N == '6' else 'dispatch7:55-57 (D4.ok, minsafe, eq flag)'
        entry = (entry6(d) if N == '6' else entry7(d)) if rk == r0t else ('C3 output of rank %d layer (A <- A*Bm)' % (int(rk) + 1))
        st = r['status'] + ('; candidate rows: C3 identical to frozen CL7, only rank-2 table receiver differs (LR7 OPEN)' if 'v6' in cfg else '')
        rows.append([cfg, N, d, r0t, rk, layer, src, guard, r['failure_C'], entry, r['A_bits'], 'b+%s' % r['x_bits_offset_from_b'], r['L_bits'],
                     rel, r['b1_bits'], ker, r['C3_kernel_bits'], outw, r['rank2_raw_w_bits_if_next_or_endpoint'], hs.get('V_bits', '-'), hs.get('D_bits', '-'),
                     down, 'family_height_layers %s/%s/%s' % (N, d, rk), st])
with open(outp, 'w', encoding='utf-8') as f:
    f.write('\t'.join(H) + '\n')
    for r in rows: f.write('\t'.join(r) + '\n')
print(len(rows), 'rows')
