"""PT019-Q223 (Hesper A03): Q222 named v10 lines -> op kind / condition / configs that executed the line (coverage TEST).
Usage: mk_named.py OUTDIR V10   (reads OUTDIR/cov/cov_*.json and OUTDIR/.m810.json)"""
import sys, os, json
od, v10p = sys.argv[1], sys.argv[2]
v10 = open(v10p, encoding='utf-8').read().split('\n')
m = {int(k): v for k, v in json.load(open(os.path.join(od, '.m810.json'))).items()}
inv = {}
for k, v in m.items():
    if k > 0: inv[v] = k
for k, v in m.items():
    if k < 0:
        for j in range(v[0], v[1] + 1): inv.setdefault(j, 'repl %d' % -k)
CFG = ['chain6', 'chain6b', 'chain6s', 'chain6diag', 'chain6noenv', 'edge', 'zr7', 'zr8', 'e0']
cov = {c: set(json.load(open(os.path.join(od, 'cov', 'cov_%s.json' % c)))) for c in CFG}
ZRON = 'USE_ZR True (default; sample)'; ZROFF = 'USE_ZR False (sample-signed only, L756)'
# line: (group, op kinds, condition, note)
T = {
 169: ('USE_ZR', 'container (module constant)', 'module load; L756 rebinds False for sample-signed', 'selects the L524 / L532 / L561 branches'),
 275: ('rank2 F5 (Qwen 02)', 'arith (f5_time -> F5int core + adapter; 2 Fraction mul)', 'every certify2 call (dim1-3 rank-2 endpoint L562, dim4 L579, edge)', 'v8 L239; F5 rank2 core counted once per certify2'),
 287: ('common tail (Qwen 05)', 'arith (ok_closed + check6 closed acceptance)', 'every certify2 call', 'v8 L251; one family common term'),
 317: ('high-rank F5', 'arith (f5_time per visited rank) + formatting (site tag umn_r%d)', 'every umn_r call: _chain L522 per visited rank r>=3; zr_stress L732', 'ZR early success at rank r skips lower ranks and rank 2'),
 524: ('USE_ZR default branch', 'arith (zr_readout) | container (tuple (None, F(-1)))', 'True: zr_readout; False: constant tuple, no readout', ''),
 529: ('log', 'formatting (_ff, _fi x3; bit_length arith inside helpers)', 'ZR fired (USE_ZR True only)', 'v8 L491 repriced by V2'),
 530: ('ZR exit', 'control (return)', 'ZR fired', ''),
 531: ('log/diag', 'container (STATS counters, list append) + arith (rho*sum|b1|, _fl bit_length)', 'ZR not fired: every failed rank, BOTH configs (False: always)', 'v8 L493 repriced by V2; diagnostic arithmetic runs on both configs'),
 532: ('USE_ZR branch', 'control', 'ZR not fired', ''),
 533: ('USE_ZR default branch', 'arith (fail_check: lll34 + zr_readout + rel_valid + bound_ok; FCHK container append)', 'USE_ZR True and ZR failed', 'CP04 row fail_check extra LLL/ZR + validation'),
 534: ('log', 'formatting (_fi, _ff) + arith (rho*sum|b1| again) + container (fc[] reads)', 'USE_ZR True and ZR failed', 'v8 L496 repriced'),
 535: ('log', 'formatting (string literal continuation)', 'same as L534', 'continuation line of the L534 statement: CPython 3.12 emits no own LINE event, ran_* = 0 is a tool artefact; executes with L534'),
 536: ('log', 'formatting + arith (rho*sum|b1| recomputed)', 'same as L534', 'v8 L498 repriced'),
 537: ('log', 'formatting + container (fc reads)', 'same as L534', ''),
 538: ('USE_ZR default branch / guard', 'container read + cmp', 'USE_ZR True and ZR failed', 'fail_check bound (|b1|_inf < 130L r=4, <= 30L r=3)'),
 539: ('guard exit', 'control (raise ZRBound) + formatting', 'bound false: not reached on any replay', 'exclusive exit'),
 540: ('USE_ZR False branch', 'control (else)', 'USE_ZR False and ZR not fired', '`else:` has no LINE event in CPython 3.12; ran_* = 0 is a tool artefact; branch body L541-545 ran on chain6s'),
 541: ('USE_ZR False branch', 'arith (2 x zr_readout + 1 x lll34), diagnostic only', 'USE_ZR False', 'Qwen 08: two reads + one lll34'),
 542: ('USE_ZR False branch / log', 'container (NOZR dict append) + arith (1 mul + 1 cmp: 130*L or 30*L)', 'USE_ZR False', ''),
 543: ('USE_ZR False branch', 'container (dict fields)', 'USE_ZR False', ''),
 544: ('USE_ZR False branch / log', 'formatting (%d, %.3g) + arith (rho*sum|b1|, float())', 'USE_ZR False', 'not covered by V2: float(q) and %d stay unguarded here'),
 545: ('USE_ZR False branch / log', 'formatting (continuation)', 'USE_ZR False', ''),
 546: ('L146 guard', 'arith (zrd4.failure_ok L83: rho^2 |b1|_2^2 inequality)', 'every C3 descent, BOTH configs', 'v8 L508; frozen guard'),
 547: ('L146 guard', 'cmp (assert); tuple build only on failure', 'every C3 descent, BOTH configs', ''),
 548: ('L146 guard', 'container (L146CHK counter)', 'every C3 descent, BOTH configs', ''),
 549: ('C3 update', 'container (copies of x, A)', 'every C3 descent', ''),
 550: ('C3 update', 'container + arith (gcd init)', 'every C3 descent', ''),
 551: ('C3 update', 'arith (r gcd)', 'every C3 descent', ''),
 552: ('C3 update', 'arith (r exact div)', 'every C3 descent', ''),
 553: ('C3 update', 'arith (int_kernel([c], r) saturated) + container (transpose)', 'every C3 descent', 'v8 L515'),
 554: ('C3 update', 'arith (A <- A*Bm: n(r-1)r mul, n(r-1)(r-1) add)', 'every C3 descent', ''),
 555: ('C3 update', 'arith (solve: Fraction Gauss-Jordan + integrality + n dots) + container (STATS)', 'every C3 descent', ''),
 556: ('C3 check', 'arith (gcd init)', 'every C3 descent', ''),
 557: ('C3 check', 'arith (r-1 gcd)', 'every C3 descent', ''),
 558: ('C3 check (Qwen 07)', 'arith (any rows, rank_exact(A)) + cmp (assert)', 'every C3 descent, BOTH configs', 'diagnostic arithmetic: rank check'),
 559: ('C3 check (Qwen 07)', 'arith (rank_exact(A) again, n dots of width r-1, list compare)', 'every C3 descent, BOTH configs', 'drop flag computed even when USE_ZR False'),
 560: ('C3 check (Qwen 07)', 'arith (gcd(*c), dot(c, x_old))', 'every C3 descent, BOTH configs', ''),
 561: ('USE_ZR', 'container (FCHK[-1] write)', 'USE_ZR True only', ''),
 562: ('rank-2 endpoint', 'arith (certify2)', 'dim1-3 after descent to rank 2', ''),
 563: ('log', 'formatting (_fi x6) + arith (|x0|+|x1|, 15*L)', 'every dim1-3 chain reaching rank 2', 'v8 L525 repriced'),
 571: ('dim4 entry (Qwen 06)', 'control (d == 4)', 'every handle call', 'v8 L532'),
 572: ('dim4 entry', 'arith (gcd init)', 'dim 4', ''),
 573: ('dim4 entry', 'arith (5 gcd)', 'dim 4', ''),
 574: ('dim4 entry / diag (Qwen 07)', 'arith (5 squares, sum, g*g, floordiv, 634^4) + cmp', 'dim 4', 'K1(6) check; v8 L535'),
 575: ('dim4 entry', 'arith (basis_rows greedy rank) + cmp', 'dim 4', ''),
 576: ('dim4 entry / diag', 'container (slice) + arith (rank_exact(three)) + cmp', 'dim 4', 'R12 fixed single deletion'),
 577: ('dim4 entry', 'arith (int_kernel(three, 5), solve) + container (transpose)', 'dim 4', 'v8 L538 (CP02 6.4 top kernel source)'),
 578: ('dim4 entry / diag', 'arith (rank_exact(A), 5 dots) + cmp', 'dim 4', ''),
 579: ('dim4 entry', 'arith (certify2 -> L275 F5, L279/L282, L287)', 'dim 4', ''),
 580: ('dim4 entry', 'arith (ok_closed again; duplicates L287)', 'dim 4', 'conservative double count'),
 581: ('dim4 diag / log', 'container (R12REC append, tuples) + arith (rank_exact(A) third time)', 'dim 4', 'record only'),
 582: ('dim4 log', 'container (os.environ read)', 'dim 4', ''),
 583: ('dim4 log', 'control', 'dim 4', ''),
 584: ('dim4 log', 'write (open file append)', 'dim 4 and env Q137_R12TSV set (set by RUN178 / Q212 harness)', ''),
 585: ('dim4 log / diag', 'write + formatting (%s/%d joins) + arith (rank_exact(A) fourth time)', 'dim 4 and env Q137_R12TSV set', ''),
 586: ('dim4 log', 'formatting (continuation)', 'dim 4 and env Q137_R12TSV set', ''),
 587: ('dim4 log / diag', 'formatting (%d) + arith (sum v^2 // g^2 recomputed)', 'dim 4', 'not V2-guarded (%d on a_, D_)'),
 588: ('dim4 log', 'formatting (continuation)', 'dim 4', ''),
 589: ('dim4 exit', 'control (return)', 'dim 4', ''),
 590: ('dim1-3 entry (Qwen 06)', 'arith (basis_rows) + arith (n - d)', 'dim 1, 2, 3', 'v8 L551'),
 591: ('dim1-3 entry', 'arith (int_kernel(Bl, 5), solve) + container (transpose)', 'dim 1, 2, 3', 'v8 L552 (CP02 6.1-6.3 top kernel source)'),
 592: ('dim1-3 entry', 'arith (chain -> _chain) + container (CHAINREC append L516)', 'dim 1, 2, 3', ''),
 593: ('dim1-3 exit', 'arith (ok_closed + check6; duplicates L287 or L528)', 'dim 1, 2, 3', 'conservative double count'),
 346: ('D1 diag gate', 'container (os.environ read) + cmp', 'every relation_basis call r in (3,4)', 'v10 new; v8 L309-310 removed from default path'),
 347: ('D1 diag', 'arith (reduced_relations: int_kernel + pairwise reduction while loop)', 'env PT019_DIAG_PW=1 only', 'off the priced path by default'),
 348: ('D1 diag', 'container (BASIS counters) + cmp (list compare)', 'env PT019_DIAG_PW=1 only', ''),
}
with open(os.path.join(od, 'v10_named_lines.tsv'), 'w') as f:
    f.write('v10_line\tv8_line\tgroup\top_kind\tcondition\t' + '\t'.join('ran_' + c for c in CFG) + '\tnote\tv10_text\n')
    for ln in sorted(T):
        g, k, cnd, note = T[ln]
        f.write('%d\t%s\t%s\t%s\t%s\t%s\t%s\t%s\n' % (ln, inv.get(ln, 'new'), g, k, cnd,
                '\t'.join('1' if ln in cov[c] else '0' for c in CFG), note, v10[ln - 1].strip()[:100].replace('\t', ' ')))
print(len(T), 'rows')
