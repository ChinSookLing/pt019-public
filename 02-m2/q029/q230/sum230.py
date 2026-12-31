"""PT019-Q230 (Hesper A03) sum230.py -- deterministic tables from one RUN230.sh output directory.
usage: python3.12 -I -B sum230.py RUNDIR Q224_H1_Q_DIR CMP211_PY > sum230.txt ; also writes RUNDIR/../tables_<run>/ *.tsv
  T1 slot lock (R2 / B5 / B7 x configuration): k, m, s on entry / during / out, method actually used, GSO calls by caller line
  T2 Hadamard Gram-minor envelope env_j = 2 j s + ceil(j log2 m) (s = per-call entry width) vs measured bitlen(d_j)
  T3 GSO output widths (mu, D) against d_j; integrality checks
  T4 Fraction transients inside the GSO / Lagrange calls (operand / pre-reduction result), by source line
  T5 LR7-IP lll: GSO calls per call (initial / after update / after swap), iterations, swaps; Q225 sec 3.2 bounds
  T6 LR7-IP search nodes: inP call sites L218 / L285 vs C(6,d) 2^d; L295 sort keys / comparisons; L302 executions and widths
  T7 Fraction calls per LR7-IP gso() by d (replay45, trace) vs Q225 k225.lll_counts gso formula and the source count
  T8 run132 outputs vs Q224 h1 q/ (cmp211.norm), probes are pass-through"""
import sys, os, json, glob, hashlib, math
RD, Q224, CMP = sys.argv[1], sys.argv[2], sys.argv[3]
TD = RD.rstrip('/') + '.tables'; os.makedirs(TD, exist_ok=True)
J = {}
for p in sorted(glob.glob(RD + '/q/*.w230.json')):
    d = json.load(open(p)); J['CL7v6+FP1:' + os.path.basename(p).split('.')[0]] = (d['gso'], d['lr7'])
for p in sorted(glob.glob(RD + '/c6/*.json')):
    J['CL6v10:' + os.path.basename(p).split('.')[0]] = (json.load(open(p)), {})
OUT = []
def tab(name, head, rows):
    with open(os.path.join(TD, name + '.tsv'), 'w') as f:
        f.write('\t'.join(head) + '\n')
        for r in rows: f.write('\t'.join(map(str, r)) + '\n')
    OUT.append('== %s (%d rows)' % (name, len(rows))); OUT.append('  ' + ' | '.join(head))
    for r in rows: OUT.append('  ' + ' | '.join(map(str, r)))
def clog(j, m):
    t = m ** j; L = max(0, (t - 1).bit_length())
    while L > 0 and (1 << (L - 1)) >= t: L -= 1
    return L
METHOD = {'zrd4.lll': 'LLL delta=3/4 (zrd4.py L41-53) with GSO recomputed from scratch (zrd4.gso L25-33) before every size-reduction step (L48) and every Lovasz test (L50); gram_dets(L35) on entry',
          'zrd4.lagrange': 'Lagrange (zrd4.py L61-70): integer dot/n2 + one Fraction floor(F(dot,n2)+1/2) per step (L65); no GSO',
          'g1.relation_basis5': 'g1.py L26-32: zrd4.lll + zrd4.is_lll (gso L56) + zrd4.gram_dets (gso, L31)',
          'chain6_v10.lll34': 'chain6_v10.py L421-433: LLL (delta 3/4, 3 vectors) / Lagrange-as-LLL (delta 1, 2 vectors), GSO recomputed (chain6_v10.gso L401-409) at L428 every j and L430'}
SITE = {('R2', 'CL6v10'): 'chain6_v10 L522 relation_basis -> L340-345 -> zrd4.relation_basis L72-81 (r=4: lll L77 + is_lll; r=3: lagrange L75)',
        ('R2', 'CL7v6+FP1'): 'g2cl7_v4 L86-87 rel_basis (= frozen v4 g2cl7 L80-81) -> r=5: g1.relation_basis5 L26-32; r=4,3: zrd4.relation_basis L72-81',
        ('B5', 'CL6v10'): 'chain6_v10 L533 fail_check L448-466: signed_conditions(Mrel) L450, rel_valid L452, lll34 L456, signed_conditions(Bs) L456, rel_valid(Bs) L459 -> gso L401',
        ('B7', 'CL6v10'): 'chain6_v10 L541 (USE_ZR False): lll34(x) -> gso L401 (2 x zr_readout: no GSO)'}
# T1
rows = []
for run, (g, _) in J.items():
    cfg = run.split(':')[0]
    for k, v in g.items():
        if not k.startswith('red|'): continue
        _, slot, lab, km = k.split('|')
        roles = '; '.join('%s x%d(max/call)' % (r[4:], c) for r, c in sorted(v.items()) if r.startswith('gso@'))
        rows.append((run, slot, km, lab, v['n'], v['s_in'], v['s_during'], v['s_out'], v['swaps'], v.get('sum_swaps', 0), v['gso_calls'],
                     v.get('sum_gso_calls', 0), roles or '-', METHOD.get(lab, '?'), SITE.get((slot, cfg), '?')))
    for k, v in g.items():                                   # GSO calls not inside a wrapped reduction (signed_conditions, rel_valid, is_lll)
        if k.startswith('gso|'):
            _, slot, lab, role, km = k.split('|')
            if any(x in role for x in ('signed_conditions', 'rel_valid', 'is_lll', 'gram_dets')):
                rows.append((run, slot, km, lab + ' @' + role, v['n'], v['s'], v['s'], v['s'], '-', '-', 1, v['n'], role,
                             'single GSO evaluation (validation / Lovasz-size check), no update', SITE.get((slot, cfg), '?')))
tab('T1_slot_lock', ['run', 'slot', 'k(rank) m(ambient)', 'routine', 'calls', 's_entry_max', 's_during_max', 's_out_max', 'swaps_max/call',
                     'swaps_total', 'gso_max/call', 'gso_total', 'gso_by_caller_line', 'method_actually_used', 'site (file:line)'], rows)
# T2
rows = []
for run, (g, _) in J.items():
    for k, v in g.items():
        if not k.startswith('gsoenv|'): continue
        _, slot, km = k.split('|'); kk = int(km.split()[0][2:]); m = int(km.split()[1][2:]); s = v['s']
        envs = ','.join(str(2 * j * s + clog(j, m)) for j in range(1, kk + 1))
        meas = ','.join(str(v['d%d_bits' % j]) for j in range(1, kk + 1))
        rows.append((run, slot, km, v['n'], s, ','.join(str(clog(j, m)) for j in range(1, kk + 1)), envs, meas, v['sum_viol'], v['min_slack'],
                     'TEST' if v['sum_viol'] == 0 else 'COUNTEREXAMPLE'))
tab('T2_hadamard_envelope', ['run', 'slot', 'k m', 'gso_calls', 's_max', 'ceil(j log2 m) j=1..k', 'env_j at s_max (2js+ceil(j log2 m))',
                             'max bitlen d_j measured', 'violations (per-call s)', 'min slack (per-call)', 'measured<=envelope'], rows)
# T3
rows = []
for run, (g, _) in J.items():
    for k, v in g.items():
        if not k.startswith('gso|'): continue
        _, slot, lab, role, km = k.split('|'); kk = int(km.split()[0][2:])
        cells = []
        for j in range(1, kk + 1):
            cells.append('j%d d=%d D=%d/%d mu=%s/%s' % (j, v['d%d_bits' % j], v['D%d_num' % j], v['D%d_den' % j],
                                                       v.get('mu_c%d_num' % j, '-'), v.get('mu_c%d_den' % j, '-')))
        rows.append((run, slot, lab, role, km, v['n'], v['s'], v['sum_integ_bad'], '; '.join(cells)))
tab('T3_gso_outputs', ['run', 'slot', 'routine', 'caller', 'k m', 'calls', 's_max', 'integrality_failures (d_j in Z, d_j*mu in Z)',
                       'per j: max bits d_j, D_j num/den, mu(col j) num/den'], rows)
# T4
rows = []
for run, (g, _) in J.items():
    for k, v in g.items():
        if not k.startswith('frac|'): continue
        _, slot, lab, line, op = k.split('|')
        rows.append((run, slot, lab, line, op, v['n'], v['operand_bits'], v['transient_bits_le']))
tab('T4_fraction_transients', ['run', 'slot', 'scope', 'source line of the op', 'op', 'ops', 'max operand bits', 'max pre-reduction bits'], rows)
# T5 / T6 / T7
r5, r6, r7, r8, r9 = [], [], [], [], []
def k225_gso(d): return d * (2 * d * d + 2 * d) + (2 * d * d + 3 * d + 1) * (d * (d - 1) // 2)
def src_gso(d): return d * (2 * d * d + 2 * d) + (2 * d * d + 4 * d + 1) * (d * (d - 1) // 2)
for run, (_, l) in J.items():
    for k, v in l.items():
        if k.startswith('lll|'):
            d = int(k.split('=')[1])
            r5.append((run, d, v['n'], v['swaps'], v['sum_swaps'], v['iters'], v['sum_iters'], v['gso'], v['sum_gso'], v['sum_gso_init'],
                       v['sum_gso_after_update'], v['sum_gso_after_swap'], v['sum_round'], v['sum_gso_identity_bad'],
                       v['sum_iters_over_2sw_d_1'], v['sum_gso_over_k225'], '%d.%03d' % divmod(v['max_gso_per_iter_x1000'], 1000)))
        elif k.startswith('node|'):
            d = int(k.split('=')[1])
            r6.append((run, d, v['sum_nodes'], v['inP_L218'], v['nV_cap'], v['over_nV'], v['sum_inP_L218'], v['inP_L285'], v['sum_inP_L285'],
                       v['sum_inP_identity_bad'], v['sum_L193'], v['sum_sorts'], v['sum_keys'], v['sum_L302'], v['depth']))
        elif k.startswith('sort|'):
            d = int(k.split('=')[1])
            r7.append((run, d, v['n'], v['len_ts'], v['sum_len_ts'], v['Br'], v['sum_over_Br'], v['cmp'], v['sum_cmp'], v['ties'], v['sum_ties'],
                       v['k225_cmp_cap'], v['over_k225_cap'], '%d/%d' % (v['t0_num'], v['t0_den']), '%d/%d' % (v['dif_num'], v['dif_den']), v['t_bits']))
        elif k.startswith('L302|'):
            d = int(k.split('=')[1])
            r8.append((run, d, v['sum_exec'], v['int_mul'], v['int_add'], v['mod'], v['t_bits'], v['last_bits'], v['Jb_bits'], v['prod_bits'],
                       v['S_bits'], v['tS_bits'], v['pre_mod_bits'], v['N_bits']))
        elif k.startswith('gsoops|') and not k.endswith('|total'):
            d = int(k.split('=')[1]); t = l[k + '|total']
            ops = ' '.join('%s=%d..%d' % (x[4:], v['min_' + x[4:]], v[x]) for x in sorted(v) if x.startswith('max_'))
            r9.append((run, d, v['n'], t['min_core'], t['max_core'], src_gso(d), k225_gso(d), t['max_core'] - k225_gso(d),
                       v['min__sub'], d * d * (d - 1) // 2, ops))
tab('T5_lr7ip_lll', ['run', 'd', 'lll calls', 'swaps max', 'swaps total', 'iters max', 'iters total', 'gso max/call', 'gso total', 'gso L111 init',
                     'gso L116 after update', 'gso L119 after swap', 'round() L114 total', 'gso != L111+L116+L119 (calls)',
                     'iters > 2 swaps + d - 1 (calls)', 'gso > (2 swaps + d) d + 1 = k225 bound (calls)', 'max (gso-1)/iter'], r5)
tab('T6a_lr7ip_nodes_inP', ['run', 'd', 'nodes', 'inP@L218 max/node', 'C(6,d) 2^d', 'nodes over cap', 'inP@L218 total', 'inP@L285 max/node',
                            'inP@L285 total', 'inP PY_START != L218+L285 (nodes)', 'L193 leaf tests', 'L295 sorts', 'L295 key evals', 'L302 execs', 'max depth'], r6)
tab('T6b_lr7ip_L295_sort', ['run', 'd', 'sorts', 'len(ts) max', 'len(ts) total', 'Br(d)', 'len>Br', 'cmp max', 'cmp total', 'ties max', 'ties total',
                            'k225 cap Br*lg(Br+1)', 'cmp>cap', 't0 bits num/den max', '|t-t0| bits num/den max', 't bits max'], r7)
tab('T6c_lr7ip_L302', ['run', 'd', 'execs', 'int mul/exec', 'int add/exec', 'mod/exec', 't bits', 'last bits', 'Jb bits', 'last*Jb bits', 'S bits',
                       't*S bits', 'j0+t*S bits (pre-mod)', 'N bits'], r8)
tab('T7_lr7ip_gso_fraction_calls', ['run', 'd', 'gso calls traced', 'core ops (_add+_sub+_mul+_div) min', 'max', 'source count d(2d^2+2d)+(2d^2+4d+1)d(d-1)/2',
                                    'k225 lll_counts gso = d(2d^2+2d)+(2d^2+3d+1)d(d-1)/2', 'measured - k225', '_sub per gso (min)', 'd^2(d-1)/2',
                                    'all fractions.py calls per gso, min..max'], r9)
# T8
src = open(CMP).read(); ns = {}
exec(compile(src.split("def h(s)")[0].replace("RD = sys.argv[1]; ", ""), 'cmp211-norm', 'exec'), ns); norm = ns['norm']
rows = []
for p in sorted(glob.glob(RD + '/q/*')):
    b = os.path.basename(p)
    if b.endswith(('.err', '.rt.json', '.w230.json', '.cnt.json')): continue
    q = os.path.join(Q224, b)
    if not os.path.exists(q): rows.append((b, 'no Q224 counterpart', '-')); continue
    for ext in ('.fam.tsv', '.r7.tsv', '.tsv', '.stats', '.log', '.out'):
        if b.endswith(ext):
            a_ = norm(b[:-len(ext)], ext, open(p).read()); b_ = norm(b[:-len(ext)], ext, open(q).read()); break
    else: a_, b_ = open(p).read(), open(q).read()
    rows.append((b, 'SAME' if a_ == b_ else 'DIFF', hashlib.sha256(a_.encode()).hexdigest()[:16]))
c = {}
for p in sorted(glob.glob(RD + '/q/*.cnt.json')):
    d = json.load(open(p)); q = json.load(open(os.path.join(Q224, os.path.basename(p))))
    same_fp1 = d['fp1'] == q['fp1']; same_solve = all(d['counts'].get(k) == q['counts'].get(k) for k in q['counts'] if k.startswith('lr7ip.solve'))
    rows.append((os.path.basename(p), 'FP1 counters %s; lr7ip.solve counts %s' % ('SAME' if same_fp1 else 'DIFF', 'SAME' if same_solve else 'DIFF'),
                 ' '.join('%s=%s' % kv for kv in sorted(d['counts'].items()))))
tab('T8_passthrough_vs_Q224h1', ['file', 'vs q224/runs/h1/q (cmp211.norm)', 'sha16 / counts'], rows)
print('\n'.join(OUT))
